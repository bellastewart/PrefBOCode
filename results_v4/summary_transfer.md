
## Sequence `RE33_far`, 40 comparisons per problem, K = 3 (regret in noise scales, s = 0.006415; code d4e2bcb347945f30, ec1575c3d4a956d0)

**WARNING: logs from different code versions.**

A_k = mean regret/s over the checkpoints of problem k (area under the curve); F_k = regret/s after the last comparison; T = comparisons to regret <= 2 s (budget + 5 if never).

| method | seeds | N_S/N_O/N_D per problem | A_1 | A_2 | A_3 | **A_{≥2}** | sum A | F_1 | F_2 | F_3 | F_{≥2} | T (k=1..K) | corr(ĝĥ, g∘h) at n=5, k=1..K | fit failures |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr | 5 (0,1,2,3,4) | 12/0.4/39.6; 14/0.4/39.6; 12/1.0/39.0 | 4.85 ± 0.62 | 2.05 ± 0.16 | 10.75 ± 4.51 | **6.40 ± 2.31** | 17.65 ± 4.96 | 1.27 ± 1.08 | 1.14 ± 0.36 | 8.03 ± 5.43 | 4.59 ± 2.68 | 34 / 18 / 30 | 0.93 / 0.90 / 0.95 | 0 |
| ours_v2_beta1_tr_mult | 5 (0,1,2,3,4) | 12/10.2/29.8; 15/3.6/36.4; 12/0.2/39.8 | 7.85 ± 1.04 | 1.72 ± 0.10 | 5.09 ± 0.88 | **3.40 ± 0.43** | 14.66 ± 1.25 | 3.95 ± 1.48 | 0.92 ± 0.35 | 1.30 ± 0.98 | 1.11 ± 0.46 | 41 / 13 / 27 | 0.92 / 0.94 / 0.97 | 0 |
| ours_v2_beta1_tr_invest | 5 (0,1,2,3,4) | 11/12.0/28.0; 17/0.0/40.0; 12/0.0/40.0 | 10.13 ± 0.97 | 2.02 ± 0.15 | 5.88 ± 0.96 | **3.95 ± 0.54** | 18.04 ± 1.60 | 1.82 ± 0.99 | 1.25 ± 0.34 | 0.68 ± 0.35 | 0.96 ± 0.30 | 39 / 11 / 32 | 0.89 / 0.91 / 0.98 | 0 |
| ours_v2_beta1_tr_invest_oo | 5 (0,1,2,3,4) | 11/12.0/28.0; 16/0.0/40.0; 12/0.0/40.0 | 10.13 ± 0.97 | 2.16 ± 0.36 | 3.79 ± 0.69 | **2.97 ± 0.34** | 16.08 ± 1.52 | 1.82 ± 0.99 | 1.34 ± 0.55 | 0.87 ± 0.37 | 1.10 ± 0.33 | 39 / 11 / 23 | 0.89 / 0.92 / 0.99 | 0 |
| sim_design_composite_v2_beta1_tr | 5 (0,1,2,3,4) | 12/0.0/40.0; 14/0.0/40.0; 11/0.0/40.0 | 4.77 ± 0.60 | 2.60 ± 0.34 | 9.17 ± 4.76 | **5.88 ± 2.38** | 16.53 ± 5.19 | 1.64 ± 1.06 | 1.45 ± 0.38 | 6.21 ± 5.48 | 3.83 ± 2.64 | 35 / 23 / 30 | 0.93 / 0.79 / 0.95 | 0 |
| pbo_v2_beta1_tr | 5 (0,1,2,3,4) | 0/0.0/40.0; 0/0.0/40.0; 0/0.0/40.0 | 5.75 ± 0.82 | 2.12 ± 0.27 | 6.66 ± 0.95 | **4.39 ± 0.43** | 14.53 ± 0.72 | 0.50 ± 0.30 | 0.72 ± 0.19 | 0.91 ± 0.68 | 0.82 ± 0.32 | 33 / 18 / 33 | 0.45 / 0.75 / 0.48 | 0 |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 12/0.4/39.6; 14/2.2/37.8; 11/0.4/39.6 | 4.85 ± 0.62 | 2.70 ± 0.48 | 4.06 ± 0.43 | **3.38 ± 0.24** | 11.61 ± 0.58 | 1.27 ± 1.08 | 1.06 ± 0.52 | 1.48 ± 0.94 | 1.27 ± 0.51 | 34 / 16 / 29 | 0.93 / 0.93 / 0.98 | 0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 12/0.0/40.0; 14/0.0/40.0; 10/0.0/40.0 | 4.77 ± 0.60 | 2.18 ± 0.22 | 4.30 ± 0.37 | **3.24 ± 0.08** | 11.25 ± 0.60 | 1.64 ± 1.06 | 0.77 ± 0.22 | 1.64 ± 0.89 | 1.20 ± 0.45 | 35 / 16 / 28 | 0.93 / 0.93 / 0.98 | 0 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0/0.0/40.0; 0/0.0/40.0; 0/0.0/40.0 | 6.50 ± 0.43 | 2.27 ± 0.14 | 4.53 ± 0.59 | **3.40 ± 0.34** | 13.29 ± 1.11 | 0.59 ± 0.32 | 0.80 ± 0.18 | 2.86 ± 1.28 | 1.83 ± 0.66 | 30 / 10 / 26 | – / – / – | 0 |

Paired differences (first − second; negative = first better), mean ± SE (SE units) [seeds first better / seeds]

