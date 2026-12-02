
### Sequence `RE33_far` (RE33, g = chebyshev, lambda = 1, K = 3)

| k | envelope (native unit cube) | bump centre | s | sd(U)/s | BOPE floor / s | best corner / s | optimum coords on boundary | keep | centre = first passing from index k-1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [0, 0, 0, 0] – [0.5, 0.5, 0.5, 0.5] | (0.3, 0.7, 0.3, 0.7) | 0.006415 | 12.6 | 26.6 | 25.2 | 0/4 | yes | yes |
| 2 | [0, 0.5, 0, 0.5] – [0.5, 1, 0.5, 1] | (0.7, 0.3, 0.7, 0.3) | 0.006415 | 12.5 | 3.1 | 3.1 | 0/4 | yes | yes |
| 3 | [0.5, 0.5, 0.5, 0.5] – [1, 1, 1, 1] | (0.3, 0.3, 0.7, 0.7) | 0.006415 | 9.8 | 14.2 | 12.3 | 0/4 | yes | yes |

Overlap of achievable outcome regions (4096 Sobol designs per problem; a point is *covered* if an outcome vector of the other set lies within 0.1 in normalised outcome units, Euclidean, m = 3).

| problem k | covered by problem(s) | share of all of k's outcomes covered | share of k's best-5 % outcomes covered | distance from h_k(x*_k) to the set |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0.21 | 0.73 | 0.069 |
| 1 | 3 | 0.01 | 0.00 | 0.273 |
| 2 | 1 | 0.18 | 0.91 | 0.009 |
| 2 | 3 | 0.33 | 0.66 | 0.054 |
| 2 | all earlier (1) | 0.18 | 0.91 | 0.009 |
| 3 | 1 | 0.01 | 0.00 | 0.221 |
| 3 | 2 | 0.55 | 0.00 | 0.159 |
| 3 | all earlier (1,2) | 0.55 | 0.00 | 0.159 |

Outcome means per problem: k=1: (0.70, 0.37, 0.95); k=2: (0.25, 0.68, 1.00); k=3: (0.43, 0.94, 0.99). Outcome vector at the optimum: k=1: (0.61, 0.52, 1.00); k=2: (0.53, 0.73, 1.00); k=3: (0.60, 0.96, 0.99).

### Sequence `RE33_shift` (RE33, g = chebyshev, lambda = 1, K = 3)

| k | envelope (native unit cube) | bump centre | s | sd(U)/s | BOPE floor / s | best corner / s | optimum coords on boundary | keep | centre = first passing from index k-1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [0, 0, 0, 0] – [0.6, 0.6, 0.6, 0.6] | (0.3, 0.7, 0.3, 0.7) | 0.006415 | 11.8 | 23.5 | 25.2 | 0/4 | yes | yes |
| 2 | [0.2, 0.2, 0.2, 0.2] – [0.8, 0.8, 0.8, 0.8] | (0.7, 0.3, 0.7, 0.3) | 0.006415 | 8.6 | 4.1 | 13.0 | 0/4 | yes | yes |
| 3 | [0.4, 0.4, 0.4, 0.4] – [1, 1, 1, 1] | (0.3, 0.3, 0.7, 0.7) | 0.006415 | 10.7 | 13.2 | 12.7 | 0/4 | yes | yes |

Overlap of achievable outcome regions (4096 Sobol designs per problem; a point is *covered* if an outcome vector of the other set lies within 0.1 in normalised outcome units, Euclidean, m = 3).

| problem k | covered by problem(s) | share of all of k's outcomes covered | share of k's best-5 % outcomes covered | distance from h_k(x*_k) to the set |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0.77 | 1.00 | 0.007 |
| 1 | 3 | 0.26 | 0.40 | 0.103 |
| 2 | 1 | 0.95 | 1.00 | 0.026 |
| 2 | 3 | 0.86 | 1.00 | 0.026 |
| 2 | all earlier (1) | 0.95 | 1.00 | 0.026 |
| 3 | 1 | 0.42 | 0.22 | 0.125 |
| 3 | 2 | 0.98 | 1.00 | 0.016 |
| 3 | all earlier (1,2) | 0.98 | 1.00 | 0.016 |

Outcome means per problem: k=1: (0.68, 0.46, 0.93); k=2: (0.58, 0.75, 0.96); k=3: (0.47, 0.90, 0.97). Outcome vector at the optimum: k=1: (0.60, 0.59, 1.00); k=2: (0.72, 0.81, 0.90); k=3: (0.63, 0.94, 0.95).

