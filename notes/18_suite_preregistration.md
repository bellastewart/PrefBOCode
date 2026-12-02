# 18 — Suite pre-registration: does the unmeasured part set the number of design comparisons? (2026-11-30)

**Status.** Written before any method was run on any task of this suite. Section A (breadth block) was frozen first so that the nodes could start; sections B–E (sweeps) are appended below as a separate part, each written before its task files were generated. No task may be added to or dropped from a block after methods have run on it. Code: the frozen snapshot `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite/` (code hash `584c521550c7dbea`; nothing in `pmpbo/` was edited; only its `pmpbo/data/` caches were extended by its own functions). New scripts: `suite/` (`screen.py`, `freeze.py`, `make_suite_tasks.py`, `analyze.py`). Method behaviour is unchanged; β = 1 for the three v2 methods (notes/15: the setting most favourable to preference-only BO).

## 0. Hypothesis and predictions

Model: U(x) = g(h(x)) + λ·a(x); h simulated, g hidden trade-off, a unmeasured and visible only through design comparisons.

**Hypothesis (a reading of RE37 results; unproven).** The simulator removes the cost of learning the measured part g∘h; the number of *design* comparisons still needed is set by the unmeasured part a, and no amount of simulation reduces it.

| | prediction | refuted if (stated before running) |
| --- | --- | --- |
| P1 | Wherever ignoring a is costly, ours beats BOPE by about the size of that cost. | See A.5 (T1 and the magnitude criterion). |
| P2 | Ours needs fewer human comparisons than preference-only BO to reach a target regret; the saving grows with the share of difficulty in the measured part (small λ; more outcomes m; more variables driving outcomes) and vanishes as difficulty moves into a (large λ, larger d_a). | Breadth: A.5 (T2). Dose–response: sections B–D. |
| P3 | With enough simulations the exact-h ablation is no better than ours; and where exact h does not beat preference-only BO, nothing simulator-based does. | A.5 (E3, E3b); section D for N_S = 10 d. |
| P4 | Comparisons-to-target of ours grows with d_a at a fixed measured part and is roughly insensitive to the complexity of the measured part at fixed a; preference-only BO is sensitive to both. | Sections C and D; breadth gives a descriptive first look (A.6). |

The theory's lower bound says every learner needs a number of design comparisons governed by the complexity of a. The experiment asks whether practice agrees. A result against the hypothesis is reported as such.

## A. Breadth block (confirmatory; highest priority)

### A.1 Candidates and screening

Candidates: the ten unconstrained RE problems of the recommended list (RE21, RE31, RE32, RE33, RE34, RE35, RE37, RE41, RE42, RE61) × g ∈ {chebyshev, target_then_min, priority} × a ∈ {held-back last objective (only where the problem has ≥ 3 objectives), interior `bump` on design coordinates 0, 1, 2}. `bump` uses d_a = 3 on every problem because 3 is the largest value available on all ten (RE31 and RE61 have d = 3); so every `bump` task has the *same* unmeasured function a_raw of (x₁, x₂, x₃), and the breadth block varies the measured part at a fixed a. With `--a bump` the package still removes the last objective from h (it is then used by nothing), so **m = number of objectives − 1 for both kinds of a**.

