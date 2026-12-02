# 17 — Does learning the trade-off g pay off over a sequence of problems? (2026-11-30)

**Status of the evidence.** Pilot only: three sequences of three problems (design envelopes of RE33 and RE37), 40 comparisons per problem, 5 seeds on the development sequence and 3 on the two evaluation sequences, login-node compute. Regret is in noise scales s. Differences below 2 SE (paired) are called "not distinguishable". Logs `results_v4/pilot/`, tables `results_v4/summary_transfer.md`, `diag_transfer.md`, `task_table.md`, figure `figures/v4_transfer.png`, code `code_v4/`.

**Result: the hypothesis is not supported, and the null is broader than the one the hypothesis allowed for.**
- By the decision rule fixed in section 0, no transfer version of our method beats both from-scratch PBO and "simulator + design duels with transfer" on any of the three sequences (9 of 9 version × sequence verdicts: "refuted for outcome comparisons").
- Carrying g over does not help at all in this pilot, with or without outcome duels: transfer minus the same method from scratch, on the area under the regret curve of problems 2–3, is positive (worse) in 8 of 9 method × sequence cells and never better by 2 SE (ours: +3.0 ± 2.3, +1.4 ± 0.6, +0.3 ± 0.5).
- On the one problem built to favour outcome duels (`RE33_far`, problem 3: none of its best-5 % outcomes lie near what problems 1–2 produced), the default transfer methods are the worst of all (2 of 5 and 1 of 5 runs never leave the starting recommendation), and the versions that invest in outcome duels only return to the from-scratch level.
- Investing in outcome duels on problem 1 costs 2–7 noise scales of area there (resolved, every seed) and buys nothing resolvable later.
- One post-hoc variant (carry only the outcome duels) has the lowest later-problem regret on the development sequence (−0.41 ± 0.28 against ours from scratch, 1.5 SE) and still loses over the three problems (+4.5 ± 1.0).
- BOPE with transfer was not completed (section 0.1); the node job in section 5 contains it.


## 0. Protocol (written at 13:10, after task screening and budget-10 smoke runs, before any evaluation run)

What had been run when this section was written: the screening and overlap numbers of section 1 (no method involved), one budget-12 regression run (code_v4 reproduces the frozen v2 snapshot query for query), and one budget-10 smoke run per sequence method on `RE33_far`, seed 0 (crash check only; regrets not used for any choice).

**Hypothesis.** In U_k(x) = g(h_k(x)) + λ a_k(x), g belongs to the person and is defined on the outcome space, so what is learned about g on problem k can be reused on problem k + 1; preference-only BO has nothing to reuse. Outcome ("trade-off") comparisons would then earn their place because they can be asked about outcome profiles the earlier problems' designs never produced. It is a hypothesis. A null result is reported as a null result.

### (a) What a sequence is