| comparison | A_{≥2} (primary) | F_{≥2} | A_1 | sum A (whole sequence) | A_2 | A_3 |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr − pbo_v2_beta1 | +3.00 ± 2.23 (+1.3 SE) [1/5] | +2.76 ± 2.43 (+1.1 SE) [3/5] | -1.64 ± 0.72 (-2.3 SE) [5/5] | +4.36 ± 4.82 (+0.9 SE) [2/5] | -0.21 ± 0.20 (-1.0 SE) [4/5] | +6.22 ± 4.29 (+1.4 SE) [1/5] |
| ours_v2_beta1_tr − sim_design_composite_v2_beta1_tr | +0.52 ± 0.58 (+0.9 SE) [2/5] | +0.76 ± 1.14 (+0.7 SE) [2/5] | +0.09 ± 0.10 (+0.9 SE) [1/5] | +1.12 ± 1.16 (+1.0 SE) [2/5] | -0.54 ± 0.35 (-1.5 SE) [3/5] | +1.57 ± 1.48 (+1.1 SE) [2/5] |
| ours_v2_beta1_tr − pbo_v2_beta1_tr | +2.01 ± 2.37 (+0.8 SE) [2/5] | +3.77 ± 2.69 (+1.4 SE) [1/5] | -0.89 ± 0.97 (-0.9 SE) [4/5] | +3.12 ± 5.57 (+0.6 SE) [3/5] | -0.07 ± 0.36 (-0.2 SE) [2/5] | +4.09 ± 4.59 (+0.9 SE) [2/5] |
| ours_v2_beta1_tr − ours_v2_beta1 | +3.02 ± 2.27 (+1.3 SE) [1/5] | +3.32 ± 2.86 (+1.2 SE) [2/5] | +0.00 ± 0.00 (+0.0 SE) [0/5] | +6.04 ± 4.54 (+1.3 SE) [1/5] | -0.65 ± 0.45 (-1.4 SE) [3/5] | +6.69 ± 4.60 (+1.5 SE) [1/5] |
| ours_v2_beta1_tr_mult − pbo_v2_beta1 | +0.01 ± 0.67 (+0.0 SE) [3/5] | -0.71 ± 0.94 (-0.8 SE) [3/5] | +1.35 ± 1.41 (+1.0 SE) [1/5] | +1.36 ± 2.32 (+0.6 SE) [3/5] | -0.55 ± 0.17 (-3.1 SE) [5/5] | +0.56 ± 1.29 (+0.4 SE) [3/5] |
| ours_v2_beta1_tr_mult − sim_design_composite_v2_beta1_tr | -2.48 ± 2.62 (-0.9 SE) [3/5] | -2.72 ± 2.79 (-1.0 SE) [3/5] | +3.08 ± 1.30 (+2.4 SE) [1/5] | -1.88 ± 5.86 (-0.3 SE) [2/5] | -0.87 ± 0.41 (-2.1 SE) [5/5] | -4.09 ± 5.27 (-0.8 SE) [2/5] |
| ours_v2_beta1_tr_mult − pbo_v2_beta1_tr | -0.99 ± 0.41 (-2.4 SE) [5/5] | +0.30 ± 0.56 (+0.5 SE) [1/5] | +2.10 ± 1.11 (+1.9 SE) [1/5] | +0.13 ± 0.87 (+0.1 SE) [2/5] | -0.40 ± 0.26 (-1.5 SE) [3/5] | -1.57 ± 0.97 (-1.6 SE) [4/5] |
| ours_v2_beta1_tr_mult − ours_v2_beta1 | +0.02 ± 0.57 (+0.0 SE) [3/5] | -0.16 ± 0.72 (-0.2 SE) [2/5] | +3.00 ± 1.26 (+2.4 SE) [1/5] | +3.04 ± 1.44 (+2.1 SE) [1/5] | -0.98 ± 0.54 (-1.8 SE) [4/5] | +1.03 ± 1.06 (+1.0 SE) [2/5] |
| ours_v2_beta1_tr_invest − pbo_v2_beta1 | +0.56 ± 0.62 (+0.9 SE) [1/5] | -0.86 ± 0.60 (-1.4 SE) [4/5] | +3.63 ± 1.17 (+3.1 SE) [0/5] | +4.74 ± 2.05 (+2.3 SE) [0/5] | -0.24 ± 0.17 (-1.4 SE) [3/5] | +1.36 ± 1.13 (+1.2 SE) [1/5] |
| ours_v2_beta1_tr_invest − sim_design_composite_v2_beta1_tr | -1.93 ± 2.79 (-0.7 SE) [2/5] | -2.87 ± 2.72 (-1.1 SE) [4/5] | +5.36 ± 0.76 (+7.1 SE) [0/5] | +1.50 ± 5.87 (+0.3 SE) [1/5] | -0.57 ± 0.40 (-1.4 SE) [4/5] | -3.29 ± 5.46 (-0.6 SE) [2/5] |
| ours_v2_beta1_tr_invest − pbo_v2_beta1_tr | -0.44 ± 0.82 (-0.5 SE) [3/5] | +0.15 ± 0.52 (+0.3 SE) [2/5] | +4.38 ± 0.86 (+5.1 SE) [0/5] | +3.51 ± 1.69 (+2.1 SE) [1/5] | -0.10 ± 0.28 (-0.4 SE) [3/5] | -0.77 ± 1.54 (-0.5 SE) [3/5] |
| ours_v2_beta1_tr_invest − ours_v2_beta1 | +0.57 ± 0.55 (+1.1 SE) [2/5] | -0.31 ± 0.61 (-0.5 SE) [3/5] | +5.27 ± 0.67 (+7.9 SE) [0/5] | +6.42 ± 1.44 (+4.5 SE) [0/5] | -0.68 ± 0.57 (-1.2 SE) [4/5] | +1.83 ± 0.85 (+2.1 SE) [1/5] |
| ours_v2_beta1_tr_invest_oo − pbo_v2_beta1 | -0.42 ± 0.48 (-0.9 SE) [3/5] | -0.72 ± 0.44 (-1.6 SE) [3/5] | +3.63 ± 1.17 (+3.1 SE) [0/5] | +2.78 ± 2.08 (+1.3 SE) [1/5] | -0.10 ± 0.28 (-0.4 SE) [3/5] | -0.74 ± 1.09 (-0.7 SE) [3/5] |
| ours_v2_beta1_tr_invest_oo − sim_design_composite_v2_beta1_tr | -2.91 ± 2.18 (-1.3 SE) [4/5] | -2.73 ± 2.38 (-1.1 SE) [4/5] | +5.36 ± 0.76 (+7.1 SE) [0/5] | -0.46 ± 4.69 (-0.1 SE) [2/5] | -0.43 ± 0.25 (-1.8 SE) [3/5] | -5.39 ± 4.50 (-1.2 SE) [4/5] |
| ours_v2_beta1_tr_invest_oo − pbo_v2_beta1_tr | -1.42 ± 0.63 (-2.2 SE) [5/5] | +0.29 ± 0.57 (+0.5 SE) [2/5] | +4.38 ± 0.86 (+5.1 SE) [0/5] | +1.55 ± 1.93 (+0.8 SE) [2/5] | +0.04 ± 0.62 (+0.1 SE) [2/5] | -2.87 ± 1.40 (-2.1 SE) [4/5] |
| ours_v2_beta1_tr_invest_oo − ours_v2_beta1 | -0.41 ± 0.28 (-1.5 SE) [4/5] | -0.17 ± 0.80 (-0.2 SE) [2/5] | +5.27 ± 0.67 (+7.9 SE) [0/5] | +4.46 ± 0.97 (+4.6 SE) [0/5] | -0.54 ± 0.32 (-1.7 SE) [4/5] | -0.27 ± 0.47 (-0.6 SE) [4/5] |
| sim_design_composite_v2_beta1_tr − sim_design_composite_v2_beta1 | +2.64 ± 2.43 (+1.1 SE) [1/5] | +2.62 ± 2.88 (+0.9 SE) [2/5] | +0.00 ± 0.00 (+0.0 SE) [0/5] | +5.28 ± 4.85 (+1.1 SE) [1/5] | +0.41 ± 0.28 (+1.5 SE) [1/5] | +4.87 ± 4.93 (+1.0 SE) [2/5] |
| sim_design_composite_v2_beta1_tr − pbo_v2_beta1 | +2.49 ± 2.30 (+1.1 SE) [3/5] | +2.00 ± 2.22 (+0.9 SE) [2/5] | -1.73 ± 0.67 (-2.6 SE) [5/5] | +3.24 ± 5.05 (+0.6 SE) [3/5] | +0.33 ± 0.29 (+1.1 SE) [2/5] | +4.64 ± 4.57 (+1.0 SE) [2/5] |
| pbo_v2_beta1_tr − pbo_v2_beta1 | +0.99 ± 0.58 (+1.7 SE) [1/5] | -1.01 ± 0.94 (-1.1 SE) [3/5] | -0.75 ± 0.97 (-0.8 SE) [4/5] | +1.24 ± 1.58 (+0.8 SE) [2/5] | -0.14 ± 0.39 (-0.4 SE) [2/5] | +2.13 ± 1.03 (+2.1 SE) [1/5] |
| ours_v2_beta1_tr_invest − ours_v2_beta1_tr | -2.45 ± 2.68 (-0.9 SE) [3/5] | -3.62 ± 2.78 (-1.3 SE) [3/5] | +5.27 ± 0.67 (+7.9 SE) [0/5] | +0.38 ± 5.53 (+0.1 SE) [1/5] | -0.03 ± 0.30 (-0.1 SE) [2/5] | -4.86 ± 5.10 (-1.0 SE) [3/5] |
| ours_v2_beta1_tr_mult − ours_v2_beta1_tr | -3.00 ± 2.60 (-1.2 SE) [3/5] | -3.47 ± 2.91 (-1.2 SE) [3/5] | +3.00 ± 1.26 (+2.4 SE) [1/5] | -3.00 ± 5.60 (-0.5 SE) [3/5] | -0.33 ± 0.14 (-2.4 SE) [4/5] | -5.66 ± 5.10 (-1.1 SE) [3/5] |