**Deferred, not in the breadth block and not to be added to it:** CRE21, CRE22, CRE23, CRE31, CTS1, CTSE1, CTSEI1 and the truss problems (constrained; this experiment ignores constraints, another agent handles them; CTS* additionally need 9 ms per evaluation and finite-difference optimum searches, and CTS1's optimum was flagged unvalidated in notes/13). RE91 (stochastic), RE36 and CRE25 (piecewise constant) are excluded as before.

**λ rule (removes the E5 confound).** For each candidate, λ is the value in [0.05, 20] at which the cost of ignoring a — the regret, under U, of the package's cached maximiser of g∘h (this is `refs.bope_floor` in every log) — equals **10 noise scales**. It is found by bisection (the cost is convex and non-decreasing in λ) and rounded to 3 significant digits; the screening columns are then recomputed with the package's own optimum and reference functions at the rounded λ. A candidate with no such λ fails.

**Set-valued maximiser.** The cost is also computed over the set of near-maximisers of g∘h, {x : g(h(x)) ≥ max − 0.1 s} (Sobol members of the set plus constrained SLSQP searches for the largest and the smallest U on the set from 7 starts), and reported as [min, max]. The set tolerance 0.1 s is a choice: a tenth of a noise scale is far below what the simulated human can tell apart.

**Keep rule (the existing rule of notes/13, applied to the matched λ):** (1) matched cost within 10 s ± 20 % at the rounded λ; (2) **minimum** cost over near-maximisers ≥ 3 s; (3) best-corner regret ≥ 3 s (exhaustive at native d); (4) 2 ≤ sd(U)/s ≤ 30; (5) an independent search does not beat the cached optimum by more than 0.01 s; (6) for m = 1 the three trade-offs are the same function up to an affine map (chebyshev = −1.05(1 − y), the other two = y), so only chebyshev is kept. Noise scale s by the standard rule (target error 0.3).

### A.2 Screening table (56 candidates; `suite/screening/screening_table.{md,csv}`, rows `suite/screening/rows_w*.json`)

Evaluation time is per simulator call on the login node (single design / batch of 4096); all are below 1.5 ms per call, i.e. negligible against model fitting.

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

**Outcome: 24 tasks on 8 problems pass.** RE31 (0/6): even λ = 0.05 costs more than 10 s (its noise scale is tiny against the range of U, like RE32). RE32 (0/6): sd(U)/s of 37–90, a near-maximiser set over which the cost ranges from 0.2 s to 18 s, or no λ. Held-back a fails on every problem except RE42: the optimum is a cube corner (RE37, RE33, RE34, RE41: best corner 0.0–2.5 s), or the held-back objective agrees with g∘h so that ignoring it costs nothing at any λ (RE35, RE61). RE42 `bump` with chebyshev fails on the near-maximiser minimum (1.1 s). Smoke runs (one `ours_v2_beta1` run, budget 6) on the four problems new to the package — RE21, RE35, RE42, RE61 — completed with the frozen code hash and task keys.

### A.3 Frozen task list (`suite/frozen_breadth.json`; `freeze.py` refuses to overwrite it)

| # | problem | g | a | d | m | λ | cost / s [min, max] | best corner / s | sd(U)/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | RE37 | chebyshev | bump[0,1,2] | 4 | 2 | 3.93 | 10.0 [5.4, 15.6] | 20.1 | 21.6 |
| 2 | RE37 | target_then_min | bump[0,1,2] | 4 | 2 | 2.04 | 10.0 [8.4, 11.9] | 16.0 | 20.2 |
| 3 | RE37 | priority | bump[0,1,2] | 4 | 2 | 2.69 | 10.0 [9.2, 10.1] | 10.0 | 16.3 |
| 4 | RE21 | chebyshev | bump[0,1,2] | 4 | 1 | 1.82 | 10.0 [9.2, 10.1] | 5.6 | 6.6 |
| 5 | RE35 | chebyshev | bump[0,1,2] | 7 | 2 | 1.09 | 10.3 [10.2, 10.7] | 3.9 | 7.2 |
| 6 | RE35 | target_then_min | bump[0,1,2] | 7 | 2 | 0.32 | 10.3 [9.8, 10.4] | 4.3 | 16.3 |
| 7 | RE35 | priority | bump[0,1,2] | 7 | 2 | 0.964 | 10.1 [9.9, 10.5] | 3.9 | 8.4 |
| 8 | RE61 | chebyshev | bump[0,1,2] | 3 | 5 | 2.76 | 10.0 [8.0, 12.2] | 17.8 | 12.1 |
| 9 | RE61 | target_then_min | bump[0,1,2] | 3 | 5 | 1.15 | 10.0 [7.4, 12.1] | 22.2 | 13.4 |
| 10 | RE61 | priority | bump[0,1,2] | 3 | 5 | 2.38 | 10.0 [8.5, 10.5] | 7.7 | 6.5 |
| 11 | RE33 | chebyshev | bump[0,1,2] | 4 | 2 | 0.821 | 10.0 [9.4, 10.1] | 10.0 | 3.2 |
| 12 | RE33 | target_then_min | bump[0,1,2] | 4 | 2 | 0.358 | 10.0 [4.0, 10.1] | 9.5 | 7.7 |
| 13 | RE33 | priority | bump[0,1,2] | 4 | 2 | 0.728 | 10.0 [8.6, 10.1] | 8.1 | 3.3 |
| 14 | RE41 | chebyshev | bump[0,1,2] | 7 | 3 | 5.2 | 10.0 [7.8, 13.5] | 15.3 | 15.6 |
| 15 | RE41 | target_then_min | bump[0,1,2] | 7 | 3 | 0.956 | 10.0 [7.2, 13.8] | 10.2 | 14.3 |
| 16 | RE41 | priority | bump[0,1,2] | 7 | 3 | 1.5 | 10.0 [9.2, 10.1] | 5.1 | 7.0 |
| 17 | RE34 | chebyshev | bump[0,1,2] | 5 | 2 | 3.28 | 10.0 [8.6, 10.1] | 10.0 | 11.8 |
| 18 | RE34 | target_then_min | bump[0,1,2] | 5 | 2 | 0.419 | 10.0 [7.9, 10.1] | 4.2 | 11.3 |
| 19 | RE34 | priority | bump[0,1,2] | 5 | 2 | 3.37 | 10.0 [5.8, 10.9] | 10.8 | 12.2 |
| 20 | RE42 | chebyshev | held-back | 6 | 3 | 2.73 | 10.0 [4.5, 12.2] | 4.6 | 6.9 |
| 21 | RE42 | target_then_min | held-back | 6 | 3 | 0.981 | 10.0 [7.9, 11.9] | 8.2 | 14.9 |
| 22 | RE42 | priority | held-back | 6 | 3 | 1.82 | 10.0 [9.3, 10.2] | 3.9 | 3.1 |
| 23 | RE42 | target_then_min | bump[0,1,2] | 6 | 3 | 1.3 | 10.0 [7.1, 11.2] | 15.9 | 16.9 |
| 24 | RE42 | priority | bump[0,1,2] | 6 | 3 | 2.95 | 10.0 [9.7, 10.1] | 6.4 | 4.8 |

Strata: m = 1 (RE21, 1 task), m = 2 (RE33, RE34, RE35, RE37; 12 tasks), m = 3 (RE41, RE42; 8 tasks), m = 5 (RE61; 3 tasks). d = 3 (RE61), 4 (RE21, RE33, RE37), 5 (RE34), 6 (RE42), 7 (RE35, RE41). Held-back a: 3 tasks (RE42 only); `bump`: 21 tasks. RE37 was the development problem (β and the action rule were chosen on it) and RE33 was seen in E1; **RE21, RE34, RE35, RE41, RE42, RE61 are untouched by any earlier method run.**

### A.4 Design

Native d, matched λ, 8 methods: `ours_v2_beta1`, `sim_design_composite_v2_beta1`, `pbo_v2_beta1`, `pbo_eubo`, `bope`, `oracle`, `ours_v2_beta1_exacth`, `sim_design_composite_v2_beta1_exacth`. Budget 100 human comparisons, recommendation scored every 10 (`--checkpoint-every 10`), seeds 0–19, one thread, default simulation schedule for every method (cap 2(d + 1) + 50; BOPE stays at the default schedule). 24 × 8 × 20 = **3,840 runs**, output `/pscratch/sd/i/istewart/prefbo_runs/suite_breadth/`.

### A.5 Metrics and statistics (fixed here)

All regrets are divided by the task's noise scale s. For a run with checkpoints n = 10, 20, …, 100 and regret r_n:
- **R20, R40, R60, R100**: r_n at those checkpoints.
- **N₁, N₃ (comparisons to target)**: the first checkpoint with r_n ≤ 1 (resp. 3); **censored** (written ">100") if no checkpoint qualifies. Per cell: median over seeds (">100" when at least half the seeds are censored) and the number censored. Resolution is 10 comparisons. Secondary, labelled: the *sustained* version (first checkpoint from which r stays below the target to the end).
- **AUC**: mean over the ten checkpoints of min(r_n, 10). The cap is the matched cost, so one runaway seed cannot dominate; AUC is the pre-stated whole-curve metric because notes/15 showed that final regret is read where little difference can remain.
- **Paired differences** (A − B) on equal seeds, **per task, never pooled over tasks**: mean ± SE, number of seeds in which A is better. A cell with unequal seed sets is flagged and paired on the intersection. For N_τ: per seed the sign of the difference with a censored value counted as larger than any uncensored one (both censored = tie), and the difference of medians.
- **Cross-task summary.** Tasks of one problem share h and are not independent, so the unit is the **problem**: D_p = mean over the problem's tasks of the per-task mean paired difference. Test: exact two-sided Wilcoxon signed-rank over the 8 problems (smallest attainable p = 0.0078), with the sign count reported next to it. The same over the 24 tasks and over the 6 untouched problems is reported as sensitivity analysis, not as a test.
- **Confirmatory family of the breadth block (Holm, α = 0.05, two tests):**
  - **T1 (P1):** `ours_v2_beta1` − `bope` on R100.
  - **T2 (P2):** `ours_v2_beta1` − `pbo_v2_beta1` on AUC.
- **Pre-stated estimates with a margin (no p-value):**
  - **E3 (P3):** `ours_v2_beta1_exacth` − `ours_v2_beta1` on R100 and on AUC: mean of D_p with a 95 % t-interval over the 8 problems, against a margin of 1 s.
  - **E3b (P3, second half):** per task, whether `ours_v2_beta1_exacth` − `pbo_v2_beta1` and `ours_v2_beta1` − `pbo_v2_beta1` (AUC) are below zero by 2 SE.
- **Secondary (reported, uncorrected, labelled):** ours − `pbo_eubo` (AUC, R100); ours − `pbo_v2_beta1` on R20/R40/R60/R100, N₁, N₃; ours − `sim_design_composite_v2_beta1` (what outcome comparisons add); `oracle` as the reference curve; every method's N₁/N₃ medians with censoring; the same tables stratified by m ∈ {1, 2, 3, 5}.
- **Health columns per cell:** seeds present / missing / `.failed`; optimiser starts that stopped at the 60-iteration limit (`fit_status`, notes/15 issue 5); self-duels; negative regrets (must be 0); code hash (must be one value); N_S, N_O, N_D means.

**What refutes each prediction in this block.**
- **P1 is refuted** if T1 is not significant after Holm, *or* if `bope` − ours on R100 is below 3 s (the screening threshold) on more than 20 % of tasks (more than 4 of 24), *or* if on more than 4 tasks ours does not beat BOPE by 2 SE. "About the size of the cost" is read as: BOPE's mean R100 lies within the task's [min, max] cost range widened by 2 s, and ours' R100 is below 3 s; the number of tasks where this holds is reported, and P1's magnitude part fails if it holds on fewer than half.
- **P2 (existence of a saving) is refuted in the breadth block** if T2 is not significant after Holm or has the wrong sign. If T2 holds but ours' median N₃ is not smaller than PBO's on at least 5 of 8 problems (problem medians of per-task median differences), the saving is reported as "lower regret along the way, not fewer comparisons to target".
- **P3 is refuted** if the 95 % interval of E3 on R100 lies entirely below −1 s (exact h better than ours by more than one noise scale), supported if it lies entirely above −1 s. E3b refutes the second half if, on two or more tasks where exact h does *not* beat `pbo_v2_beta1` by 2 SE, ours does (one such task in 24 is allowed as chance).
- **P4** is not tested here (A.6).

### A.6 Exploratory in this block (labelled as such wherever reported)

- Across the 24 tasks, Spearman correlation of the saving S = AUC(`pbo_v2_beta1`) − AUC(ours) with the share of a in the utility, λ²/(1 + λ²) (P2 predicts negative), with m and with d (P2 predicts positive). The tasks differ in many things at once and m is confounded with the problem (m = 5 is RE61 with d = 3 only; m = 1 is RE21 only), so this cannot confirm or refute; sections B and D vary one factor at a time.
- Across the 21 `bump` tasks (same a, same cost): median N₃ of ours and of `pbo_v2_beta1` against d and m. P4 predicts a flatter relation for ours.

### A.7 Task files, run counts, estimates

`node_run.sh /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite suite_A1 <file>`; the ground-truth caches for all 24 tasks are already in the snapshot's `pmpbo/data/`.

| file | content | runs | core-hours | one node (126 parallel) |
| --- | --- | --- | --- | --- |
| `suite/tasks/A1_breadth_core.tasks` | 7 methods (all but BOPE) × 24 tasks × 20 seeds | 3,360 | 37 | about 30 min; allow 1 h |
| `suite/tasks/A2_breadth_bope.tasks` | `bope` × 24 tasks × 20 seeds | 480 | 67 | about 45 min; allow 1 h 30 |

Per-run times behind this (one thread, 126 in parallel on a node, d = 4): measured medians at budget 60 / 120 / 150 are 18 / 52 / 81–97 s (ours and sim+design), 5 / 18 / 27–35 s (`pbo_v2_beta1`), 24 / 80 / 99–164 s (`pbo_eubo`), 119 / 695 / 1,474–1,603 s (BOPE), 21 s at 60 (oracle), exact-h 50–63 s at 150. **Budget 100 is interpolated** (ours 38 s, PBO v2 13 s, PBO-EUBO 58 s, BOPE 450 s, exact-h 25 s, oracle 50 s — the oracle value is extrapolated from one budget), the factor for d = 5–7 is interpolated between the node medians at d = 4 and d = 10 (×1.5 for BOPE), and **the dependence on m is not measured** (all node runs so far have m = 2; BOPE fits one outcome GP per outcome, so the RE61 tasks with m = 5 may take longer than estimated). The two files are independent; A1 alone gives every comparison except those with BOPE.

### A.8 Limitations visible before running

1. **The unmeasured part is synthetic on 21 of 24 tasks** (a quadratic bump on three coordinates with a fixed centre), and identical across problems. Held-back objectives survive screening on one problem only (RE42); elsewhere they put the optimum on a cube corner or cost nothing to ignore. Conclusions about "a" are conclusions about a smooth, concave, 3-variable a.
2. **Matching the cost at 10 s fixes one notion of "how much a matters"** (the regret of one maximiser of g∘h). The range over near-maximisers is 4–17 s on some tasks; λ then varies from 0.32 to 5.2 across tasks, so the share of U's variance in a differs between tasks (it is recorded and used as a covariate, A.6).
3. **Few independent units.** 8 problems; the exact Wilcoxon test over 8 units needs 7–8 problems to agree. m ≥ 3 rests on three problems, m = 5 on one (RE61, d = 3).
4. **Low d.** Native d is 3–7. High d enters only through lifting (section D), which is an artificial construction.
5. **Constraints are ignored**; no constrained problem is in this block.
6. **RE37 and RE33 are not held out** (development and E1). The 6-problem sensitivity analysis addresses this.
7. **Resolution of comparisons-to-target is 10 comparisons**, and a recommendation can meet the target by luck at one checkpoint (hence the sustained variant). On E1, at budget 60, both ours and PBO v2 ended at 0.2–0.4 s on RE37: the 1 s target may be reached early by both, and the 3 s target earlier still; if most cells have N₃ ≤ 20 for both methods the metric cannot separate them, and AUC carries the comparison.
8. **`ours_v2_beta1` asks few outcome comparisons** (1–16 of 60 so far), so it is close to `sim_design_composite_v2_beta1`; the block tests "simulator + design comparisons in a joint model", not the value of outcome comparisons.
9. **The hyperparameter optimiser's 60-iteration limit** was hit in 1–6 % of starts at budget 150 and d ≥ 10 (notes/15), more for the joint-model methods; at budget 100 and d ≤ 7 it should be rare, and it is counted per cell.
10. **Exact h is not ours-plus-information in every respect** (it also drops the simulation action and the simulation-variance term), so E3 compares two slightly different procedures.
11. The noise rule sets s from g∘h alone; at large λ the utility's range in units of s grows (sd(U)/s up to 22 here).
12. Checkpoints feed back into the v2 methods (the recommendation becomes a candidate), so budget-100 runs with checkpoints every 10 are not the E1 trajectories continued.

---

# Part 2 — sweeps (sections B–E). Written after the breadth block was frozen and handed over, before any sweep task file was generated and before any result of any block was seen

Common to B–D: budget 100, checkpoints every 10, **seeds 0–9**, one thread, same code snapshot, metrics of A.5. The candidates of each block were walked in a fixed order written into `suite/screen_sweeps.py` before it was run; arms are frozen in `suite/frozen_sweeps.json` (`freeze_sweeps.py` refuses to overwrite it). Screening rows: `suite/screening/rows_sweep{B,C,D}.json`.

**Statistics for the sweeps.** With 2–3 problems per block the problem cannot be the unit. Per chain (one problem, one g) and per seed, the ordinary-least-squares slope of the metric on the swept variable x is computed across the arms (seeds present in every arm); the test is the exact two-sided Wilcoxon signed-rank test of the 10 per-seed slopes against zero. **Holm over all sweep tests together: 3 × B1, 3 × B2, 3 × C1, 3 × C3, 2 × D1 = 14 tests, α = 0.05** (D2 is computed by the same code and printed, but it is an estimate against a margin; if `analyze.py` includes it in the Holm list the correction is only more conservative). A prediction of a block counts as **supported** if every chain has the predicted sign and at least half of the chains are significant after Holm; as **refuted** if at least half of the chains have the opposite sign, or if no chain is significant *and* the pooled picture (mean slope over chains) is within one SE of zero or of the opposite sign; otherwise **undecided**. Inference is about these chains only.

## B. λ sweep: share of the difficulty that sits in a (P2 dose–response, P1 dose–response)

- **Arms:** λ = {¼, ½, 1, 2} × the matched λ of the breadth task (3 significant digits); x = log₂(λ/λ_matched). The cost of ignoring a is the swept quantity (about 1, 4, 10, 23 s), so the cost rule is waived inside this block; every arm must have best corner ≥ 3 s, 2 ≤ sd(U)/s ≤ 30 and an unbeaten cached optimum.
- **Deviation, made after seeing screening numbers and before any method was run:** the sweep was first specified as {¼, ½, 1, 2, 4}. No candidate passes with the ×4 arm (sd(U)/s = 38–59 there). The ×4 arm was dropped for all chains. Seven of the eight problems were walked; most fail at ×¼ because with a small a the optimum returns to a cube corner (best corner 0.3–1.6 s on RE33, RE34, RE35, RE21) — the same reason every λ = 0 arm fails screening. So **the low-λ end of P2, where the simulator should help most, can be tested only where the measured part alone has an interior optimum.**
- **Chains (first three candidates in the order RE61, RE41, RE35, RE34, RE37, RE33, RE42, RE21 × chebyshev, target_then_min, priority whose four arms pass):** RE61 chebyshev (m = 5, d = 3), RE41 chebyshev (m = 3, d = 7), RE42 target_then_min (m = 3, d = 6), all with `bump[0,1,2]`. RE37 chebyshev passes ×¼ and ×½ but fails ×2 (sd(U)/s = 39.8). None of the three chains has m = 2 and none is a development problem.
- **Methods:** ours, sim+design, PBO v2, exact-h ours, BOPE. 3 × 4 × 5 × 10 = 600 runs (`suite_lam/`). The ×1 arm repeats the breadth task with seeds 0–9 (bit-identical runs; rerun so that the block is self-contained).
- **Tests.** B1 (P2): slope of [AUC(ours) − AUC(PBO v2)] on x is **positive** (the saving is largest at small λ and shrinks as a takes over). B2 (P1): slope of [R100(ours) − R100(BOPE)] on x is **negative** (the gain over BOPE grows with the cost of ignoring a).
- **Also reported:** the paired saving at each arm with its SE; N₁ and N₃ medians with censoring per arm; relative saving AUC(PBO)−AUC(ours) over AUC(PBO); whether at ×2 the saving is within 2 SE of zero ("vanishes"); exact-h − ours per arm (P3).
- **P2 is refuted in this block** by the rule above applied to B1 — in particular if the saving at ×¼ is not larger than at ×2 in at least two of three chains. **P1 is refuted** if B2 fails by the same rule, or if at ×2 ours is not better than BOPE by 2 SE in any chain.
- **Caveat.** Regret is measured in units of s, and the range of U in those units grows with λ (sd(U)/s from about 5 to 22–30 across the arms), so all regrets tend to grow with λ; a saving in absolute s units can shrink or grow for that reason alone. The relative saving and N₃ are reported next to it; if the absolute and relative readings disagree in sign the block is reported as undecided.

## C. d_a ∈ {1, 2, 3, 4} at matched cost (P4, first half; removes the E5 confound)

- **Arms:** `bump` on the first k coordinates of a chain, k = 1..4 (nested sets), **each matched to a cost of 10 s by its own λ** and passing the full breadth rule. Chains tried in the order of the four rotations of (0, 1, 2, 3); problems in the order RE37, RE41, RE34, RE35, RE42; g in the usual order; first chain with four passing arms.
- **Chains:** RE37 chebyshev, coordinates (1, 2, 3, 0) — the chain starting at coordinate 0 fails, as in E5 (a `bump` on x₁ alone cannot cost 10 s at any λ ≤ 20); RE41 chebyshev (0, 1, 2, 3); RE34 chebyshev (0, 1, 2, 3). Costs 10.0 s in all 12 arms (near-maximiser ranges within 4.9–15.4 s); λ between 0.75 and 6.6.
- **Methods:** ours, sim+design, PBO v2, exact-h ours. BOPE is left out (it never sees a; its regret is the matched cost by construction and is measured in blocks A and B). 3 × 4 × 4 × 10 = 480 runs (`suite_da/`).
- **Tests.** C1 (P4): slope of AUC(ours) on d_a is **positive**. C3 (P2): slope of [AUC(ours) − AUC(PBO v2)] on d_a is **positive** (the saving shrinks as a depends on more variables).
- **Also reported:** N₁/N₃ medians per arm for every method; the slope for exact-h ours (the hypothesis says a is the bottleneck even with a perfect simulator, so it should rise like ours) and for PBO v2.
- **P4 (first half) is refuted** by the rule applied to C1 — the number of comparisons ours needs does not grow with d_a at a fixed measured part and a fixed cost. If C1 holds for ours but exact-h ours is flat, the growth is attributed to the outcome model, not to a, and the hypothesis fails in its stated form.
- **Caveats.** (i) `bump` is an average of per-coordinate quadratics, so d_a changes the function's shape as well as its number of variables, and matching the cost changes λ (so the share of a in the variance differs between arms: recorded). (ii) d_a ≤ 4 and d ≤ 7: the range of "complexity of a" is small, and a smooth concave quadratic in 4 variables may simply be easy at 100 comparisons; if ours' N₃ is ≤ 20 in every arm the block cannot show a trend (floor), and that is what will be reported.

## D. Complexity of the measured part at a fixed a (P4, second half; P3 with enough simulations)

- **D-i (no new runs):** the 21 `bump[0,1,2]` breadth tasks ordered by d and m (A.6). Descriptive.
- **D-ii: lifted versions** (h(x) = h₀(Ax), every variable moves the outcomes; a stays the same `bump` on x₁..x₃) at d ∈ {native, 10, 20}, **λ re-matched to a cost of 10 s at each d**, full rule at each d (best corner ≥ 3 s when exhaustive, ≥ 4 s when it is a search bound at d = 20). Problems in the order RE37, RE41, RE61, RE34, RE35; first two whose d = 10 and d = 20 arms pass: **RE37 chebyshev** (λ = 3.93, 3.45, 3.14; best corner 20.1, 16.9, 16.1 s) and **RE41 chebyshev** (λ = 5.2, 4.31, 4.24; best corner 15.3, 13.1, 13.1 s). x = log₂ d.
- **Methods, default simulation schedule (`suite_lift/`):** ours, sim+design, PBO v2, exact-h ours, exact-h sim+design, BOPE. **N_S = 10 d initial simulations (`suite_lift_NS10d/`, logged as "+NS"):** ours and sim+design at every d (40/70, 100, 200 simulations). BOPE stays at the default schedule (large-N_S BOPE runs were killed for memory). 2 × 3 × 6 × 10 + 2 × 3 × 2 × 10 = 480 runs.
- **Tests / estimates.** D1 (P4): slope of [AUC(PBO v2) − AUC(ours+NS)] on log₂ d is **positive** (preference-only BO degrades with the complexity of the measured part, ours does not). D2 (estimate, not in the Holm family): AUC(ours+NS) at d = 20 minus at native d, per-seed paired, against a margin of 1 s ("roughly insensitive") — and the same for N₃ medians against a margin of 10 comparisons. D3 (P3): exact-h ours − ours+NS at d = 10 and 20, R100 and AUC, mean ± SE over 10 seeds against a margin of −1 s; and exact-h ours − PBO v2.
- **P4 (second half) is refuted** if D1 fails by the rule, or if ours+NS degrades from native d to d = 20 by more than 1 s in AUC in both chains. **P3 is refuted** if exact-h ours beats ours+NS by more than 1 s (2 SE clear of −1 s) in both chains at d = 20. **The second half of P3 is the control for D1:** if exact-h ours is *not* better than PBO v2 at d = 20, no simulation budget can produce the separation D1 asks for, and D1's failure is then a failure of P4, not of the simulation budget.
- **Expectation, stated honestly:** notes/13 found that on lifted RE37 every method, exact h included, degraded with d together (3 seeds, cost not matched, budget 60). I expect D1 and D2 to fail. If they do, the reading consistent with the hypothesis is that the learner's problem for a is d-dimensional even though a depends on 3 coordinates, because the method does not know which — i.e. "the complexity of a" as the learner meets it grows with d. That reading is post hoc for this experiment and would need its own test (a prior that knows a's coordinates); it will be labelled as such.
- **Caveats.** Lifting is the only source of d > 7 and is artificial (h has intrinsic dimension d₀; an ARD kernel cannot represent that). On lifted tasks the maximiser of g∘h is a set and the cost of ignoring a ranges from 3.3 s to 44 s over it (matched value 10 s at the cached member): BOPE's regret there is not a floor and P1's magnitude is not assessed on lifted tasks. Each lift is a different task (the optimum changes with d). The 60-iteration limit of the hyperparameter fit is hit at d ≥ 10 (notes/15), more often for joint-model methods: counted per cell; a result within 2 SE of a decision line at d = 20 is flagged.