Option 1 of the brief: a **product family from one simulator**. Problem k is the same BOCoDe problem restricted to a design envelope B_k (a sub-box of the native unit cube; the problem's own unit cube is mapped affinely onto B_k, `TaskConfig.box_lo/box_hi`). Consequences:
- outcome meaning and normalisation are those of the simulator (0.5th/99.5th percentiles over the whole native cube, as before) and identical for every k, so g(y) means the same thing on every problem;
- the achievable outcome sets h_k(X_k) differ, and how much they overlap is set by where the envelopes lie;
- the person is the same: g = Chebyshev (unchanged defaults) and the noise scale s of the **parent task** (standard rule, 30 % error among the top-10 % designs of the whole native cube) on every problem;
- all outcomes of the simulator are measured (m = 3 for RE33 and RE37; no held-back objective), the unmeasured part is the interior `bump` on coordinates 0–3 of the problem's own unit cube with a problem-specific centre, rescaled per problem so that λ = 1 means sd(a_k) = sd(g∘h_k) over that problem's design space. λ = 1.

Not used: option 2 (RE41 / CRE31: CRE31 carries constraints, which another agent is working on, and a common normalisation would have to be invented); option 3 (same problem, new a_k only) is the limiting case of full overlap and is covered in spirit by the `shift` sequences.

K = 3 problems, **40 human comparisons per problem**, recommendation every 5.

Sequences (all defined in `code_v4/pmpbo/sequence.py`; task table in section 1):
- `RE33_far` — half-width envelopes in different corners, low overlap. **Development sequence.**
- `RE33_shift` — envelopes of width 0.6 shifted by 0.2, high overlap. Evaluation.
- `RE37_far` — second simulator, same construction as `RE33_far`. Evaluation.
- `RE37_shift` — defined and screened; run only if compute is left (node job otherwise).

Centre rule (fixed before screening results were used for anything else): for problem k the first centre of the list (0.3,0.7,0.3,0.7), (0.7,0.3,0.7,0.3), (0.3,0.3,0.7,0.7), (0.7,0.7,0.3,0.3), (0.5,0.5,0.5,0.5), starting at position k, for which the task passes the screening rule of notes/13 §7 (BOPE floor ≥ 3 s, best-corner regret ≥ 3 s, 2 ≤ sd(U)/s ≤ 30). `scripts/transfer_tasks.py` re-derives this.

Overlap measure (the experimental knob): 4096 Sobol designs per problem; share of problem k's outcome vectors (all, and those of its best 5 % designs by true U) that have an outcome vector of the earlier problems within 0.1 (normalised units); and the distance from h_k(x*_k) to the earlier problems' outcome set. Prediction of the hypothesis: outcome comparisons help most on the problem whose near-optimal outcomes are *not* covered — `RE33_far`, k = 3 (best-5 % coverage 0.00, distance 0.16) — and not on `RE33_shift` (coverage 1.00).

### (b) Methods (every one is reported)

| name | what it carries from problem k to k + 1 |
| --- | --- |
| `pbo_v2_beta1` | nothing (from scratch on each problem) |
| `pbo_v2_beta1_tr` | PBO **with** transfer. Possible here only because the family shares its physical design variables: U_k(x) = c(z) + e_k(x) with z = the physical design (known affine map of the envelope), c shared, e_k per problem; same joint kernel and rule as ours with z in the place of the outcome vector, no simulator. Carries its design duels and the hyperparameters of c. For families that do not share design variables (different lift matrices, different simulators) there is nothing a preference-only method could carry: a design x of problem k has no counterpart in problem k + 1. A prior mean "Û_k as a function of x" is not used because the same x is a different physical design in each envelope. |
| `bope_tr` | BOPE (BoTorch reference) with its outcome comparisons — i.e. its g model — carried over. Transfer does not separate us from BOPE; a_k does (BOPE floor ≥ 3 s on every problem). |
| `sim_design_composite_v2_beta1` | nothing (ablation) |
| `sim_design_composite_v2_beta1_tr` | **critical comparison.** The joint model's g-part, learned through design duels only (mechanics in (c)). |
| `ours_v2_beta1` | nothing (ablation) |
| `ours_v2_beta1_tr` | **main method.** g-part carried over, default three-action rule. |
| `ours_v2_beta1_tr_mult` | as above; knows more problems are coming: in the three-action rule the expected variance reduction of an outcome duel is multiplied by the number of problems it serves (K − k + 1: 3, 2, 1). |
| `ours_v2_beta1_tr_invest` | as the main method; knows more problems are coming: the first 30 % of problem 1's comparisons (12 of 40) are outcome duels between **hypothetical** profiles drawn from the whole normalised outcome box [0,1]^m (no knowledge of any problem's achievable set), mutually non-dominated, pair chosen to maximise v²/(v + 1/(p(1−p))) (v = posterior variance of the g-difference, p = predicted answer). Problems 2, 3: default rule. |

Both "knows more is coming" rules, the multiplier and the 30 % share were fixed here and were not tuned. β = 1 and every other setting are those of notes/13.

Not carried by anyone: simulations and the outcome model (the brief asks for the h-model to be reset; in a one-simulator family simulations *could* be reused in physical coordinates, equally by every simulator method — not done).

### (c) Mechanics of carrying g over (joint model)

The joint duel GP gets one independent a-block per problem:

k(z, z′) = s2 · [ k_y(y, y′) + Σ_t ρ_t · 1[t = t′] · s s′ · k_a,t(x, x′) ],  z = (y, x, s, t).