Decision rule (notes/17 §0d), per transfer version of ours:

- `ours_v2_beta1_tr`: vs PBO scratch +1.3 SE, vs sim+design transfer +0.9 SE (5 seeds); whole-sequence sum A 17.7 vs 13.3 / 16.5 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_mult`: vs PBO scratch +0.0 SE, vs sim+design transfer -0.9 SE (5 seeds); whole-sequence sum A 14.7 vs 13.3 / 16.5 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_invest`: vs PBO scratch +0.9 SE, vs sim+design transfer -0.7 SE (5 seeds); whole-sequence sum A 18.0 vs 13.3 / 16.5 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_invest_oo`: vs PBO scratch -0.9 SE, vs sim+design transfer -1.3 SE (5 seeds); whole-sequence sum A 16.1 vs 13.3 / 16.5 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**

Cost-weighted (effort E = N_O + c_D·N_D, from the same runs): mean over k ≥ 2 of regret/s at the last recommendation within E = 20·c_D; total effort over the sequence.

| method | c_D=1: regret at E=20c_D | total effort | c_D=2: regret at E=20c_D | total effort | c_D=4: regret at E=20c_D | total effort |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr | 6.56 ± 2.31 | 120 | 6.56 ± 2.31 | 238 | 6.56 ± 2.31 | 475 |
| ours_v2_beta1_tr_mult | 3.71 ± 0.92 | 120 | 3.71 ± 0.92 | 226 | 3.51 ± 0.95 | 438 |
| ours_v2_beta1_tr_invest | 2.94 ± 0.22 | 120 | 2.94 ± 0.22 | 228 | 2.94 ± 0.22 | 444 |
| ours_v2_beta1_tr_invest_oo | 3.05 ± 0.61 | 120 | 3.05 ± 0.61 | 228 | 3.05 ± 0.61 | 444 |
| sim_design_composite_v2_beta1_tr | 5.16 ± 2.58 | 120 | 5.16 ± 2.58 | 240 | 5.16 ± 2.58 | 480 |
| pbo_v2_beta1_tr | 5.04 ± 0.93 | 120 | 5.04 ± 0.93 | 240 | 5.04 ± 0.93 | 480 |
| ours_v2_beta1 | 2.29 ± 0.43 | 120 | 2.29 ± 0.43 | 237 | 2.29 ± 0.43 | 471 |
| sim_design_composite_v2_beta1 | 2.23 ± 0.36 | 120 | 2.23 ± 0.36 | 240 | 2.23 ± 0.36 | 480 |
| pbo_v2_beta1 | 3.08 ± 0.39 | 120 | 3.08 ± 0.39 | 240 | 3.08 ± 0.39 | 480 |

| cost-weighted paired difference at E = 20·c_D, k ≥ 2 | c_D=1 | c_D=2 | c_D=4 |
| --- | --- | --- | --- |
| ours_v2_beta1_tr − sim_design_composite_v2_beta1_tr | +1.40 ± 0.87 (+1.6 SE) [1/5] | +1.40 ± 0.87 (+1.6 SE) [1/5] | +1.40 ± 0.87 (+1.6 SE) [1/5] |
| ours_v2_beta1_tr_mult − sim_design_composite_v2_beta1_tr | -1.45 ± 2.76 (-0.5 SE) [2/5] | -1.45 ± 2.76 (-0.5 SE) [2/5] | -1.65 ± 2.73 (-0.6 SE) [3/5] |
| ours_v2_beta1_tr_invest − sim_design_composite_v2_beta1_tr | -2.22 ± 2.78 (-0.8 SE) [2/5] | -2.22 ± 2.78 (-0.8 SE) [2/5] | -2.22 ± 2.78 (-0.8 SE) [2/5] |
| ours_v2_beta1_tr_invest_oo − sim_design_composite_v2_beta1_tr | -2.12 ± 2.22 (-1.0 SE) [3/5] | -2.12 ± 2.22 (-1.0 SE) [3/5] | -2.12 ± 2.22 (-1.0 SE) [3/5] |

Diagnostic (ground truth, not available to methods): distance in outcome space from h_k(x*_k) to the nearest carried outcome-space point (outcome-duel profiles and earlier design duels' predicted outcome vectors), mean over seeds, k = 2..K: `ours_v2_beta1_tr` 0.097 / 0.164; `ours_v2_beta1_tr_mult` 0.076 / 0.166; `ours_v2_beta1_tr_invest` 0.098 / 0.148; `ours_v2_beta1_tr_invest_oo` 0.235 / 0.192; `sim_design_composite_v2_beta1_tr` 0.099 / 0.170.

## Sequence `RE33_shift`, 40 comparisons per problem, K = 3 (regret in noise scales, s = 0.006415; code ec1575c3d4a956d0)

A_k = mean regret/s over the checkpoints of problem k (area under the curve); F_k = regret/s after the last comparison; T = comparisons to regret <= 2 s (budget + 5 if never).

| method | seeds | N_S/N_O/N_D per problem | A_1 | A_2 | A_3 | **A_{≥2}** | sum A | F_1 | F_2 | F_3 | F_{≥2} | T (k=1..K) | corr(ĝĥ, g∘h) at n=5, k=1..K | fit failures |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr | 3 (0,1,2) | 13/0.3/39.7; 13/0.0/40.0; 12/0.7/39.3 | 3.73 ± 0.25 | 3.65 ± 0.90 | 6.03 ± 0.41 | **4.84 ± 0.61** | 13.41 ± 1.26 | 1.36 ± 1.29 | 0.91 ± 0.10 | 0.93 ± 0.39 | 0.92 ± 0.15 | 22 / 22 / 33 | 0.39 / 0.70 / 0.93 | 0 |
| ours_v2_beta1_tr_mult | 3 (0,1,2) | 12/7.3/32.7; 13/2.0/38.0; 14/15.7/24.3 | 5.33 ± 1.15 | 3.53 ± 0.61 | 10.03 ± 2.48 | **6.78 ± 1.19** | 18.88 ± 1.33 | 0.14 ± 0.11 | 0.95 ± 0.16 | 8.78 ± 3.80 | 4.86 ± 1.92 | 30 / 20 / 38 | 0.84 / 0.85 / 0.93 | 0 |
| ours_v2_beta1_tr_invest | 3 (0,1,2) | 10/12.0/28.0; 14/0.0/40.0; 12/0.0/40.0 | 10.28 ± 1.58 | 2.65 ± 0.77 | 5.19 ± 0.85 | **3.92 ± 0.81** | 18.12 ± 2.49 | 1.34 ± 0.15 | 0.37 ± 0.18 | 0.23 ± 0.10 | 0.30 ± 0.06 | 33 / 18 / 13 | 0.81 / 0.84 / 0.99 | 0 |
| sim_design_composite_v2_beta1_tr | 3 (0,1,2) | 12/0.0/40.0; 13/0.0/40.0; 13/0.0/40.0 | 3.53 ± 0.05 | 3.66 ± 0.90 | 5.48 ± 0.75 | **4.57 ± 0.69** | 12.67 ± 1.39 | 1.60 ± 1.20 | 1.24 ± 0.24 | 0.25 ± 0.07 | 0.75 ± 0.10 | 15 / 13 / 28 | 0.31 / 0.61 / 0.94 | 0 |
| pbo_v2_beta1_tr | 3 (0,1,2) | 0/0.0/40.0; 0/0.0/40.0; 0/0.0/40.0 | 6.44 ± 1.17 | 2.61 ± 0.84 | 6.40 ± 1.23 | **4.50 ± 0.90** | 15.45 ± 0.87 | 0.17 ± 0.11 | 0.89 ± 0.49 | 0.64 ± 0.24 | 0.77 ± 0.36 | 27 / 7 / 35 | 0.47 / 0.51 / 0.63 | 0 |
| ours_v2_beta1 | 3 (0,1,2) | 13/0.3/39.7; 12/1.3/38.7; 13/0.7/39.3 | 3.73 ± 0.25 | 3.04 ± 0.31 | 3.81 ± 0.91 | **3.42 ± 0.30** | 10.58 ± 0.84 | 1.36 ± 1.29 | 0.87 ± 0.11 | 0.49 ± 0.29 | 0.68 ± 0.12 | 22 / 15 / 15 | 0.39 / 0.76 / 0.96 | 0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 12/0.0/40.0; 12/0.0/40.0; 13/0.0/40.0 | 3.53 ± 0.05 | 3.12 ± 0.44 | 3.93 ± 0.88 | **3.52 ± 0.26** | 10.58 ± 0.56 | 1.60 ± 1.20 | 0.80 ± 0.42 | 0.57 ± 0.27 | 0.68 ± 0.27 | 15 / 20 / 18 | 0.31 / 0.81 / 0.86 | 0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0/0.0/40.0; 0/0.0/40.0; 0/0.0/40.0 | 9.42 ± 2.20 | 4.18 ± 0.80 | 4.22 ± 0.30 | **4.20 ± 0.38** | 17.82 ± 2.75 | 1.22 ± 0.56 | 1.46 ± 0.64 | 0.46 ± 0.20 | 0.96 ± 0.22 | 40 / 27 / 27 | – / – / – | 0 |

Paired differences (first − second; negative = first better), mean ± SE (SE units) [seeds first better / seeds]

| comparison | A_{≥2} (primary) | F_{≥2} | A_1 | sum A (whole sequence) | A_2 | A_3 |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr − pbo_v2_beta1 | +0.64 ± 0.24 (+2.7 SE) [0/3] | -0.04 ± 0.28 (-0.1 SE) [1/3] | -5.70 ± 2.03 (-2.8 SE) [3/3] | -4.41 ± 1.62 (-2.7 SE) [3/3] | -0.53 ± 0.11 (-4.9 SE) [3/3] | +1.82 ± 0.38 (+4.8 SE) [0/3] |
| ours_v2_beta1_tr − sim_design_composite_v2_beta1_tr | +0.27 ± 0.19 (+1.4 SE) [0/3] | +0.17 ± 0.08 (+2.0 SE) [0/3] | +0.20 ± 0.20 (+1.0 SE) [0/3] | +0.74 ± 0.57 (+1.3 SE) [0/3] | -0.02 ± 0.02 (-1.0 SE) [1/3] | +0.56 ± 0.40 (+1.4 SE) [0/3] |
| ours_v2_beta1_tr − pbo_v2_beta1_tr | +0.34 ± 1.51 (+0.2 SE) [1/3] | +0.15 ± 0.51 (+0.3 SE) [2/3] | -2.71 ± 1.27 (-2.1 SE) [3/3] | -2.04 ± 2.08 (-1.0 SE) [2/3] | +1.04 ± 1.68 (+0.6 SE) [1/3] | -0.37 ± 1.63 (-0.2 SE) [2/3] |
| ours_v2_beta1_tr − ours_v2_beta1 | +1.42 ± 0.64 (+2.2 SE) [0/3] | +0.23 ± 0.18 (+1.3 SE) [1/3] | +0.00 ± 0.00 (+0.0 SE) [0/3] | +2.83 ± 1.28 (+2.2 SE) [0/3] | +0.61 ± 1.09 (+0.6 SE) [1/3] | +2.22 ± 1.11 (+2.0 SE) [0/3] |
| ours_v2_beta1_tr_mult − pbo_v2_beta1 | +2.58 ± 1.31 (+2.0 SE) [0/3] | +3.90 ± 1.98 (+2.0 SE) [0/3] | -4.10 ± 1.12 (-3.7 SE) [3/3] | +1.06 ± 3.64 (+0.3 SE) [2/3] | -0.65 ± 1.34 (-0.5 SE) [2/3] | +5.81 ± 2.18 (+2.7 SE) [0/3] |
| ours_v2_beta1_tr_mult − sim_design_composite_v2_beta1_tr | +2.21 ± 1.39 (+1.6 SE) [0/3] | +4.11 ± 2.02 (+2.0 SE) [0/3] | +1.79 ± 1.10 (+1.6 SE) [1/3] | +6.21 ± 1.72 (+3.6 SE) [0/3] | -0.13 ± 1.45 (-0.1 SE) [2/3] | +4.55 ± 1.97 (+2.3 SE) [0/3] |
| ours_v2_beta1_tr_mult − pbo_v2_beta1_tr | +2.27 ± 1.20 (+1.9 SE) [0/3] | +4.10 ± 1.59 (+2.6 SE) [0/3] | -1.11 ± 1.43 (-0.8 SE) [2/3] | +3.43 ± 1.01 (+3.4 SE) [0/3] | +0.92 ± 0.75 (+1.2 SE) [0/3] | +3.63 ± 3.07 (+1.2 SE) [1/3] |
| ours_v2_beta1_tr_mult − ours_v2_beta1 | +3.35 ± 1.49 (+2.3 SE) [0/3] | +4.18 ± 1.89 (+2.2 SE) [0/3] | +1.60 ± 0.94 (+1.7 SE) [1/3] | +8.30 ± 2.17 (+3.8 SE) [0/3] | +0.49 ± 0.69 (+0.7 SE) [1/3] | +6.21 ± 3.38 (+1.8 SE) [1/3] |
| ours_v2_beta1_tr_invest − pbo_v2_beta1 | -0.28 ± 1.14 (-0.2 SE) [2/3] | -0.66 ± 0.26 (-2.6 SE) [3/3] | +0.86 ± 2.60 (+0.3 SE) [1/3] | +0.30 ± 4.87 (+0.1 SE) [2/3] | -1.52 ± 1.57 (-1.0 SE) [2/3] | +0.97 ± 0.72 (+1.3 SE) [1/3] |
| ours_v2_beta1_tr_invest − sim_design_composite_v2_beta1_tr | -0.65 ± 1.40 (-0.5 SE) [2/3] | -0.45 ± 0.17 (-2.7 SE) [3/3] | +6.75 ± 1.55 (+4.3 SE) [0/3] | +5.45 ± 3.87 (+1.4 SE) [1/3] | -1.01 ± 1.67 (-0.6 SE) [2/3] | -0.29 ± 1.19 (-0.2 SE) [1/3] |
| ours_v2_beta1_tr_invest − pbo_v2_beta1_tr | -0.58 ± 0.32 (-1.8 SE) [3/3] | -0.47 ± 0.31 (-1.5 SE) [2/3] | +3.84 ± 2.65 (+1.4 SE) [1/3] | +2.67 ± 2.06 (+1.3 SE) [1/3] | +0.05 ± 0.32 (+0.1 SE) [2/3] | -1.22 ± 0.95 (-1.3 SE) [2/3] |
| ours_v2_beta1_tr_invest − ours_v2_beta1 | +0.50 ± 1.01 (+0.5 SE) [2/3] | -0.38 ± 0.11 (-3.6 SE) [3/3] | +6.55 ± 1.40 (+4.7 SE) [0/3] | +7.54 ± 2.55 (+3.0 SE) [0/3] | -0.38 ± 0.64 (-0.6 SE) [2/3] | +1.37 ± 1.61 (+0.9 SE) [1/3] |
| sim_design_composite_v2_beta1_tr − sim_design_composite_v2_beta1 | +1.05 ± 0.64 (+1.6 SE) [0/3] | +0.07 ± 0.37 (+0.2 SE) [2/3] | +0.00 ± 0.00 (+0.0 SE) [0/3] | +2.09 ± 1.28 (+1.6 SE) [0/3] | +0.54 ± 1.06 (+0.5 SE) [1/3] | +1.55 ± 1.44 (+1.1 SE) [1/3] |
| sim_design_composite_v2_beta1_tr − pbo_v2_beta1 | +0.37 ± 0.32 (+1.2 SE) [0/3] | -0.21 ± 0.20 (-1.1 SE) [2/3] | -5.89 ± 2.16 (-2.7 SE) [3/3] | -5.15 ± 2.00 (-2.6 SE) [3/3] | -0.51 ± 0.11 (-4.8 SE) [3/3] | +1.26 ± 0.56 (+2.3 SE) [0/3] |
| pbo_v2_beta1_tr − pbo_v2_beta1 | +0.31 ± 1.27 (+0.2 SE) [1/3] | -0.19 ± 0.39 (-0.5 SE) [1/3] | -2.98 ± 1.95 (-1.5 SE) [3/3] | -2.37 ± 3.62 (-0.7 SE) [2/3] | -1.57 ± 1.59 (-1.0 SE) [2/3] | +2.18 ± 1.34 (+1.6 SE) [1/3] |
| ours_v2_beta1_tr_invest − ours_v2_beta1_tr | -0.92 ± 1.38 (-0.7 SE) [2/3] | -0.62 ± 0.20 (-3.1 SE) [3/3] | +6.55 ± 1.40 (+4.7 SE) [0/3] | +4.71 ± 3.68 (+1.3 SE) [1/3] | -0.99 ± 1.67 (-0.6 SE) [2/3] | -0.85 ± 1.10 (-0.8 SE) [2/3] |
| ours_v2_beta1_tr_mult − ours_v2_beta1_tr | +1.94 ± 1.49 (+1.3 SE) [1/3] | +3.94 ± 2.05 (+1.9 SE) [1/3] | +1.60 ± 0.94 (+1.7 SE) [1/3] | +5.47 ± 2.03 (+2.7 SE) [0/3] | -0.12 ± 1.45 (-0.1 SE) [2/3] | +3.99 ± 2.32 (+1.7 SE) [1/3] |

Decision rule (notes/17 §0d), per transfer version of ours:

- `ours_v2_beta1_tr`: vs PBO scratch +2.7 SE, vs sim+design transfer +1.4 SE (3 seeds); whole-sequence sum A 13.4 vs 17.8 / 12.7 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_mult`: vs PBO scratch +2.0 SE, vs sim+design transfer +1.6 SE (3 seeds); whole-sequence sum A 18.9 vs 17.8 / 12.7 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_invest`: vs PBO scratch -0.2 SE, vs sim+design transfer -0.5 SE (3 seeds); whole-sequence sum A 18.1 vs 17.8 / 12.7 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**

Cost-weighted (effort E = N_O + c_D·N_D, from the same runs): mean over k ≥ 2 of regret/s at the last recommendation within E = 20·c_D; total effort over the sequence.

| method | c_D=1: regret at E=20c_D | total effort | c_D=2: regret at E=20c_D | total effort | c_D=4: regret at E=20c_D | total effort |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr | 2.91 ± 0.23 | 120 | 2.91 ± 0.23 | 239 | 2.91 ± 0.23 | 477 |
| ours_v2_beta1_tr_mult | 6.46 ± 1.54 | 120 | 6.48 ± 1.55 | 215 | 6.48 ± 1.55 | 405 |
| ours_v2_beta1_tr_invest | 3.06 ± 0.66 | 120 | 3.06 ± 0.66 | 228 | 3.06 ± 0.66 | 444 |
| sim_design_composite_v2_beta1_tr | 2.69 ± 0.31 | 120 | 2.69 ± 0.31 | 240 | 2.69 ± 0.31 | 480 |
| pbo_v2_beta1_tr | 5.57 ± 2.11 | 120 | 5.57 ± 2.11 | 240 | 5.57 ± 2.11 | 480 |
| ours_v2_beta1 | 2.00 ± 0.52 | 120 | 2.00 ± 0.52 | 238 | 2.00 ± 0.52 | 473 |
| sim_design_composite_v2_beta1 | 2.66 ± 0.51 | 120 | 2.66 ± 0.51 | 240 | 2.66 ± 0.51 | 480 |
| pbo_v2_beta1 | 5.44 ± 0.49 | 120 | 5.44 ± 0.49 | 240 | 5.44 ± 0.49 | 480 |

| cost-weighted paired difference at E = 20·c_D, k ≥ 2 | c_D=1 | c_D=2 | c_D=4 |
| --- | --- | --- | --- |
| ours_v2_beta1_tr − sim_design_composite_v2_beta1_tr | +0.22 ± 0.34 (+0.6 SE) [1/3] | +0.22 ± 0.34 (+0.6 SE) [1/3] | +0.22 ± 0.34 (+0.6 SE) [1/3] |
| ours_v2_beta1_tr_mult − sim_design_composite_v2_beta1_tr | +3.78 ± 1.85 (+2.0 SE) [0/3] | +3.80 ± 1.85 (+2.0 SE) [0/3] | +3.80 ± 1.85 (+2.0 SE) [0/3] |
| ours_v2_beta1_tr_invest − sim_design_composite_v2_beta1_tr | +0.38 ± 0.35 (+1.1 SE) [0/3] | +0.38 ± 0.35 (+1.1 SE) [0/3] | +0.38 ± 0.35 (+1.1 SE) [0/3] |

Diagnostic (ground truth, not available to methods): distance in outcome space from h_k(x*_k) to the nearest carried outcome-space point (outcome-duel profiles and earlier design duels' predicted outcome vectors), mean over seeds, k = 2..K: `ours_v2_beta1_tr` 0.110 / 0.060; `ours_v2_beta1_tr_mult` 0.129 / 0.067; `ours_v2_beta1_tr_invest` 0.134 / 0.059; `sim_design_composite_v2_beta1_tr` 0.097 / 0.063.

## Sequence `RE37_far`, 40 comparisons per problem, K = 3 (regret in noise scales, s = 0.01699; code ec1575c3d4a956d0)

A_k = mean regret/s over the checkpoints of problem k (area under the curve); F_k = regret/s after the last comparison; T = comparisons to regret <= 2 s (budget + 5 if never).

| method | seeds | N_S/N_O/N_D per problem | A_1 | A_2 | A_3 | **A_{≥2}** | sum A | F_1 | F_2 | F_3 | F_{≥2} | T (k=1..K) | corr(ĝĥ, g∘h) at n=5, k=1..K | fit failures |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr | 3 (0,1,2) | 11/1.3/38.7; 13/0.7/39.3; 13/0.0/40.0 | 2.45 ± 0.37 | 1.65 ± 0.22 | 2.45 ± 0.36 | **2.05 ± 0.23** | 6.54 ± 0.44 | 0.63 ± 0.19 | 1.28 ± 0.36 | 0.88 ± 0.20 | 1.08 ± 0.25 | 25 / 8 / 20 | 0.63 / 0.90 / 0.19 | 0 |
| ours_v2_beta1_tr_mult | 3 (0,1,2) | 10/13.7/26.3; 11/2.0/38.0; 11/0.0/40.0 | 2.73 ± 0.63 | 1.32 ± 0.15 | 2.36 ± 0.45 | **1.84 ± 0.30** | 6.40 ± 0.72 | 1.19 ± 0.88 | 0.53 ± 0.24 | 0.84 ± 0.21 | 0.68 ± 0.09 | 23 / 10 / 17 | 0.67 / 0.91 / 0.69 | 0 |
| ours_v2_beta1_tr_invest | 3 (0,1,2) | 10/12.3/27.7; 12/0.0/40.0; 14/0.0/40.0 | 4.37 ± 0.26 | 1.54 ± 0.08 | 2.30 ± 0.36 | **1.92 ± 0.18** | 8.21 ± 0.59 | 2.18 ± 1.06 | 1.03 ± 0.24 | 1.06 ± 0.17 | 1.05 ± 0.10 | 42 / 15 / 25 | 0.35 / 0.91 / 0.74 | 0 |
| sim_design_composite_v2_beta1_tr | 3 (0,1,2) | 11/0.0/40.0; 12/0.0/40.0; 12/0.0/40.0 | 2.30 ± 0.43 | 1.16 ± 0.37 | 2.67 ± 0.43 | **1.91 ± 0.37** | 6.13 ± 0.96 | 1.09 ± 0.29 | 0.34 ± 0.15 | 1.10 ± 0.24 | 0.72 ± 0.18 | 15 / 7 / 27 | 0.68 / 0.53 / 0.66 | 0 |
| pbo_v2_beta1_tr | 3 (0,1,2) | 0/0.0/40.0; 0/0.0/40.0; 0/0.0/40.0 | 2.33 ± 0.45 | 1.38 ± 0.16 | 2.18 ± 0.26 | **1.78 ± 0.11** | 5.89 ± 0.48 | 0.34 ± 0.15 | 1.32 ± 0.21 | 0.55 ± 0.26 | 0.93 ± 0.09 | 25 / 7 / 22 | 0.80 / 0.20 / 0.41 | 0 |
| ours_v2_beta1 | 3 (0,1,2) | 11/1.3/38.7; 11/1.0/39.0; 12/1.7/38.3 | 2.45 ± 0.37 | 1.56 ± 0.18 | 1.92 ± 0.34 | **1.74 ± 0.25** | 5.92 ± 0.68 | 0.63 ± 0.19 | 1.27 ± 0.24 | 0.49 ± 0.21 | 0.88 ± 0.21 | 25 / 17 / 12 | 0.63 / 0.83 / 0.57 | 0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 11/0.0/40.0; 11/0.0/40.0; 11/0.0/40.0 | 2.30 ± 0.43 | 1.36 ± 0.16 | 1.89 ± 0.37 | **1.63 ± 0.13** | 5.56 ± 0.22 | 1.09 ± 0.29 | 0.89 ± 0.37 | 0.27 ± 0.06 | 0.58 ± 0.16 | 15 / 15 / 10 | 0.68 / 0.83 / 0.72 | 0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0/0.0/40.0; 0/0.0/40.0; 0/0.0/40.0 | 2.21 ± 0.50 | 1.72 ± 0.24 | 2.14 ± 0.20 | **1.93 ± 0.22** | 6.08 ± 0.48 | 1.41 ± 0.85 | 1.38 ± 0.39 | 0.81 ± 0.35 | 1.10 ± 0.36 | 7 / 5 / 8 | – / – / – | 0 |

Paired differences (first − second; negative = first better), mean ± SE (SE units) [seeds first better / seeds]

| comparison | A_{≥2} (primary) | F_{≥2} | A_1 | sum A (whole sequence) | A_2 | A_3 |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr − pbo_v2_beta1 | +0.11 ± 0.35 (+0.3 SE) [2/3] | -0.02 ± 0.45 (-0.0 SE) [2/3] | +0.23 ± 0.69 (+0.3 SE) [1/3] | +0.46 ± 0.80 (+0.6 SE) [1/3] | -0.07 ± 0.44 (-0.2 SE) [1/3] | +0.30 ± 0.39 (+0.8 SE) [1/3] |
| ours_v2_beta1_tr − sim_design_composite_v2_beta1_tr | +0.13 ± 0.47 (+0.3 SE) [1/3] | +0.36 ± 0.23 (+1.6 SE) [0/3] | +0.14 ± 0.58 (+0.2 SE) [1/3] | +0.41 ± 0.59 (+0.7 SE) [1/3] | +0.49 ± 0.53 (+0.9 SE) [1/3] | -0.22 ± 0.56 (-0.4 SE) [2/3] |
| ours_v2_beta1_tr − pbo_v2_beta1_tr | +0.26 ± 0.30 (+0.9 SE) [1/3] | +0.15 ± 0.19 (+0.8 SE) [1/3] | +0.12 ± 0.77 (+0.2 SE) [1/3] | +0.65 ± 0.68 (+1.0 SE) [1/3] | +0.27 ± 0.08 (+3.4 SE) [0/3] | +0.26 ± 0.62 (+0.4 SE) [1/3] |
| ours_v2_beta1_tr − ours_v2_beta1 | +0.31 ± 0.48 (+0.6 SE) [1/3] | +0.20 ± 0.41 (+0.5 SE) [2/3] | +0.00 ± 0.00 (+0.0 SE) [0/3] | +0.62 ± 0.96 (+0.6 SE) [1/3] | +0.09 ± 0.37 (+0.2 SE) [2/3] | +0.53 ± 0.70 (+0.8 SE) [1/3] |
| ours_v2_beta1_tr_mult − pbo_v2_beta1 | -0.09 ± 0.08 (-1.1 SE) [2/3] | -0.41 ± 0.44 (-0.9 SE) [1/3] | +0.51 ± 1.03 (+0.5 SE) [1/3] | +0.33 ± 1.07 (+0.3 SE) [1/3] | -0.40 ± 0.09 (-4.4 SE) [3/3] | +0.21 ± 0.26 (+0.8 SE) [1/3] |
| ours_v2_beta1_tr_mult − sim_design_composite_v2_beta1_tr | -0.07 ± 0.07 (-1.0 SE) [2/3] | -0.04 ± 0.28 (-0.1 SE) [2/3] | +0.42 ± 0.36 (+1.2 SE) [1/3] | +0.28 ± 0.49 (+0.6 SE) [1/3] | +0.16 ± 0.24 (+0.7 SE) [1/3] | -0.31 ± 0.14 (-2.2 SE) [3/3] |
| ours_v2_beta1_tr_mult − pbo_v2_beta1_tr | +0.06 ± 0.40 (+0.1 SE) [2/3] | -0.25 ± 0.18 (-1.4 SE) [2/3] | +0.40 ± 0.21 (+2.0 SE) [0/3] | +0.52 ± 0.87 (+0.6 SE) [1/3] | -0.06 ± 0.29 (-0.2 SE) [2/3] | +0.17 ± 0.58 (+0.3 SE) [1/3] |
| ours_v2_beta1_tr_mult − ours_v2_beta1 | +0.10 ± 0.41 (+0.2 SE) [1/3] | -0.20 ± 0.27 (-0.7 SE) [2/3] | +0.28 ± 0.90 (+0.3 SE) [2/3] | +0.48 ± 1.21 (+0.4 SE) [1/3] | -0.24 ± 0.20 (-1.2 SE) [3/3] | +0.44 ± 0.63 (+0.7 SE) [1/3] |
| ours_v2_beta1_tr_invest − pbo_v2_beta1 | -0.01 ± 0.37 (-0.0 SE) [1/3] | -0.05 ± 0.27 (-0.2 SE) [1/3] | +2.16 ± 0.40 (+5.4 SE) [0/3] | +2.13 ± 0.71 (+3.0 SE) [0/3] | -0.18 ± 0.22 (-0.8 SE) [2/3] | +0.15 ± 0.52 (+0.3 SE) [1/3] |
| ours_v2_beta1_tr_invest − sim_design_composite_v2_beta1_tr | +0.01 ± 0.52 (+0.0 SE) [1/3] | +0.33 ± 0.09 (+3.5 SE) [0/3] | +2.07 ± 0.58 (+3.6 SE) [0/3] | +2.08 ± 1.55 (+1.3 SE) [1/3] | +0.38 ± 0.37 (+1.0 SE) [1/3] | -0.37 ± 0.70 (-0.5 SE) [1/3] |
| ours_v2_beta1_tr_invest − pbo_v2_beta1_tr | +0.14 ± 0.08 (+1.7 SE) [0/3] | +0.11 ± 0.05 (+2.1 SE) [0/3] | +2.05 ± 0.43 (+4.8 SE) [0/3] | +2.32 ± 0.57 (+4.0 SE) [0/3] | +0.16 ± 0.24 (+0.7 SE) [1/3] | +0.11 ± 0.23 (+0.5 SE) [1/3] |
| ours_v2_beta1_tr_invest − ours_v2_beta1 | +0.18 ± 0.16 (+1.2 SE) [1/3] | +0.17 ± 0.17 (+1.0 SE) [1/3] | +1.93 ± 0.62 (+3.1 SE) [0/3] | +2.29 ± 0.88 (+2.6 SE) [0/3] | -0.02 ± 0.10 (-0.2 SE) [2/3] | +0.38 ± 0.24 (+1.6 SE) [1/3] |
| sim_design_composite_v2_beta1_tr − sim_design_composite_v2_beta1 | +0.29 ± 0.46 (+0.6 SE) [1/3] | +0.14 ± 0.05 (+3.0 SE) [0/3] | +0.00 ± 0.00 (+0.0 SE) [0/3] | +0.57 ± 0.93 (+0.6 SE) [1/3] | -0.20 ± 0.23 (-0.9 SE) [2/3] | +0.77 ± 0.72 (+1.1 SE) [1/3] |
| sim_design_composite_v2_beta1_tr − pbo_v2_beta1 | -0.02 ± 0.16 (-0.1 SE) [2/3] | -0.38 ± 0.23 (-1.6 SE) [2/3] | +0.09 ± 0.92 (+0.1 SE) [1/3] | +0.05 ± 1.10 (+0.0 SE) [1/3] | -0.56 ± 0.16 (-3.5 SE) [3/3] | +0.52 ± 0.23 (+2.3 SE) [0/3] |
| pbo_v2_beta1_tr − pbo_v2_beta1 | -0.15 ± 0.31 (-0.5 SE) [1/3] | -0.17 ± 0.32 (-0.5 SE) [2/3] | +0.11 ± 0.83 (+0.1 SE) [1/3] | -0.19 ± 0.91 (-0.2 SE) [2/3] | -0.34 ± 0.36 (-0.9 SE) [2/3] | +0.04 ± 0.34 (+0.1 SE) [2/3] |
| ours_v2_beta1_tr_invest − ours_v2_beta1_tr | -0.13 ± 0.37 (-0.3 SE) [2/3] | -0.03 ± 0.24 (-0.1 SE) [1/3] | +1.93 ± 0.62 (+3.1 SE) [0/3] | +1.67 ± 1.02 (+1.6 SE) [0/3] | -0.11 ± 0.29 (-0.4 SE) [2/3] | -0.15 ± 0.67 (-0.2 SE) [2/3] |
| ours_v2_beta1_tr_mult − ours_v2_beta1_tr | -0.21 ± 0.41 (-0.5 SE) [2/3] | -0.40 ± 0.31 (-1.3 SE) [2/3] | +0.28 ± 0.90 (+0.3 SE) [2/3] | -0.13 ± 0.28 (-0.5 SE) [1/3] | -0.33 ± 0.36 (-0.9 SE) [2/3] | -0.09 ± 0.49 (-0.2 SE) [1/3] |

Decision rule (notes/17 §0d), per transfer version of ours:

- `ours_v2_beta1_tr`: vs PBO scratch +0.3 SE, vs sim+design transfer +0.3 SE (3 seeds); whole-sequence sum A 6.5 vs 6.1 / 6.1 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_mult`: vs PBO scratch -1.1 SE, vs sim+design transfer -1.0 SE (3 seeds); whole-sequence sum A 6.4 vs 6.1 / 6.1 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**
- `ours_v2_beta1_tr_invest`: vs PBO scratch -0.0 SE, vs sim+design transfer +0.0 SE (3 seeds); whole-sequence sum A 8.2 vs 6.1 / 6.1 → **refuted for outcome comparisons (sim+design with transfer within 2 SE or better)**