### Sequence `RE37_far` (RE37, g = chebyshev, lambda = 1, K = 3)

| k | envelope (native unit cube) | bump centre | s | sd(U)/s | BOPE floor / s | best corner / s | optimum coords on boundary | keep | centre = first passing from index k-1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [0, 0, 0, 0] – [0.5, 0.5, 0.5, 0.5] | (0.5, 0.5, 0.5, 0.5) | 0.01699 | 2.5 | 7.0 | 7.7 | 0/4 | yes | yes |
| 2 | [0.5, 0, 0.5, 0] – [1, 0.5, 1, 0.5] | (0.3, 0.3, 0.7, 0.7) | 0.01699 | 2.2 | 7.2 | 5.5 | 0/4 | yes | yes |
| 3 | [0.5, 0.5, 0.5, 0.5] – [1, 1, 1, 1] | (0.5, 0.5, 0.5, 0.5) | 0.01699 | 2.0 | 5.0 | 6.3 | 0/4 | yes | yes |

Overlap of achievable outcome regions (4096 Sobol designs per problem; a point is *covered* if an outcome vector of the other set lies within 0.1 in normalised outcome units, Euclidean, m = 3).

| problem k | covered by problem(s) | share of all of k's outcomes covered | share of k's best-5 % outcomes covered | distance from h_k(x*_k) to the set |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0.61 | 0.85 | 0.072 |
| 1 | 3 | 0.25 | 0.44 | 0.099 |
| 2 | 1 | 0.67 | 0.79 | 0.081 |
| 2 | 3 | 0.12 | 0.27 | 0.116 |
| 2 | all earlier (1) | 0.67 | 0.79 | 0.081 |
| 3 | 1 | 0.42 | 0.80 | 0.072 |
| 3 | 2 | 0.20 | 0.07 | 0.181 |
| 3 | all earlier (1,2) | 0.46 | 0.80 | 0.072 |

Outcome means per problem: k=1: (0.37, 0.76, 0.41); k=2: (0.22, 0.70, 0.62); k=3: (0.66, 0.37, 0.38). Outcome vector at the optimum: k=1: (0.44, 0.73, 0.46); k=2: (0.32, 0.59, 0.52); k=3: (0.65, 0.42, 0.44).

### Sequence `RE37_shift` (RE37, g = chebyshev, lambda = 1, K = 3)

| k | envelope (native unit cube) | bump centre | s | sd(U)/s | BOPE floor / s | best corner / s | optimum coords on boundary | keep | centre = first passing from index k-1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [0, 0, 0, 0] – [0.6, 0.6, 0.6, 0.6] | (0.3, 0.3, 0.7, 0.7) | 0.01699 | 2.1 | 5.2 | 5.4 | 0/4 | yes | yes |
| 2 | [0.2, 0.2, 0.2, 0.2] – [0.8, 0.8, 0.8, 0.8] | (0.7, 0.3, 0.7, 0.3) | 0.01699 | 2.9 | 3.4 | 3.6 | 0/4 | yes | yes |
| 3 | [0.4, 0.4, 0.4, 0.4] – [1, 1, 1, 1] | (0.5, 0.5, 0.5, 0.5) | 0.01699 | 2.4 | 6.9 | 7.2 | 0/4 | yes | yes |

Overlap of achievable outcome regions (4096 Sobol designs per problem; a point is *covered* if an outcome vector of the other set lies within 0.1 in normalised outcome units, Euclidean, m = 3).

| problem k | covered by problem(s) | share of all of k's outcomes covered | share of k's best-5 % outcomes covered | distance from h_k(x*_k) to the set |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0.95 | 1.00 | 0.013 |
| 1 | 3 | 0.55 | 1.00 | 0.015 |
| 2 | 1 | 0.99 | 1.00 | 0.013 |
| 2 | 3 | 0.93 | 1.00 | 0.023 |
| 2 | all earlier (1) | 0.99 | 1.00 | 0.013 |
| 3 | 1 | 0.76 | 1.00 | 0.027 |
| 3 | 2 | 0.95 | 1.00 | 0.012 |
| 3 | all earlier (1,2) | 0.95 | 1.00 | 0.012 |

Outcome means per problem: k=1: (0.39, 0.73, 0.39); k=2: (0.50, 0.58, 0.31); k=3: (0.63, 0.42, 0.36). Outcome vector at the optimum: k=1: (0.46, 0.64, 0.43); k=2: (0.49, 0.59, 0.58); k=3: (0.63, 0.45, 0.44).