## E. Exploratory replication arm: does a restricted, sampling-based PBO plateau the way the BOPE paper reports? (not confirmatory; requested by the manager)

- **Question.** BOPE (Lin et al., AISTATS 2022, §5.2) reports PBO baselines far behind. Their PBO compares only designs that were already evaluated, chosen by Thompson sampling (or EUBO over that finite set), with new experiments from qNEI; our `pbo_v2_beta1` compares arbitrary designs adaptively with the plausible-set rule and the same priors as ours. Does the restricted PBO plateau on our tasks while the matched PBO does not? Either answer is reported.
- **Method `pbo_restricted_ts`:** new file `pmpbo/methods/pbo_restricted.py` in a separate copy of the snapshot, `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_bopepbo/` (one registry line added to `methods/__init__.py`; nothing else changed; 5 new tests in `pmpbo/tests/test_pbo_restricted.py`, all passing). Because the package hash covers every source file, **runs from the copy carry a different code hash; only `pbo_restricted_ts` is run from the copy**, every other method from the unchanged suite snapshot. Guesses forced by the paper's text, all fixed before any run and listed in the file's docstring: (1) this package's logit PairwiseGP and priors (as `pbo_eubo`; BOPE used BoTorch's default probit model); (2) the evaluated set starts with the same 2(d + 1) Sobol designs BOPE simulates first and grows by one design per two comparisons (this package's BOPE schedule; the paper uses batches); (3) new designs by qLogNEI (q = 1) under the pairwise GP; (4) pair = the arg-maxima of two independent joint posterior samples over the evaluated set, runner-up of the second sample if they coincide; first 3 comparisons random; (5) recommendation = the evaluated design with the largest posterior mean (`regret`), with the unrestricted posterior-mean maximiser logged as `regret_free`; no tuning. PBO-EUBO over the finite set was not implemented.
- **Tasks:** the four breadth tasks closest to BOPE's own range of 3–9 outcomes and 5–8 design variables, fixed here: RE41 chebyshev (m = 3, d = 7), RE42 target_then_min (m = 3, d = 6), RE61 chebyshev (m = 5, d = 3), RE35 chebyshev (m = 2, d = 7), each with `bump[0,1,2]`, at **λ = 0** (BOPE's own setting: nothing unmeasured) and at the matched λ. **The λ = 0 tasks fail the screening rule by construction** (no cost of ignoring a; best corner printed by `freeze_sweeps.py`) and are used only here.
- **Runs:** `pbo_restricted_ts` at both λ (80 runs, from the copy); ours, PBO v2, PBO-EUBO, BOPE at λ = 0 (160 runs, suite snapshot); at the matched λ those four methods are the breadth runs, seeds 0–9 (same code, same arguments). 10 seeds. Output `suite_repl/`.
- **Reading, fixed here:** "plateau" = `pbo_restricted_ts` has R100 above 3 s on a task while `pbo_v2_beta1` has R100 below 1 s, or its mean regret falls by less than 20 % between 40 and 100 comparisons while still above 3 s. Reported per task with paired differences to `pbo_v2_beta1`, `pbo_eubo`, BOPE and ours, for both recommendation rules. No correction, no claim beyond these four tasks; the arm is a replication of one sentence of a paper's description, not of its code or its test problems.