Carried to the next problem: (i) all outcome duels (outcome vectors and answers); (ii) the earlier problems' design duels as rows (y = ĥ_t(x) from that problem's final outcome model, x, s = 1, t) with that problem's (ρ_t, ls_a,t) frozen at their final fitted values — this is how the g-relevant information of design duels is kept: the model still explains those answers as g + a_t, with a_t independent of the new a; (iii) the shared hyperparameters s2 and the k_y lengthscales as the warm start (refitted on all data together with the new problem's ρ and ls_a; the second start of the fit is the prior default, as in v2).
Reset: the outcome model and all simulations; the new problem's a-part (prior only; ρ, ls_a at the prior default); candidate sets; the recommendation.
Leakage guards: the state is a closed dictionary of queries, answers and fitted hyperparameters (`check_carry` rejects any other field), handed over through a JSON round trip, so no object of problem k (task, scorer, optimum, utility range, outcome model) can reach problem k + 1. Tests in `test_transfer.py`.

### (d) Metrics and decision rule

All in noise units (regret / s), paired by sequence seed (problem k of seed r uses seed 1000 r + k for every method).
- R_k(n): regret on problem k after n comparisons spent on problem k (figure: one panel per k).
- A_k = mean of R_k over the 8 checkpoints (n = 5..40): area under the curve; F_k = R_k(40).
- **Primary statistic: A_{≥2} = mean of A_2, A_3.** Secondary: F_{≥2}. Problem 1: A_1. Whole sequence: A_1 + A_2 + A_3 (charges the investment on problem 1; all methods spend 40 comparisons per problem, so equal human effort).
- Comparisons to target: first checkpoint with R_k ≤ 2 (noise scales), 45 if never.
- Cost-weighted: effort E = N_O + c_D N_D for c_D/c_O ∈ {1, 2, 4}; regret at the last recommendation within E = 20 c_D, computed from the same runs (the rule is not re-run with c_D; the node job does that).

**Decision rule.** For each transfer version of ours separately (main: `ours_v2_beta1_tr`), on each sequence:
- *supported* if it beats **both** `pbo_v2_beta1` (scratch) and `sim_design_composite_v2_beta1_tr` on A_{≥2} by ≥ 2 SE (paired) **and** its whole-sequence sum is not larger than either competitor's (it does not lose more on problem 1 than it gains later);
- *refuted for outcome comparisons specifically* if `sim_design_composite_v2_beta1_tr` is within 2 SE of it (or better) on A_{≥2}: then whatever transfers, transfers without outcome duels;
- *transfer itself* (with or without outcome duels) is judged by `*_tr` against the same method from scratch on A_{≥2}.
With 5 seeds a 2-SE difference is weak evidence; the node job (section 5) is the confirmation.

**Compute plan (login node, 3 processes × 1 thread, ≤ 60 min wall in total):** `RE33_far` seeds 0–4, the eight v2-engine methods; then `RE33_shift` and `RE37_far` with as many of seeds 0–4 as fit (same seeds for all methods of a sequence); `bope_tr` on seeds 0–1 of each sequence only if it fits (it is the slowest method by far). Whatever does not fit goes into the node job.

### 0.1 Deviations