Cost-weighted (effort E = N_O + c_D·N_D, from the same runs): mean over k ≥ 2 of regret/s at the last recommendation within E = 20·c_D; total effort over the sequence.

| method | c_D=1: regret at E=20c_D | total effort | c_D=2: regret at E=20c_D | total effort | c_D=4: regret at E=20c_D | total effort |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1_tr | 1.38 ± 0.22 | 120 | 1.38 ± 0.22 | 238 | 1.38 ± 0.22 | 474 |
| ours_v2_beta1_tr_mult | 2.26 ± 0.97 | 120 | 2.26 ± 0.97 | 224 | 2.26 ± 0.97 | 433 |
| ours_v2_beta1_tr_invest | 2.42 ± 0.52 | 120 | 2.42 ± 0.52 | 228 | 2.42 ± 0.52 | 443 |
| sim_design_composite_v2_beta1_tr | 2.37 ± 0.73 | 120 | 2.37 ± 0.73 | 240 | 2.37 ± 0.73 | 480 |
| pbo_v2_beta1_tr | 1.59 ± 0.31 | 120 | 1.59 ± 0.31 | 240 | 1.59 ± 0.31 | 480 |
| ours_v2_beta1 | 1.95 ± 0.22 | 120 | 1.95 ± 0.22 | 236 | 1.95 ± 0.22 | 468 |
| sim_design_composite_v2_beta1 | 1.81 ± 0.38 | 120 | 1.81 ± 0.38 | 240 | 1.81 ± 0.38 | 480 |
| pbo_v2_beta1 | 2.77 ± 0.25 | 120 | 2.77 ± 0.25 | 240 | 2.77 ± 0.25 | 480 |