## F. Task files of part 2, run counts, estimates, order

Generated after sections B–E were written (`suite/make_suite_tasks.py sweeps`; arms in `suite/frozen_sweeps.json`). All ground-truth caches for the 33 sweep task keys are in both snapshots' `pmpbo/data/`. Estimates use the time model of A.7 (budget 100 interpolated; d = 10, 20 factors from node medians; N_S = 10 d factor ×1.6 from two measured points; **`pbo_restricted_ts` is not measured at budget 100** — one budget-30 smoke run took 13 s — and is entered as 120 s).

| order | file (`suite/tasks/`) | code dir | runs | core-h | one node alone |
| --- | --- | --- | --- | --- | --- |
| 1 | `A1_breadth_core.tasks` | `v2_584c521_suite` | 3,360 | 37 | ~30 min |
| 2 | `A2_breadth_bope.tasks` | `v2_584c521_suite` | 480 | 67 | ~45 min |
| 3 | `B_lambda_core.tasks` + `C_da_core.tasks` + `D_lift_core.tasks` + `E_repl_core.tasks` (one node, one call) | `v2_584c521_suite` | 480 + 480 + 420 + 120 = 1,500 | 17 | ~15 min |
| 4 | `B_lambda_bope.tasks` + `D_lift_bope.tasks` + `E_repl_bope.tasks` (one node, one call) | `v2_584c521_suite` | 120 + 60 + 40 = 220 | 35 | ~30 min (longest run ~17 min: BOPE at d = 20) |
| 5 | `E_repl_restricted_CODE_bopepbo.tasks` | **`v2_584c521_bopepbo`** | 80 | 3 | ~10 min |