1. **Seeds.** `RE33_far`: seeds 0–4 for the eight v2-engine methods, as planned. `RE33_shift`, `RE37_far`: seeds 0–2 only (compute). `RE37_shift` was not run.
2. **BOPE was not completed.** Three `bope_tr` sequence runs were started and stopped after 14.5 minutes without having finished. The node stalled during that period (three v2-engine runs that normally take 40–60 s took 770 s, almost all of it system time), so this is not a usable timing either. There is therefore no BOPE row in any table; the "ignores a" reference is the BOPE-floor line computed from the task (section 1), not a run.
3. **Post-hoc variant, added after the development and evaluation results were seen** (14:05): `ours_v2_beta1_tr_invest_oo` = the invest version carrying *only* the outcome duels and the k_y lengthscales (earlier problems' design duels and the pooled amplitude are dropped). Reason: the diagnosis in section 3 (the pooled amplitude grows from problem to problem). Run on the development sequence only, 5 seeds. It is exploratory, is labelled as such everywhere, and is in the node job. Adding it changed `pmpbo/sequence.py` (additive: one registry entry and three lines), so its logs carry code version `d4e2bcb347945f30` while all other pilot logs carry `ec1575c3d4a956d0`; the summary script prints that warning.
4. **Cost ratios** c_D/c_O ∈ {2, 4} are reported by re-weighting the c_D = 1 runs (section 2); the action rule was not re-run with the cost ratio (node job files `T1_transfer_cD2/4.tasks`).
5. **Compute.** About 70 minutes of wall time at ≤ 3 single-thread processes, i.e. over the 60-minute cap: screening and smoke runs 6, development batch 13.5, evaluation batch 21.5, BOPE (stopped) 14.5, post-hoc batch 14.6 of which about 13 were the stall, tests about 5. The first development batch was killed with its parent shell after 14 runs and restarted (finished runs were kept; runs are deterministic per seed).
6. One budget-12 regression run was executed from inside the frozen snapshot directory (read-only use; no file there changed — checked by modification times).

## 1. Task table and outcome-region overlap (no method involved; `scripts/transfer_tasks.py`)

Every problem of every sequence passes the screening rule. s is the parent task's noise scale (the same person on every problem).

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

Reading. `RE33_far`: problem 2's good outcomes are mostly covered by problem 1 (0.91), problem 3's are not covered at all (0.00; its optimum is 0.16 away from anything problems 1–2 can produce) — the case the hypothesis is about. `RE33_shift`: full coverage (1.00) — the case where design duels alone should carry g. `RE37_far`: intermediate (0.79, 0.80). Caveats: on `RE33_far` the third outcome is almost constant inside envelopes 2 and 3 (mean 1.00 and 0.99), so g is effectively two-dimensional there; the `RE37` envelopes have a small signal (sd(U)/s = 2.0–2.5, at the lower edge of the rule); problems 1 and 3 of `RE37_far` share the bump centre in their own coordinates (they are different physical designs, and no method carries a).

## 2. Results (`results_v4/summary_transfer.md` has every column, every pair and the cost-weighted tables)

A_k = mean of regret/s over the 8 checkpoints of problem k; A_{≥2} = mean of A_2, A_3 (primary); sum A = A_1 + A_2 + A_3; F_{≥2} = mean final regret/s on problems 2–3. Mean ± SE over seeds.

| sequence (seeds) | method | outcome duels per problem | A_1 | A_2 | A_3 | **A_{≥2}** | sum A | F_{≥2} |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `RE33_far` (5) | ours, transfer | 0.4 / 0.4 / 1.0 | 4.85 ± 0.62 | 2.05 ± 0.16 | 10.75 ± 4.51 | **6.40 ± 2.31** | 17.65 ± 4.96 | 4.59 ± 2.68 |
| | ours, transfer, ×problems-left | 10.2 / 3.6 / 0.2 | 7.85 ± 1.04 | 1.72 ± 0.10 | 5.09 ± 0.88 | **3.40 ± 0.43** | 14.66 ± 1.25 | 1.11 ± 0.46 |
| | ours, transfer, invest 12 | 12 / 0 / 0 | 10.13 ± 0.97 | 2.02 ± 0.15 | 5.88 ± 0.96 | **3.95 ± 0.54** | 18.04 ± 1.60 | 0.96 ± 0.30 |
| | ours, invest 12, outcome duels only (post hoc) | 12 / 0 / 0 | 10.13 ± 0.97 | 2.16 ± 0.36 | 3.79 ± 0.69 | **2.97 ± 0.34** | 16.08 ± 1.52 | 1.10 ± 0.33 |
| | sim + design, transfer | 0 | 4.77 ± 0.60 | 2.60 ± 0.34 | 9.17 ± 4.76 | **5.88 ± 2.38** | 16.53 ± 5.19 | 3.83 ± 2.64 |
| | PBO, transfer (physical design) | 0 | 5.75 ± 0.82 | 2.12 ± 0.27 | 6.66 ± 0.95 | **4.39 ± 0.43** | 14.53 ± 0.72 | 0.82 ± 0.32 |
| | ours, scratch | 0.4 / 2.2 / 0.4 | 4.85 ± 0.62 | 2.70 ± 0.48 | 4.06 ± 0.43 | **3.38 ± 0.24** | 11.61 ± 0.58 | 1.27 ± 0.51 |
| | sim + design, scratch | 0 | 4.77 ± 0.60 | 2.18 ± 0.22 | 4.30 ± 0.37 | **3.24 ± 0.08** | 11.25 ± 0.60 | 1.20 ± 0.45 |
| | PBO, scratch | 0 | 6.50 ± 0.43 | 2.27 ± 0.14 | 4.53 ± 0.59 | **3.40 ± 0.34** | 13.29 ± 1.11 | 1.83 ± 0.66 |
| `RE33_shift` (3) | ours, transfer | 0.3 / 0 / 0.7 | 3.73 ± 0.25 | 3.65 ± 0.90 | 6.03 ± 0.41 | **4.84 ± 0.61** | 13.41 ± 1.26 | 0.92 ± 0.15 |
| | ours, transfer, ×problems-left | 7.3 / 2.0 / 15.7 | 5.33 ± 1.15 | 3.53 ± 0.61 | 10.03 ± 2.48 | **6.78 ± 1.19** | 18.88 ± 1.33 | 4.86 ± 1.92 |
| | ours, transfer, invest 12 | 12 / 0 / 0 | 10.28 ± 1.58 | 2.65 ± 0.77 | 5.19 ± 0.85 | **3.92 ± 0.81** | 18.12 ± 2.49 | 0.30 ± 0.06 |
| | sim + design, transfer | 0 | 3.53 ± 0.05 | 3.66 ± 0.90 | 5.48 ± 0.75 | **4.57 ± 0.69** | 12.67 ± 1.39 | 0.75 ± 0.10 |
| | PBO, transfer (physical design) | 0 | 6.44 ± 1.17 | 2.61 ± 0.84 | 6.40 ± 1.23 | **4.50 ± 0.90** | 15.45 ± 0.87 | 0.77 ± 0.36 |
| | ours, scratch | 0.3 / 1.3 / 0.7 | 3.73 ± 0.25 | 3.04 ± 0.31 | 3.81 ± 0.91 | **3.42 ± 0.30** | 10.58 ± 0.84 | 0.68 ± 0.12 |
| | sim + design, scratch | 0 | 3.53 ± 0.05 | 3.12 ± 0.44 | 3.93 ± 0.88 | **3.52 ± 0.26** | 10.58 ± 0.56 | 0.68 ± 0.27 |
| | PBO, scratch | 0 | 9.42 ± 2.20 | 4.18 ± 0.80 | 4.22 ± 0.30 | **4.20 ± 0.38** | 17.82 ± 2.75 | 0.96 ± 0.22 |
| `RE37_far` (3) | ours, transfer | 1.3 / 0.7 / 0 | 2.45 ± 0.37 | 1.65 ± 0.22 | 2.45 ± 0.36 | **2.05 ± 0.23** | 6.54 ± 0.44 | 1.08 ± 0.25 |
| | ours, transfer, ×problems-left | 13.7 / 2.0 / 0 | 2.73 ± 0.63 | 1.32 ± 0.15 | 2.36 ± 0.45 | **1.84 ± 0.30** | 6.40 ± 0.72 | 0.68 ± 0.09 |
| | ours, transfer, invest 12 | 12.3 / 0 / 0 | 4.37 ± 0.26 | 1.54 ± 0.08 | 2.30 ± 0.36 | **1.92 ± 0.18** | 8.21 ± 0.59 | 1.05 ± 0.10 |
| | sim + design, transfer | 0 | 2.30 ± 0.43 | 1.16 ± 0.37 | 2.67 ± 0.43 | **1.91 ± 0.37** | 6.13 ± 0.96 | 0.72 ± 0.18 |
| | PBO, transfer (physical design) | 0 | 2.33 ± 0.45 | 1.38 ± 0.16 | 2.18 ± 0.26 | **1.78 ± 0.11** | 5.89 ± 0.48 | 0.93 ± 0.09 |
| | ours, scratch | 1.3 / 1.0 / 1.7 | 2.45 ± 0.37 | 1.56 ± 0.18 | 1.92 ± 0.34 | **1.74 ± 0.25** | 5.92 ± 0.68 | 0.88 ± 0.21 |
| | sim + design, scratch | 0 | 2.30 ± 0.43 | 1.36 ± 0.16 | 1.89 ± 0.37 | **1.63 ± 0.13** | 5.56 ± 0.22 | 0.58 ± 0.16 |
| | PBO, scratch | 0 | 2.21 ± 0.50 | 1.72 ± 0.24 | 2.14 ± 0.20 | **1.93 ± 0.22** | 6.08 ± 0.48 | 1.10 ± 0.36 |

Paired differences on the primary statistic A_{≥2} (first − second, negative = first better; [seeds first better / seeds]):

| comparison | `RE33_far` (5) | `RE33_shift` (3) | `RE37_far` (3) |
| --- | --- | --- | --- |
| ours transfer − PBO scratch | +3.00 ± 2.23 [1/5] | +0.64 ± 0.24 [0/3] | +0.11 ± 0.35 [2/3] |
| **ours transfer − sim+design transfer** | +0.52 ± 0.58 [2/5] | +0.27 ± 0.19 [0/3] | +0.13 ± 0.47 [1/3] |
| ours ×problems-left − PBO scratch | +0.01 ± 0.67 [3/5] | +2.58 ± 1.31 [0/3] | −0.09 ± 0.08 [2/3] |
| **ours ×problems-left − sim+design transfer** | −2.48 ± 2.62 [3/5] | +2.21 ± 1.39 [0/3] | −0.07 ± 0.07 [2/3] |
| ours invest − PBO scratch | +0.56 ± 0.62 [1/5] | −0.28 ± 1.14 [2/3] | −0.01 ± 0.37 [1/3] |
| **ours invest − sim+design transfer** | −1.93 ± 2.79 [2/5] | −0.65 ± 1.40 [2/3] | +0.01 ± 0.52 [1/3] |
| ours transfer − ours scratch | +3.02 ± 2.27 [1/5] | +1.42 ± 0.64 [0/3] | +0.31 ± 0.48 [1/3] |
| sim+design transfer − sim+design scratch | +2.64 ± 2.43 [1/5] | +1.05 ± 0.64 [0/3] | +0.29 ± 0.46 [1/3] |
| PBO transfer − PBO scratch | +0.99 ± 0.58 [1/5] | +0.31 ± 1.27 [1/3] | −0.15 ± 0.31 [1/3] |
| ours invest − ours scratch, problem 1 (A_1: price of the investment) | +5.27 ± 0.67 [0/5] | +6.55 ± 1.40 [0/3] | +1.93 ± 0.62 [0/3] |
| ours invest − ours scratch, whole sequence (sum A) | +6.42 ± 1.44 [0/5] | +7.54 ± 2.55 [0/3] | +2.29 ± 0.88 [0/3] |
| post hoc: invest, outcome duels only − ours scratch | −0.41 ± 0.28 [4/5]; sum A +4.46 ± 0.97 [0/5] | not run | not run |

Reading, by the rule of section 0(d):
- **Hypothesis not supported.** No version beats PBO from scratch by 2 SE on A_{≥2} on any sequence, and none beats sim+design with transfer by 2 SE; the whole-sequence sum of every transfer version of ours is larger than that of ours from scratch on every sequence (it is smaller than PBO from scratch only on `RE33_shift`, where ours from scratch is smaller still).
- **Outcome comparisons specifically:** sim+design with transfer is within 2 SE of (or better than) every transfer version of ours on every sequence, so the rule's verdict is "refuted for outcome comparisons". This is not because design duels carry g just as well: it is because nothing carried helps.
- **Transfer itself:** transfer − scratch is positive in 8 of 9 cells. The only place where transfer shows a consistent sign in its favour is problem 2 against PBO from scratch (A_2: ours ×problems-left −0.55 ± 0.17 [5/5] on `RE33_far`, −0.40 ± 0.09 [3/3] on `RE37_far`; ours transfer −0.53 ± 0.11 [3/3] on `RE33_shift`), and that is the simulator's head start, which the from-scratch simulator methods have as well; it is lost again on problem 3.
- **Isolated resolved differences in favour of an outcome-duel version**, for completeness: on problem 2 of `RE33_far` the ×problems-left version is ahead of sim+design with transfer (A_2: −0.87 ± 0.41, 5/5) and of ours with transfer (−0.33 ± 0.14, 4/5); on problem 3 of `RE37_far` it is ahead of sim+design with transfer (−0.31 ± 0.14, 3/3). Each is about 2 SE, on one problem of one sequence, among roughly 150 paired comparisons in the summary file, and the same version is the worst method on `RE33_shift`.
- **The overlap knob points the wrong way for the default method.** Where problem 3 is outside the covered outcome region (`RE33_far`), carried g hurts most (A_3 10.75 ± 4.51 against 4.06 ± 0.43 from scratch); outcome-duel investment removes that damage (5.09, 5.88, post hoc 3.79) but does not go below from-scratch. With full overlap (`RE33_shift`) transfer is also worse than scratch (+1.42 ± 0.64, 0/3).
- **Final regret** at 40 comparisons (F_{≥2}) tells the same story; the single resolved difference in favour of an outcome-duel version is invest − sim+design transfer on `RE33_shift` (−0.45 ± 0.17, 3/3 seeds, 3 seeds), against +0.33 ± 0.09 (0/3) on `RE37_far`. With this many comparisons that is what chance produces.
- **Cost-weighted** (E = N_O + c_D·N_D, regret on problems 2–3 at E = 20·c_D, c_D ∈ {1, 2, 4}): no transfer version of ours is better than sim+design with transfer by 2 SE at any cost ratio on any sequence, and the ×problems-left version is worse by 2.0 SE on `RE33_shift` (+3.8 ± 1.9, 0/3) (`RE33_far`: +1.40 ± 0.87, −1.45 ± 2.76, −2.22 ± 2.78 for default, ×problems-left, invest, identical across c_D to the first decimal because problems 2–3 contain almost no outcome duels). Over a whole sequence the invest version spends 12 outcome duels instead of 12 design duels, i.e. 444 instead of 480 units at c_D = 4: an 8 % saving in effort for a larger regret area.
- **Comparisons to reach 2 s** are in the summary file; they are too coarse (5-comparison grid, censored at 45) to add anything.

## 3. Why (diagnostics from the logs; `results_v4/diag_transfer.md`)

1. **There is little to save.** From scratch, after the first 5 comparisons of a problem the joint model's ĝ∘ĥ already correlates with the true g∘h at 0.93 / 0.93 / 0.98 (problems 1 / 2 / 3) on `RE33_far`; on the other two sequences it is lower and uneven (0.39 / 0.76 / 0.96 on `RE33_shift`, 0.63 / 0.83 / 0.57 on `RE37_far`, 3 seeds), and carrying g does raise it where it is low (`RE37_far` problem 3: 0.57 from scratch, 0.69–0.74 for the investing versions, but 0.19 for the default transfer) without lowering regret, because ĥ comes from the simulator and a monotone trade-off needs few answers. What takes the remaining 35 comparisons is a_k, which nobody can carry. (These correlations are over uniform designs, not near the optimum.)
2. **The pooled amplitude drifts.** The fitted amplitude s2 of the carried joint model grows from problem to problem (median at the end of problems 1 / 2 / 3 on `RE33_far`: 17 / 32 / 63 for ours with transfer, 17 / 27 / 39 for sim+design with transfer, 12 / 31 / 47 for PBO with transfer; from scratch it stays at 11–23). This is the known behaviour of the Laplace evidence with consistent answers (notes/13 §1, item 3), now fed with 80–120 pooled duels. The new problem's unmeasured part inherits that amplitude as its prior scale; in 2 of 5 (ours) and 1 of 5 (sim+design) runs on `RE33_far` problem 3 the plausible set then never shrinks below the whole candidate set, every design duel is a far-apart pair, and the recommendation does not move for 40 comparisons (regret 28 s and 11 s). These runs account for most of the "transfer is worse" mean on that sequence; the other three seeds of ours with transfer have A_3 = 4.6–5.1 against 4.06 from scratch.
3. **Outcome duels do not reliably prevent this.** On `RE33_far` the two investing versions had no stuck run (amplitudes 26–34), but on `RE33_shift` the ×problems-left version asked 16 outcome duels on problem 3 (99 % of that version's 75 outcome duels on the sequence had a true gap above 3 s), ended with amplitude 100 and was stuck in 2 of 3 runs.
4. **Outcome duels are still mostly decided in advance.** 80–100 % of all outcome duels asked on the RE33 sequences have a true gap above 3 s (42–64 % on RE37), including the "invest" duels chosen by the uncertainty-reduction score among non-dominated hypothetical profiles. Same finding as notes/13 §3; the new pair rule did not fix it.
5. **Hypothetical profiles did reach the uncovered region only partly.** Distance from h_3(x*_3) to the nearest carried outcome-space point on `RE33_far`: 0.164 (default), 0.166 (×problems-left), 0.148 (invest), 0.170 (sim+design): 12 profiles from a three-dimensional box do not put a point near a specific optimum.

## 4. What a referee would attack

- **The benchmark makes g easy.** A smooth monotone Chebyshev trade-off over 3 normalised outcomes (2 effective on two RE33 envelopes) is learned in a handful of duels once ĥ is known. The hypothesis needs a g that is expensive to learn (thresholds, interactions, more outcomes) — untested; the `target_then_min` and `priority` g of `hidden.py` are the obvious next step.
- **Three seeds on two of three sequences**, 5 on the other; SEs of 0.2–2.5 noise scales. A real effect of the size seen post hoc (0.4 s per later problem) could not have been detected.
- **K = 3.** An investment of about 5 s of area on problem 1 that returns 0.4 s per later problem needs K above 12 to break even; nothing here tests long sequences.
- **The negative transfer is partly a model defect** (pooled amplitude), not a property of the idea. A per-problem amplitude, or carrying only outcome duels (post hoc), removes it; neither was pre-registered and the post-hoc variant was seen on the development sequence only.
- **The "sequence" is synthetic**: sub-boxes of one simulator with an invented a. In such a family the simulator runs could also be carried over (not done), and PBO can transfer through the physical design — in a family where it cannot, the comparison would be kinder to us, but the from-scratch results say there is nothing to win.
- **Invest rule and share (30 %), the multiplier, β = 1** were fixed without tuning; a referee on our side would say the outcome-duel pair rule is weak (item 4 above), a hostile one that three versions of ours were tried.
- **BOPE is missing** from the pilot.
- **Screening**: RE37 envelopes sit at sd(U)/s ≈ 2; curves there are close to noise-limited for every method.

## 5. Node job (nothing submitted)

`results_v4/slurm_tasks/T1_transfer.tasks` (800 lines) + `T1_transfer_cD2.tasks`, `T1_transfer_cD4.tasks` (320 each); description and command in `T1_transfer.info`. One line = one method on one whole sequence (stateful). Content: the four screened sequences × nine v2-engine methods (the eight of section 0 and the post-hoc variant) × seeds 0–19, `bope_tr` and `bope` × seeds 0–9, and the four cost-aware methods re-run with c_D = 2 and 4. 1440 runs; v2-engine runs measured at 30–80 s each (about 25 core-hours); BOPE not measured (guess 30 min per run, 40 core-hours); about 31 node-minutes of work at 126 parallel, request 90 min. The driver works unchanged (`pmpbo.run --sequence`), run as three invocations (see the info file). Decision rule: section 0(d), unchanged; in addition, for the post-hoc variant, "A_{≥2} better than ours from scratch by 2 SE on at least three of four sequences" before anything is said about it.

## 6. Code (`code_v4/`, from snapshot `v2_584c521`)

Changes: `task.py`, `hidden.py` (envelopes, bump centre), `laplace.py` (per-problem a-blocks), `methods/v2.py` (carry-over, `pbo_tr_v2`, invest and multiplier rules), `methods/core.py` (two `MethodConfig` fields, BOPE carry), `sequence.py` (new), `run.py` (`--sequence`); scripts `transfer_tasks.py`, `summarize_transfer.py`, `transfer_diag.py`, `make_transfer_tasks.py`; `figures/plot_v4_transfer.py`; README section. Without `--sequence` and without envelopes the code reproduces the snapshot query for query (one budget-12 run compared). Every per-problem log has `code_version`, `outcome_ranges`, `x_opt`, per-checkpoint `hyper`, and `carried_in` (numbers of carried outcome duels and earlier design duels, the frozen a-blocks, the shared hyperparameters at the start, and what was reset); the sequence log adds `carried_coverage_diag` (ground-truth diagnostic). Tests: 82 pass on the final code (the 75 of the snapshot and 7 new ones in `tests/test_transfer.py`: envelope tasks keep the simulator's outcome meaning and the person's noise scale; the kernel's problem blocks share only the g-part; after a hand-over the posterior of g is identical to the one at the end of the previous problem while the new a-part is exactly at its prior; the carried state is a closed list of fields and equals the logged queries and answers; a spy test that no hidden function of an earlier problem is evaluated once the next problem has started, for three transfer methods; from-scratch sequence runs equal single-problem runs; BOPE's carried comparisons), 285 s. Final code hash `d4e2bcb347945f30` (pilot logs: `ec1575c3d4a956d0`, differing only by the post-hoc registry entry, see 0.1.3); the node job must be run from a snapshot of the final state.