| cost-weighted paired difference at E = 20·c_D, k ≥ 2 | c_D=1 | c_D=2 | c_D=4 |
| --- | --- | --- | --- |
| ours_v2_beta1_tr − sim_design_composite_v2_beta1_tr | -1.00 ± 0.77 (-1.3 SE) [3/3] | -1.00 ± 0.77 (-1.3 SE) [3/3] | -1.00 ± 0.77 (-1.3 SE) [3/3] |
| ours_v2_beta1_tr_mult − sim_design_composite_v2_beta1_tr | -0.11 ± 0.40 (-0.3 SE) [1/3] | -0.11 ± 0.40 (-0.3 SE) [1/3] | -0.11 ± 0.40 (-0.3 SE) [1/3] |
| ours_v2_beta1_tr_invest − sim_design_composite_v2_beta1_tr | +0.05 ± 1.15 (+0.0 SE) [2/3] | +0.05 ± 1.15 (+0.0 SE) [2/3] | +0.05 ± 1.15 (+0.0 SE) [2/3] |

Diagnostic (ground truth, not available to methods): distance in outcome space from h_k(x*_k) to the nearest carried outcome-space point (outcome-duel profiles and earlier design duels' predicted outcome vectors), mean over seeds, k = 2..K: `ours_v2_beta1_tr` 0.125 / 0.180; `ours_v2_beta1_tr_mult` 0.107 / 0.157; `ours_v2_beta1_tr_invest` 0.120 / 0.172; `sim_design_composite_v2_beta1_tr` 0.100 / 0.181.
