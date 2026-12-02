| problem | g | a | d | m | λ | s | sd(U)/s | cost of ignoring a / s: cached maximiser [min, max over near-maximisers] | best corner / s | optimum coords on boundary | eval ms (1 pt / 4096 batch) | pass | fails on |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37 | chebyshev | held_back | 4 | 2 | 1.37 | 0.01644 | 7.7 | 10.0 [8.2, 16.7] | 0.2 | 3/4 | 0.34 / 1 | no | best corner >= 3 s |
| RE37 | target_then_min | held_back | 4 | 2 | 0.743 | 0.06797 | 10.5 | 10.0 [8.9, 14.9] | 2.5 | 3/4 | 0.34 / 2 | no | best corner >= 3 s |
| RE37 | priority | held_back | 4 | 2 | 0.54 | 0.06421 | 5.1 | 10.0 [7.3, 10.8] | 0.0 | 4/4 | 0.36 / 1 | no | best corner >= 3 s |
| RE37 | chebyshev | bump[0, 1, 2] | 4 | 2 | 3.93 | 0.01644 | 21.6 | 10.0 [5.4, 15.6] | 20.1 | 1/4 | 0.37 / 1 | yes |  |
| RE37 | target_then_min | bump[0, 1, 2] | 4 | 2 | 2.04 | 0.06797 | 20.2 | 10.0 [8.4, 11.9] | 16.0 | 1/4 | 0.33 / 1 | yes |  |
| RE37 | priority | bump[0, 1, 2] | 4 | 2 | 2.69 | 0.06421 | 16.3 | 10.0 [9.2, 10.1] | 10.0 | 0/4 | 0.46 / 1 | yes |  |
| RE21 | chebyshev | bump[0, 1, 2] | 4 | 1 | 1.82 | 0.078 | 6.6 | 10.0 [9.2, 10.1] | 5.6 | 1/4 | 0.12 / 1 | yes |  |
| RE21 | target_then_min | bump[0, 1, 2] | 4 | 1 | 1.82 | 0.07428 | 6.6 | 10.0 [9.2, 10.1] | 5.6 | 1/4 | 0.16 / 1 | no | duplicate: m = 1, all three g are affine in the single outcome (chebyshev kept) |
| RE21 | priority | bump[0, 1, 2] | 4 | 1 | 1.82 | 0.07428 | 6.6 | 10.0 [9.2, 10.1] | 5.6 | 1/4 | 0.12 / 1 | no | duplicate: m = 1, all three g are affine in the single outcome (chebyshev kept) |
| RE35 | chebyshev | held_back | 7 | 2 | none | 0.0274 | | | | | 0.43 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=20 is 0.51 s < 10 s |
| RE35 | target_then_min | held_back | 7 | 2 | none | 0.06022 | | | | | 0.46 / 2 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=20 is 2.49 s < 10 s |
| RE35 | priority | held_back | 7 | 2 | none | 0.06733 | | | | | 0.48 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=20 is 0.51 s < 10 s |
| RE35 | chebyshev | bump[0, 1, 2] | 7 | 2 | 1.09 | 0.0274 | 7.2 | 10.3 [10.2, 10.7] | 3.9 | 0/7 | 0.48 / 2 | yes |  |
| RE35 | target_then_min | bump[0, 1, 2] | 7 | 2 | 0.32 | 0.06022 | 16.3 | 10.3 [9.8, 10.4] | 4.3 | 0/7 | 0.48 / 3 | yes |  |
| RE35 | priority | bump[0, 1, 2] | 7 | 2 | 0.964 | 0.06733 | 8.4 | 10.1 [9.9, 10.5] | 3.9 | 0/7 | 0.73 / 2 | yes |  |
| RE61 | chebyshev | held_back | 3 | 5 | none | 0.009401 | | | | | 0.35 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=20 is -0.00 s < 10 s |
| RE61 | target_then_min | held_back | 3 | 5 | none | 0.1973 | | | | | 0.38 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=20 is -0.00 s < 10 s |
| RE61 | priority | held_back | 3 | 5 | none | 0.1623 | | | | | 0.36 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=20 is 0.02 s < 10 s |
| RE61 | chebyshev | bump[0, 1, 2] | 3 | 5 | 2.76 | 0.009401 | 12.1 | 10.0 [8.0, 12.2] | 17.8 | 0/3 | 0.36 / 1 | yes |  |
| RE61 | target_then_min | bump[0, 1, 2] | 3 | 5 | 1.15 | 0.1973 | 13.4 | 10.0 [7.4, 12.1] | 22.2 | 0/3 | 0.39 / 1 | yes |  |
| RE61 | priority | bump[0, 1, 2] | 3 | 5 | 2.38 | 0.1623 | 6.5 | 10.0 [8.5, 10.5] | 7.7 | 0/3 | 1.33 / 2 | yes |  |
| RE33 | chebyshev | held_back | 4 | 2 | 2.85 | 0.02696 | 455.3 | 10.0 [9.6, 10.1] | 0.9 | 2/4 | 0.37 / 1 | no | best corner >= 3 s; 2 <= sd(U)/s <= 30 |
| RE33 | target_then_min | held_back | 4 | 2 | 1.24 | 0.06921 | 437.5 | 10.1 [10.0, 10.2] | 0.1 | 2/4 | 25.38 / 5 | no | best corner >= 3 s; 2 <= sd(U)/s <= 30 |
| RE33 | priority | held_back | 4 | 2 | 2.56 | 0.07527 | 478.0 | 10.0 [9.9, 10.1] | 0.0 | 2/4 | 0.36 / 1 | no | best corner >= 3 s; 2 <= sd(U)/s <= 30 |
| RE33 | chebyshev | bump[0, 1, 2] | 4 | 2 | 0.821 | 0.02696 | 3.2 | 10.0 [9.4, 10.1] | 10.0 | 0/4 | 0.26 / 1 | yes |  |
| RE33 | target_then_min | bump[0, 1, 2] | 4 | 2 | 0.358 | 0.06921 | 7.7 | 10.0 [4.0, 10.1] | 9.5 | 0/4 | 0.28 / 1 | yes |  |
| RE33 | priority | bump[0, 1, 2] | 4 | 2 | 0.728 | 0.07527 | 3.3 | 10.0 [8.6, 10.1] | 8.1 | 1/4 | 0.23 / 1 | yes |  |
| RE31 | chebyshev | held_back | 3 | 2 | none | 0.0172 | | | | | 0.18 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE31 | target_then_min | held_back | 3 | 2 | none | 0.05603 | | | | | 0.19 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE31 | priority | held_back | 3 | 2 | none | 0.05317 | | | | | 0.21 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE31 | chebyshev | bump[0, 1, 2] | 3 | 2 | none | 0.0172 | | | | | 0.21 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE31 | target_then_min | bump[0, 1, 2] | 3 | 2 | none | 0.05603 | | | | | 0.21 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE31 | priority | bump[0, 1, 2] | 3 | 2 | none | 0.05317 | | | | | 0.19 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE41 | chebyshev | held_back | 7 | 3 | 2.85 | 0.01254 | 9.2 | 10.1 [6.2, 14.3] | 0.8 | 5/7 | 0.62 / 15 | no | best corner >= 3 s |
| RE41 | target_then_min | held_back | 7 | 3 | 0.545 | 0.1138 | 13.3 | 10.5 [7.5, 13.2] | 0.5 | 4/7 | 1.42 / 1 | no | best corner >= 3 s |
| RE41 | priority | held_back | 7 | 3 | 0.958 | 0.07374 | 3.0 | 10.0 [9.4, 10.2] | 0.7 | 6/7 | 0.85 / 1 | no | best corner >= 3 s |
| RE41 | chebyshev | bump[0, 1, 2] | 7 | 3 | 5.2 | 0.01254 | 15.6 | 10.0 [7.8, 13.5] | 15.3 | 2/7 | 0.60 / 2 | yes |  |
| RE41 | target_then_min | bump[0, 1, 2] | 7 | 3 | 0.956 | 0.1138 | 14.3 | 10.0 [7.2, 13.8] | 10.2 | 2/7 | 0.79 / 2 | yes |  |
| RE41 | priority | bump[0, 1, 2] | 7 | 3 | 1.5 | 0.07374 | 7.0 | 10.0 [9.2, 10.1] | 5.1 | 4/7 | 0.86 / 2 | yes |  |
| RE32 | chebyshev | held_back | 4 | 2 | 0.469 | 0.003001 | 89.6 | 10.0 [0.3, 17.8] | 0.2 | 1/4 | 0.35 / 1 | no | min cost over near-maximisers >= 3 s; best corner >= 3 s; 2 <= sd(U)/s <= 30 |
| RE32 | target_then_min | held_back | 4 | 2 | none | 0.01027 | | | | | 0.37 / 1 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE32 | priority | held_back | 4 | 2 | 0.669 | 0.01047 | 50.5 | 10.0 [0.4, 18.7] | 0.2 | 2/4 | 0.39 / 1 | no | min cost over near-maximisers >= 3 s; best corner >= 3 s; 2 <= sd(U)/s <= 30 |
| RE32 | chebyshev | bump[0, 1, 2] | 4 | 2 | 0.0735 | 0.003001 | 64.6 | 10.0 [0.4, 17.2] | 11.7 | 1/4 | 0.31 / 1 | no | min cost over near-maximisers >= 3 s; 2 <= sd(U)/s <= 30 |
| RE32 | target_then_min | bump[0, 1, 2] | 4 | 2 | none | 0.01027 | | | | | 0.42 / 2 | no | no λ in [0.05, 20] gives the target cost: cost at lambda=0.05 already > 10 s |
| RE32 | priority | bump[0, 1, 2] | 4 | 2 | 0.133 | 0.01047 | 37.5 | 10.0 [0.2, 14.9] | 12.2 | 1/4 | 0.35 / 1 | no | min cost over near-maximisers >= 3 s; 2 <= sd(U)/s <= 30 |
| RE34 | chebyshev | held_back | 5 | 2 | 3.56 | 0.03279 | 11.1 | 10.0 [9.9, 12.0] | 0.0 | 5/5 | 0.18 / 1 | no | best corner >= 3 s |
| RE34 | target_then_min | held_back | 5 | 2 | 2.31 | 0.09662 | 21.5 | 10.0 [9.7, 18.2] | 0.3 | 4/5 | 0.21 / 1 | no | best corner >= 3 s |
| RE34 | priority | held_back | 5 | 2 | 3.04 | 0.09746 | 10.0 | 10.0 [9.2, 15.4] | 0.0 | 5/5 | 0.22 / 1 | no | best corner >= 3 s |
| RE34 | chebyshev | bump[0, 1, 2] | 5 | 2 | 3.28 | 0.03279 | 11.8 | 10.0 [8.6, 10.1] | 10.0 | 2/5 | 0.19 / 1 | yes |  |
| RE34 | target_then_min | bump[0, 1, 2] | 5 | 2 | 0.419 | 0.09662 | 11.3 | 10.0 [7.9, 10.1] | 4.2 | 2/5 | 0.19 / 1 | yes |  |
| RE34 | priority | bump[0, 1, 2] | 5 | 2 | 3.37 | 0.09746 | 12.2 | 10.0 [5.8, 10.9] | 10.8 | 2/5 | 0.19 / 1 | yes |  |
| RE42 | chebyshev | held_back | 6 | 3 | 2.73 | 0.02462 | 6.9 | 10.0 [4.5, 12.2] | 4.6 | 2/6 | 0.47 / 2 | yes |  |
| RE42 | target_then_min | held_back | 6 | 3 | 0.981 | 0.116 | 14.9 | 10.0 [7.9, 11.9] | 8.2 | 4/6 | 0.61 / 2 | yes |  |
| RE42 | priority | held_back | 6 | 3 | 1.82 | 0.1907 | 3.1 | 10.0 [9.3, 10.2] | 3.9 | 4/6 | 0.52 / 3 | yes |  |
| RE42 | chebyshev | bump[0, 1, 2] | 6 | 3 | 1.72 | 0.02462 | 4.7 | 10.0 [1.1, 10.9] | 5.3 | 3/6 | 0.49 / 3 | no | min cost over near-maximisers >= 3 s |
| RE42 | target_then_min | bump[0, 1, 2] | 6 | 3 | 1.3 | 0.116 | 16.9 | 10.0 [7.1, 11.2] | 15.9 | 3/6 | 0.49 / 2 | yes |  |
| RE42 | priority | bump[0, 1, 2] | 6 | 3 | 2.95 | 0.1907 | 4.8 | 10.0 [9.7, 10.1] | 6.4 | 3/6 | 0.48 / 2 | yes |  |

Tasks passing per problem (matched-λ candidates, native d): RE21 1/3, RE31 0/6, RE32 0/6, RE33 3/6, RE34 3/6, RE35 3/6, RE37 3/6, RE41 3/6, RE42 5/6, RE61 3/6