Total **5,640 runs, about 160 core-hours ≈ 1.3 node-hours of work; with start-up, cache warm-up and packing about 2.5 node-hours of wall on four nodes, no node above 1 h by the estimate** (request 1 h 30 for the two BOPE nodes: m > 2 is unmeasured). This is well under the 12,000-run / 12 node-hour limit.

**What was cut, and why.** (1) Constrained problems, CTS* and trusses: not screened (constraints are another agent's work; deferred). (2) The ×4 λ arm (fails the sd(U)/s rule everywhere). (3) Lifted d = 50 and N_S = 30 d: notes/13 and E2/E5 already cover d = 50 at unmatched cost; BOPE at d = 50 and budget 100 would take about 30 min per run. (4) `pbo_eubo` and `oracle` in the sweeps, and BOPE in block C: they do not bear on the sweep predictions. (5) Seeds stay at 10 for sweeps and 20 for breadth as specified; the unused budget was not spent on more seeds because the plan was fixed before knowing the run counts — if the manager wants to use it, the pre-stated extension is **seeds 10–19 for blocks B, C and D** (same files with the seed range changed; analysis unchanged), to be decided before any sweep result is looked at.

## G. Analysis script and its test on existing logs

`suite/analyze.py DIR... --out OUT [--sweeps suite/frozen_sweeps.json] [--expect-seeds N]` reads the logs directly, keys every table on the full task key + budget (+ non-default costs), labels `--n-init-sim` arms as "+NS", pairs on equal seeds, flags unequal or short seed sets, duplicates, `.failed` records, mixed code hashes, negative regrets, incomplete checkpoint grids, censored medians, iteration-limit stops and self-duels, and writes `report.md`, `cells.csv`, `paired.csv`, `cross_task.csv`, `sweeps.csv`, `flags.txt`. It does not use `summarize_v2.py`, `compact_tables.py` or `cost_table.py`. Checks: on `v2_E1_confirm` (480 logs) it finds 4 tasks × 6 methods × 20 seeds with no flag, keeps RE37 and RE33 apart, and reproduces the paired differences of notes/15 (ours − PBO v2 at 60 comparisons: −0.10 ± 0.09 s = −0.0016 ± 0.0015 on RE37 λ = 1; −0.21 ± 0.21 s = −0.0056 ± 0.0058 on RE33 λ = 1; −0.24 ± 0.11 s and +0.06 ± 0.04 s at λ = 0). The sweep code was exercised on synthetic logs with a planted slope and a deleted seed (slope sign and the missing seed were both reported). Output: `suite/analysis_E1/`.

What it gives on E1 (budget 60, grid of 10, units of s; the E1 tasks are `bump[0,1,2,3]` at λ = 1, cost not matched; the λ = 0 tasks fail screening):

| task | method | R20 | R40 | R60 | AUC | N₁ median (censored of 20) | N₃ median (censored) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37, λ = 1 (cost 9.0 s) | ours | 1.97 ± 0.24 | 0.50 ± 0.14 | 0.20 ± 0.04 | 1.13 ± 0.11 | 30 (0) | 10 (0) |
| | PBO v2 | 3.38 ± 0.42 | 0.85 ± 0.18 | 0.30 ± 0.09 | 1.73 ± 0.14 | 40 (1) | 20 (0) |
| | PBO-EUBO | 2.20 ± 0.31 | 1.18 ± 0.28 | 0.93 ± 0.27 | 1.75 ± 0.24 | 35 (5) | 20 (2) |
| | BOPE | 8.76 ± 0.37 | 9.07 ± 0.09 | 9.03 ± 0.09 | 8.41 ± 0.17 | >60 (19) | >60 (13) |
| RE33, λ = 1 (cost 11.9 s) | ours | 3.11 ± 0.32 | 1.11 ± 0.23 | 0.49 ± 0.13 | 2.06 ± 0.12 | 40 (3) | 20 (0) |
| | PBO v2 | 4.33 ± 0.73 | 1.77 ± 0.50 | 0.70 ± 0.22 | 2.50 ± 0.27 | 40 (2) | 20 (1) |
| | PBO-EUBO | 1.89 ± 0.26 | 1.26 ± 0.23 | 1.18 ± 0.21 | 1.70 ± 0.22 | 30 (5) | 10 (0) |
| | BOPE | 11.61 ± 0.15 | 11.71 ± 0.16 | 11.71 ± 0.16 | 9.85 ± 0.07 | >60 (20) | >60 (20) |

Paired, ours − PBO v2: RE37 AUC −0.60 ± 0.16 (16/20 seeds), R60 −0.10 ± 0.09, N₃ earlier/tie/later 11/8/1; RE33 AUC −0.44 ± 0.31 (11/20), R60 −0.21 ± 0.21, N₃ 6/6/8. Ours − BOPE at 60: −8.82 ± 0.09 (RE37), −11.22 ± 0.18 (RE33), 20/20 seeds each, i.e. the cost of ignoring a to within 0.7 s. Ours − PBO-EUBO: RE37 AUC −0.62 ± 0.28, R60 −0.73 ± 0.26; **RE33 AUC +0.36 ± 0.29 and N₃ earlier/tie/later 4/5/11 — PBO-EUBO reaches 3 s sooner than ours on RE33**, and ours is ahead only at 60 comparisons (−0.69 ± 0.26). At λ = 0 (fails screening): ours − PBO v2 AUC −0.55 ± 0.10 on RE37 and +0.12 ± 0.10 on RE33 (optimum on a corner).

**What this says about the suite's power, noted before running it.** (i) On both E1 problems the 3 s target is reached at 10–20 comparisons by ours and by both PBOs, i.e. at the first or second checkpoint: N₃ has two usable values and will separate methods only on harder tasks (larger d, m); N₁ (30–40) has more room; AUC carries most of the information. (ii) The like-for-like saving over PBO v2 is about 0.5 s of AUC with a per-task SE of 0.15–0.3 at 20 seeds: detectable per task only on some tasks, hence the cross-problem test. (iii) With 10 seeds the sweeps can detect slopes of the order of 0.3–0.5 s per arm step, not less.
