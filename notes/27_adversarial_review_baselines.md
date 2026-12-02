# 27 — Adversarial review of the additional baselines (notes/21, snapshot `v2_584c521_baselines`) (2026-11-30)

Scope: `pmpbo/methods/baselines.py`, `pmpbo/tests/test_baselines.py`, the two changed files, notes/21, the reference-number scripts in `baselines/`, and the logs present in `suite_baselines/` (5,710 of the 5,760 launched runs at 16:35, `mobo_then_pick_sched` still running; my full pass over the logs read 5,574 of them, with `mobo_then_pick_sched` at 400 and `fixed_weight_mobo_lin` at 374; `B_generous.tasks` not launched). Nothing in the snapshot or in any results directory was modified. Everything I executed ran from a copy (`code/review_checks_baselines/code_copy/`, code hash `86f912d7d92840dd`, the hash in the logs). Method runs: development task only (RE37, bump a on coordinates 0–3, λ = 1). On the frozen tasks I only evaluated hidden functions (floors) and read logs. Scripts and outputs are in `code/review_checks_baselines/`; file names are given with each finding. Login node, at most two single-thread processes.

Units: noise scales s. "±" is one standard error.

## 0. Verdict

| baseline | fair representative of the approach? | why |
| --- | --- | --- |
| B1 `mobo_then_pick` | **No** | Its result is fixed by the candidate set before the first comparison. The pick converges in 30–50 comparisons; the rest of the human budget re-asks one pair. A "pick, then refine" variant of the same workflow reaches 0.21 ± 0.07 s where the coded one stays at 7.01 ± 0.51 s (development task, 5 seeds). |
| B2 `bope_then_pick` | **No** | Same structure, plus k = 10 at separation 0.1 sits at the unfavourable end of its own sensitivity table. 6–8 distinct pairs are asked in 50 design comparisons. k = 10 at separation 0.2 gives 0.67 s against 3.72 s (development task, 3 seeds). |
| B3 `residual_two_phase` | **Yes, with caveats** | Same model care, pair rule, candidate sets and recommendation as ours. Caveats: one fixed-weight proxy instead of learned weights; all simulations up front with no matched-schedule arm. |
| R1 `random_then_pick` | Yes, as a reference | Exact floors; same picker defects as B1. |
| R2 `fixed_weight_mobo` | Yes, as a reference | No issue found. |

No bug was found in label orientation, candidate bookkeeping, scoring, determinism or information access. One real bug: the schedule arm of B1 silently drops human comparisons (issue 3). No existing method changed.

The headline consequence: "ours wins 24/24" against B1, B2 and R1 is in the logs, and it is the candidate floor, not the comparison stage. Mean R100 minus mean `candidate_floor` is 0.08–0.16 s for these methods. Those wins say that a frozen finite candidate set misses the optimum; they do not say that the workflow "optimise the measured outcomes, then let the engineer choose and refine" loses to ours. Matched preference-only BO (`pbo_v2_beta1`) already ties ours on these tasks (notes/24, S2), and the picker of B1/B2/R1 is that method on a frozen set.

## 1. Issues, ranked

### 1. B1, B2, R1 stop being able to use the human after the pick converges — HIGH, favours ours

- Code: `baselines.py:296–298, 328–330` (candidates = non-dominated simulated designs, frozen in the main arm), `126–139` (pair rule on the frozen set, no stop or refinement step), `145–147` (recommendation restricted to the set).
- Logs (`r6_logs.py`, `r6_logs.out`; 480 runs per method):

| method | share of the last 50 comparisons that repeat one pair | rounds (last 50) with plausible set ≤ 2 | distinct pairs asked | mean R100 − floor | runs ending > 1 s above floor |
| --- | --- | --- | --- | --- | --- |
| `mobo_then_pick` | 0.87 (0.73–0.97 by task) | 0.85 | 5–28 | 0.15 s | 16 / 480 |
| `random_then_pick` | 0.86 (0.74–0.96) | 0.97 | 24–38 | 0.16 s | 28 / 480 |
| `bope_then_pick` (50 design comparisons) | 0.69 (0.52–0.76) | 0.71 | 6–8 | 0.08 s | 10 / 480 |
| `bope_then_pick_o20` (80) | 0.88 | 0.88 | 6–8 | 0.08 s | 11 / 480 |

  So about 43 of the last 50 comparisons of B1 and R1 are one pair asked again. The candidate floor is reached, and nothing else can happen.
- Experiment (`x2_b1_variants.py`, `x2_b1_s*.json`; development task, seeds 0–4, identical stage-1 simulations and engineer; my seed-0 "front" run reproduces the author's smoke run value for value):

| variant | R at 30 | R at 40 | R at 60 | R100 | AUC (mean of min(r, 10)) |
| --- | --- | --- | --- | --- | --- |
| `front` (coded B1) | 7.13 | 7.07 | 7.07 | 7.01 ± 0.51 | 7.33 |
| `allsim` (pick among all 60 simulated designs) | 4.48 | 4.01 | 4.01 | 4.01 ± 0.78 | 4.81 |
| `pick_refine` (30 comparisons on the front, then the same duel GP refines around the incumbent) | 7.13 | 2.41 | 0.23 | 0.21 ± 0.07 | 2.91 |
| `seeded_pbo` (`pbo_v2_beta1` with the stage-1 designs as standing candidates) | 3.59 | 1.08 | 0.46 | 0.42 ± 0.37 | 1.91 |
| `pbo_v2_beta1` | 1.66 | 0.31 | 0.32 | 0.34 ± 0.19 | 1.33 |
| `ours_v2_beta1` | 0.80 | 0.26 | 0.16 | 0.12 ± 0.04 | 0.62 |

  Front floors were 6.08–6.30 s; all-simulated floors 2.0–6.3 s (41–47 of 60 stage-1 designs are on the front, so showing the engineer everything simulated helps little). `pick_refine` removes 97 % of B1's final regret; ours keeps an AUC lead because the first 30 comparisons go to front designs. Five seeds, one task: the size is indicative, the direction is not in doubt.
- Fix: add the refine variant (section 4) as a main arm, and word the B1/B2/R1 result as "a frozen candidate set has this floor".

### 2. B2: k = 10 with separation 0.1 wastes the screening budget and is the unfavourable setting — HIGH, favours ours

- Code: `baselines.py:60` (`TOPK, TOPK_SEP = 10, 0.1`), `430–438`.
- notes/21 already shows it: r2 at k = 10 is ≥ 3 s on 23 tasks at separation 0.1 and on 18 at 0.2; "fixed before these numbers were computed and is not changed". The author's own R1 smoke run showed the picker settling 60 candidates by comparison 40, so 10 candidates for 50 comparisons was known to be slack.
- Logs: 6–8 distinct pairs in 50 design comparisons; R100 − floor = 0.08 s. B2 lands on its floor (3.7–18.1 s by task) with about 35 comparisons to spare.
- Experiment (`x3_b2_variants.py`, `x3_b2_s*.json`; development task, seeds 0–2, one BOPE stage 1 per seed, every rule from the same state and engineer; seed 0 reproduces the smoke run):

| stage-2 rule | candidate floor (mean) | R100 (mean; per seed) |
| --- | --- | --- |
| coded: top-10, separation 0.1 | 3.72 | 3.72 (3.97, 3.59, 3.60) |
| top-30, separation 0.1 | 0.88 | 1.17 (2.08, 0.57, 0.86) |
| top-10, separation 0.2 | 0.67 | 0.67 (0.59, 0.57, 0.86) |
| top-30, separation 0.2 | 0.55 | 0.55 (0.59, 0.57, 0.48) |
| 10 / 30 maximisers of posterior samples of ĝ | 7.21 / 6.66 | 7.21 / 6.66 |
| free refinement (pbo_v2 rule from the BOPE recommendation, 50 comparisons) | – | 1.39 (1.01, 2.12, 1.03) |

  Posterior-sample candidates are **worse** than the coded rule: samples of ĝ move along the g-optimum, not towards a. I expected them to help; they do not, so the diverse-top-k idea is right and the fault is in k and the separation.
- True-g floors on frozen tasks (`x4_floors.py`; the k = 10, sep 0.1 values reproduce notes/21 exactly):

| task | k = 10 / 30 / 60, sep 0.1 | k = 10 / 30 / 60, sep 0.2 | designs within 2 s / 3 s of the best g∘h |
| --- | --- | --- | --- |
| 1 RE37 cheb | 5.36 / 4.41 / 2.09 | 5.55 / 0.56 / 0.56 | 0.43 / 0.07 |
| 5 RE35 cheb | 10.19 / 5.64 / 4.93 | 5.78 / 3.85 / 0.65 | 0.29 / 0.29 |
| 11 RE33 cheb | 7.51 / 6.03 / 3.93 | 5.11 / 1.93 / 0.89 | 3.93 / 2.67 |
| 21 RE42 ttm | 2.87 / 0.03 / 0.03 | 0.23 / 0.23 / 0.23 | 0.03 / 0.03 |

  Separation 0.2 with k = 10 is not reliably better on the frozen tasks (task 1: 5.55); k = 30–60 at separation 0.2 is.
- The 50/50 split is defensible and has its sensitivity arm; the 20/80 arm cannot help while k = 10 (0.88 of its last 50 comparisons repeat one pair).
- Fix: section 4, B2.

### 3. `mobo_then_pick_sched` drops human comparisons without saying so — MEDIUM (bug), favours ours

- Code: `baselines.py:344–356`. The loop runs over slots; when `next_pair()` returns `None` (current front has fewer than two designs) nothing is asked, the slot is spent, and the checkpoint still reports `n_human = slot`.
- Logs (`r7_sched_budget.py`, the 400 runs present when read): RE33 mean 87.2 comparisons asked (minimum 28, 14 of 20 seeds short); RE35 93.4 (minimum 80, 16 of 20); RE34 97.2; RE42 99.3; RE37, RE41 complete. notes/21 section 9 lists the budget flags it expects (R2, task 4); this one is not among them.
- Effect on R100 is small here because the arm sits on its floor anyway, but the arm is the evidence for prediction B1-d and its early checkpoints are not at the stated budget. Fix: ask only when a pair exists and do not advance the comparison count otherwise (simulations still arrive on their schedule); rerun the arm.

### 4. The finite picker can exclude the best candidate for good — MEDIUM, favours ours

- `x5_front_picker_diag.py` (development task, fronts of seeds 2 and 3): by comparison 20 the plausible set is two designs that do not include the best one (1.6–2.6 posterior sd below the incumbent); comparisons 20–100 re-ask that pair and the run ends 2.0–2.2 s above the floor. The same data with β = 2, or with the pair "optimistic challenger against incumbent", find the best candidate (by comparison 50 and 20). The continuous engine has the same rule but gets fresh candidates every round; the frozen set has no way back.
- Frequency in the logs: 16/480 (B1), 28/480 (R1), 10/480 (B2) runs end more than 1 s above their floor; mean cost 0.08–0.16 s. Small next to the floors, but it adds to R1's deficit on the tasks where R1 could otherwise tie (floors 0.56–0.89 s on tasks 8–13; R100 0.80–1.12).
- Fix: when the plausible set has two members and their pair has been asked m times, widen β for that round or ask the challenger pair.

### 5. The max-variance pair rule is slow on a finite set — MEDIUM for R20 and AUC, none at R100; favours ours

- `x1_picker.py` (development task, the 60 Sobol designs R1 would use, seeds 0–9), regret above the candidate floor:

| rule | at 10 | at 20 | at 30 | at 40–100 | recommendation is the best candidate at 20 / 40 |
| --- | --- | --- | --- | --- | --- |
| coded (max variance in the plausible set, β = 1) | 3.24 | 1.23 | 0.97 | 0.17 | 0.3 / 0.8 |
| challenger against incumbent, same GP | 0.47 | 0.10 | 0.10 | 0.10 | 0.9 / 0.9 |
| model-free knockout tournament (95–100 duels) | – | – | – | 0.32 at 100 | 0.5 at 100 |

  With 240 candidates (5 seeds) the coded rule needs 40 comparisons to come within 1 s and 80 to settle (gap 0.12 s).
- The author's choice of a GP over a bandit rule is right (the GP beats the knockout). Using the v2 rule keeps parity with ours. But the claim in notes/21 that B1/R1 "may be ahead at R20" is tested with a rule that is seven to twelve times further from the floor at 10–20 comparisons than a simple alternative. Fix: report the challenger rule as a sensitivity arm for R1 and B1 before reading any early-checkpoint comparison.

### 6. B3 departs from Cercola et al. where it matters for a wrong guess — MEDIUM, favours ours on the badly guessed tasks

Method sections read on arXiv (2603.24138, 2511.04751); notes/21's description of both is accurate. Departures:

| # | paper | ours (`baselines.py`) | likely direction |
| --- | --- | --- | --- |
| 1 | Cercola: f_hp = Σ w_r J_r with **all weights learned** jointly | one fixed equal-weight scalarisation, one learned scale c (`:579`, `:486–526`) | against the baseline when the guess is wrong (r3 lin 16–53 s on 8 tasks) |
| 2 | Theiner: all 100 numerical evaluations first (80 integrated variance, 20 EI). Cercola: no simulation phase at all | all N_def first, 80 % Sobol, 20 % EI on the proxy (`:612–630`) | "all simulations first" is in Theiner only. Helps the baseline early (60 simulations at comparison 0; ours has 2(d+1) and ends at 21–37) |
| 3 | Theiner AR1: no scale between g_lf and δ | learned c with the amplitude prior of every other component (`:635`) | helps the baseline (it never sees s). Fitted c is 1.6–4 times below 1/s for `_trueg` (task 1: 30 against 60.8; task 9: 1.5 against 5.1): the prior shrinks the proxy, the residual absorbs the rest |
| 4 | probit + NUTS; predictive variance of g_lf inside the likelihood | logit + Laplace MAP; outcome-GP variance enters the plausible set | neutral; identical to ours |
| 5 | EUBO pairs over the continuous domain | v2 max-variance rule in main arms, EUBO as sensitivity | helps the baseline: in the logs the EUBO arms lose to ours on 13–14 tasks, the matched arms on 2–6 |
| 6 | GP on the scalar numeric objective | p applied to per-outcome GP means | neutral to helpful |
| 7 | Cercola: candidate against incumbent, noise-free user, cross-validated hyperparameters, QP surrogate | not implemented | unknown; stated in notes/21 |
| 8 | Theiner: kernel and priors not stated | v2 priors, ARD, two-start fit, same candidate sets and continuous recommendation | equal care: checked line by line against `v2.py` |

The residual GP gets exactly the treatment of ours. The one departure that handicaps the baseline is 1; the fix is the learned-weights arm of section 4.

### 7. Advantages given to baselines — LOW to MEDIUM, favours the baselines

- All simulations before the first comparison for B1, R1, B3 (acknowledged in notes/21). Only B1 has a matched-schedule arm, and that arm has issue 3. B3 has none, so an AUC or R20 lead of B3 over ours cannot be attributed to the proxy rather than to timing. Fix: a `_sched` arm for `residual_two_phase_lin` and `_trueg`, or an ours arm with N_def simulations up front.
- B1, R1, B3 hold 58–66 simulations; ours used 21–37 on these tasks by its own rule.
- `_trueg` is given the hidden g; `_cheb` and `fixed_weight_mobo` are the truth on the 8 chebyshev tasks (both labelled).
- B2's stage 2 drops BOPE's ranking (zero prior mean). With 10 candidates and 50 comparisons this costs nothing measurable (gap 0.08 s).

### 8. Predictions and thresholds (notes/21 section 7) — LOW to MEDIUM

- **B1-a, R1, B2-a, R2 cannot be won by the baseline.** Each says the method stays above a floor computed from the hidden functions before the run, and `regret ≥ candidate_floor` is a hard check. They are honest floor checks, not tests of the approach, and should be reported under that name. The thresholds are not rigged; they are uninformative.
- **B3-a cannot discriminate.** "`_trueg` ties ours on ≥ 20 tasks" would also hold for `pbo_v2_beta1`, which has no proxy at all. The proxy can only show at early checkpoints, where the timing confound of issue 7 applies.
- **"Wins" has no margin.** A win is 2 SE with any mean difference; a tie needs both 2 SE and < 1 s. In the logs, 5 of the 6 "ours wins" over `_lin`, 2 of 2 over `_trueg`, 7 of 9 over `_cheb` and 7 of 24 over R1 are differences below 1 s. With 24 tasks × 15 arms and no multiplicity control, 2-SE cells in both directions are expected by chance (`_lin` "beats" ours on 2 tasks, `_trueg` on 1). Fix: require ≥ 1 s as well as 2 SE for a win, or use the problem-level exact test of notes/18.
- B3-b and B3-c are stated so that the baseline can win, and the stated consequence of B3-b being refuted (the paper's claim moves to "model the unmeasured part on the design space") is the honest one. Nothing rigged there.
- Task 4 (m = 1) gives B1 nothing to ask; it is one of the 16 tasks of B1-a. Report it separately.

### 9. Smaller points

- notes/21 says the 14 failures of the first full test run were the 50/50-split assertion. Rerun with the original parametrisation (`pytest_original_parametrisation.out`): 14 failed, 10 passed; 9 at the split assertion, 3 (`fixed_weight_mobo*`) at "human comparisons equal the budget", 2 (`*_gen`) at the simulation count. All by design, none a defect. Full suite in my copy at the final hash: **104 passed** (`pytest_full_copy.out`).
- `baselines/smoke/verify_unchanged.out` was produced at an earlier hash (`a36a8847…`) than the snapshot (`86f912d7…`). Not a problem: `diff -r` shows only the additions notes/21 lists, the new module patches nothing at import, and stage 1 of B2 reproduces the logged `bope` runs of the old snapshot query by query and checkpoint by checkpoint on all 960 node runs (`r8_bope_stage1_identity.py`).
- Killed runs: none so far (0 `.failed`, 0 `.tmp`, no `FAILED`/`Killed` line in `slurm_logs/base_N*.runs.err`; eleven arms have exactly 480 logs at 16:35, `mobo_then_pick_sched` 430 and rising). `suite/analyze.py` flags short seed sets, so a killed run would show as a missing seed, not as a failure. Count files against the task list before analysing.
- Four negative regrets and two runs with a fit failure, all in B3 arms on RE35: the known beatable cached optimum of RE35 (notes/24, S8).
- R2 recommends the best simulated design, not the continuous maximiser of the GP mean. Negligible.

## 2. Reference floors recomputed (`x4_floors.py`, hidden functions only, tasks 1, 5, 11, 21)

- **Reproduce exactly:** R1 (mean and worst seed, N_def and N_gen), r2 at k = 10 / sep 0.1, and the "x* dominated by" margin, on all four tasks. R1's per-run `candidate_floor` in the logs equals the table (task 1: 2.18; task 11: 0.56).
- **r1 differs:**

| task | notes/21: sample (optimistic) / projected (working floor) | my non-dominated set after 8 densification rounds | mean `candidate_floor` of `mobo_then_pick` in the logs |
| --- | --- | --- | --- |
| 1 RE37 cheb | 4.82 / 7.07 | 5.71 (settled: 5.65, 5.69, 5.69, 5.71) | 5.71 |
| 11 RE33 cheb | 7.34 / 8.13 | 8.11 (settled) | 8.66 |
| 5 RE35 cheb | 1.01 / 1.28 | ≤ 3.58, still falling (d = 7: my set is not exhaustive, so this does not contradict 1.28) | 3.48 (12 candidates) |
| 21 RE42 ttm | 0.0 / 12.29 | 6.0 (stable over five rounds; d = 6, m = 3, so not certain) | 7.55 |

  The working floor of task 1 is too high by 1.4 s. The floors of the fronts stage 1 actually finds are far above the true-front floor where the front is poorly resolved (RE35: 3.5 against ≤ 1.3).
- **The floor understates what the workflow could do.** Best U among designs dominated by at most ε of the outcome range:

| task | ε = 0 | 0.5 % | 1 % | 2 % | 5 % |
| --- | --- | --- | --- | --- | --- |
| 1 RE37 cheb | 5.71 | 4.36 | 3.81 | 2.73 | 0.81 |
| 5 RE35 cheb | ≤ 3.58 | 0.0 | 0.0 | 0.0 | 0.0 |
| 21 RE42 ttm | 6.0 | 3.1 | 0.08 | 0.0 | 0.0 |
| 11 RE33 cheb | 8.11 | no design within 5 % comes closer (x* is dominated by 32 %) | | | |

  On RE35 and RE42 the optimum is within 0.3–1.3 % of the front. An engineer shown near-front designs, or one who refines around the pick, is not bound by r1 there. On RE33 the floor is real for any front-based set, and only refinement away from the front removes it.

## 3. Parity table

| item | ours (`ours_v2_beta1`) | B1 / R1 | B2 | B3 |
| --- | --- | --- | --- | --- |
| human comparisons | 100 | 100 (sched arm: 28–100, issue 3; task 4: 0) | 50 + 50 | 100 |
| simulations | 2(d+1) at start, 21–37 used | 58–66, all at start | 58–66, BOPE's schedule | 58–66, all at start |
| initial designs | `sobol(2(d+1), d, seed)` | same (R1: the first of its N) | same | same |
| noise scale, g, a | hidden | hidden | hidden | hidden (`_trueg`: g given) |
| outcome normalisation | package ranges | same | same | same |
| duel model, priors, fit | Laplace GP, v2 priors, two starts | same | same in stage 2 | same + scale c |
| pair rule, β | max variance in plausible set, 1 | same, on a frozen set | same, on 10 designs | same (EUBO arms separate) |
| candidate designs per round | 256 fresh Sobol + compared + maximiser + 64 local | frozen: front (12–54) / all N | frozen: 10 | as ours |
| recommendation | continuous maximiser | best of the frozen set | best of 10 | continuous maximiser |
| outcome information in the duel model | yes | no (designs only) | no in stage 2 | through the proxy |

The rows "candidate designs" and "recommendation" are the whole difference between B1/B2/R1 and `pbo_v2_beta1`.

## 4. The strongest variant of each approach

**B1 → `mobo_pick_refine`.** Stage 1 unchanged (N_def simulations, qLogNEHVI). Stage 2a: the coded picker on the front for 30 comparisons, or until the plausible set has had two members for three rounds. Stage 2b: the same `PairModel` continues with all duels and warm hyperparameters; candidates per round are the v2 set (256 Sobol, all compared designs, the continuous maximiser, 64 local perturbations of sd 0.1); max-variance pair, β = 1; continuous recommendation. Optionally simulate each new incumbent within N_gen, for realism only (the model does not use outcomes). A working implementation is the class `Seeded` with `n_pick = 30` in `x2_b1_variants.py`. A second arm, for a referee who wants the outcomes used: `sim_design_composite_v2_beta1` started from the stage-1 simulations.

**B2 → two arms.** (i) `bope_then_pick_k30`: k = 30, separation 0.2, challenger-against-incumbent pair rule; nothing else changes. (ii) `bope_then_refine`: n_O = 20; then `ResidualEngine` with the proxy p(y) = BOPE's posterior mean ĝ(y), scale c learned, residual GP on the design, v2 candidates, continuous recommendation. That is B3 with a learned proxy, reuses reviewed code, and is the form in which "BOPE plus a correction step" can reach the optimum.

**B3 → `residual_two_phase_wlin`.** f(x) = Σ_j w_j ĥ_j(x) + δ(x), w_j ≥ 0 learned with δ's hyperparameters, prior log w_j ~ N(log(2 / (√m · sd_j)), 0.75) with sd_j the spread of outcome j over the simulations; no hidden information. Plus a matched-schedule arm for `_lin` and `_trueg`.

**R1.** Keep; add the challenger rule as a sensitivity arm.

**`B_generous.tasks` (not launched, 242 core-hours).** `mobo_then_pick_gen` cannot change any conclusion: with front-only candidates more simulations sharpen the front and do not lower the floor (notes/21 predicts this itself). The refine arms above are a better use of the node time. This is a recommendation; the decision is the manager's.

## 5. What I did not do

- No method was run on a frozen task. The size of the refine effect is measured on the development task only (5 seeds for B1, 3 for B2).
- The strongest variants are specified and, for B1 and the B2 candidate rules, prototyped in the review scripts; they are not in the snapshot and have no tests.
- r1 was recomputed for 4 of 24 tasks; my non-dominated sets are not exhaustive for d ≥ 6.
- The log pass is partial for two sensitivity arms: `mobo_then_pick_sched` (400 of 480 read) and `fixed_weight_mobo_lin` (374 of 480 read). The other ten arms were read in full (480 each).
- The log tables are a sanity check, not the analysis: tallies use the 2-SE rule of notes/21 as written and no multiplicity control.

---

# Round 2 — review of the strongest variants (snapshot `v2_584c521_baselines2`, hash `10a46bf5a1de6943`) (2026-11-30, 18:00)

Scope: `methods/baselines2.py`, the edits to `methods/baselines.py`, the round-2 section of notes/21, `baselines/DEV_LEDGER.md`, and all 5,280 logs of `suite_baselines2/`. Nothing in the snapshot or the results was modified; I ran from a copy (`code/review_checks_baselines/round2/code_copy/`, same hash). My method runs are on the development task only; on the frozen tasks I read logs and evaluated hidden functions at logged designs. Scripts and outputs: `code/review_checks_baselines/round2/`. Units: s; D_p = per-problem mean of per-task mean paired differences (ours − baseline, negative = ours better), 8 problems, exact two-sided Wilcoxon. Regret is rescored where a logged recommendation beat the cached optimum (RE35 tasks 5–7, by 0.10–0.17 s; no recommendation beat the RE42 optimum). Paired differences are unaffected by this.

## R2.0 Verdict

| variant | implements the specification? | fair representative now? |
| --- | --- | --- |
| `mobo_pick_refine` | yes | **Yes.** The pick length of 20 is defensible (R2.1). |
| `bope_then_refine` | yes | **Yes.** Fitted scale has median 1.04, so the scale prior does no harm. |
| `bope_then_pick_k30` | yes | Yes, as the strongest frozen-set form. It is a floor reference: R100 sits 0.29 s above its candidate floor. |
| `residual_two_phase_wlin` | yes | **Yes, with a caveat** shared by every residual-engine arm (R2.2). It is not stronger than `_lin`; my expectation was wrong. |
| `_lin_sched`, `_trueg_sched`, `_wlin_sched` | yes | Yes, with the same caveat, which is larger for these arms. |
| `ours_v2_beta1_simsfirst`, `sim_design_composite_v2_beta1_simsfirst` | yes (configuration only) | Yes. |
| `random_then_pick_chal` | yes | It does what I specified, and **my specification was wrong**: it ends worse than round-1 R1 on 8 of 8 problems (R2.3). |
| `mobo_then_pick_sched` budget fix | yes | Fixed: 100 comparisons asked in all 460 runs outside task 4. |
| picker "cannot strand the best" | partly | True for the `unstick` option. **Not true for the challenger rule**, as notes/21 claims (R2.3). |

No arithmetic or bookkeeping bug found in round 2. Existing methods are unchanged. Two things bias comparisons, both against baselines: the residual engine under-explores (R2.2), and the challenger pair strands candidates (R2.3).

## R2.1 Each variant against its specification

- **`mobo_pick_refine`** (`baselines2.py:51–131`). Stage-1 designs equal those of round-1 `mobo_then_pick` in all 480 runs; all 9,200 pick duels are between front designs; 20 pick duels then 80 `refine_mv` duels; task 4 refines for all 100 (`d4_identities.py`). No stage-1 failure.
- **Pick length.** The ledger's rule chose 20 over 30 on AUC, and R100 went from 0.10 to 0.21 on seeds 0–4. I ran both lengths on seeds 5–9, which played no part in the choice (`p1_pick_length.py`): R100 0.28 ± 0.11 (20) against 0.26 ± 0.13 (30). Over all ten seeds the paired difference 20 − 30 is +0.07 ± 0.10 s on R100 and −0.26 ± 0.10 on AUC. The rise was noise; 20 is the better setting for the baseline on the criterion that was stated first and not worse at the end.
- **`bope_then_pick_k30`, `bope_then_refine`.** Stage 1 equals the logged `bope` run query by query and checkpoint by checkpoint in all 960 runs; 50/50 and 20/80 comparisons; 30 candidates.
- **`_wlin`** (`baselines2.py:202–326`). The model, prior centre and phase 1 are what I wrote in section 4.
- **Matched-schedule arms.** The simulate-or-ask rule is the one of `sim_design_composite_v2`. They use 37.5–45.4 simulations (ours 28.0), 13–14 before the first comparison. One confound: the scale prior is set once from the first 2(d + 1) simulations (`baselines.py:719`), so its centre differs from the up-front arm's (development task: 26.6 against 16.8).
- **`_simsfirst`.** N_def Sobol simulations first, none later, in all 960 runs.
- **Schedule fix.** Comparisons asked: 100 in every run except task 4 (0, logged). Early simulations where the front was too small: mean 6.4 on RE33 (max 36), 3.3 on RE35. The arm now also carries `unstick`, so it differs from the main arm by timing and by picker; its R100 is 0.03 s lower than the main arm's (7 of 7 non-zero problems, p = 0.016), i.e. nothing.

## R2.2 The runs "stuck at the proxy's optimum"

**It is not a coding bug, and it is not confined to `_wlin` and `_lin_sched`.** It is under-exploration of the residual engine as adapted: the proxy term enters the latent as a point estimate with no posterior variance, and the plausible set at β = 1 then excludes everything the proxy ranks lower. It happens in every residual-engine arm, including round-1 `_lin`, 2–7 times as often as in ours.

Evidence:
- **Code.** `ScaledProxyPairModel` / `WeightedProxyPairModel` put c·p(ĥ(x)) into the prior mean (`baselines.py:576`, `baselines2.py:214`). The covariance that `plan()` uses (`v2.py:233`) is that of the residual GP alone. In ours the corresponding part (g) is a GP component with its own variance. The cited method integrates hyperparameters by NUTS and adds the low-fidelity predictive variance, so the cited method does not have this property; our adaptation does.
- **Development logs** (`d1_stuck_dev.py`). In both stuck runs the recommendation sits at x₁ = 0 while x* has x₁ = 0.28; the residual's lengthscale on x₁ is 1.3–1.8 (flat); the posterior sd of plausible differences is 0.2–0.3; the last 50 duels are between designs 0.07–0.12 apart; answers are coin flips. The model is confident and wrong, and never asks the pair that would correct it.
- **Interventions** (`d2_stuck_interventions.py`; my base runs reproduce the author's logs). `cvar` adds the Laplace variance of the fitted log scale or log weights to the covariance used by the plausible set and the pair rule.

| development run | registered | β = 2 | `cvar` | prior-variance version |
| --- | --- | --- | --- | --- |
| `_lin_sched` seed 2 (stuck) | 1.98 | 0.01 | 0.57 | 0.12 |
| `_wlin` seed 2 (stuck) | 6.08 | 0.38 | 0.25 | 6.82 |
| `_lin_sched` seed 0 (stuck to 60) | 0.44 | 6.16 | 0.05 | – |

  With `cvar` on all three seeds: `_lin_sched` 0.24 mean R100 (registered 0.84), `_wlin` 0.16 (2.25), `_wlin_sched` 0.03 (0.43), `_lin` 0.14 (0.06, and slower early: AUC 1.49 against 0.85). No stuck run in 12. β = 2 is not a fix (one run released, one ruined). Three seeds, one task: this identifies the mechanism, it does not tune a replacement.
- **Frozen tasks.** "Stuck" = R100 ≥ 1 s, regret within 0.25 s of R100 at every checkpoint from 60, recommendation moved < 0.05 from 60 to 100 (`a1_round2.py`).

| arm | stuck / 480 | R100 ≥ 3 s | by problem (RE37, RE21, RE35, RE61, RE33, RE41, RE34, RE42) | added to mean R100 |
| --- | --- | --- | --- | --- |
| `ours_v2_beta1` | 9 | 2 | 1, 0, 0, 0, 0, 1, 3, 4 | +0.02 |
| `pbo_v2_beta1` | 6 | 0 | 0, 1, 0, 0, 1, 0, 0, 4 | +0.02 |
| `_trueg` | 19 | 3 | 0, 1, 3, 1, 1, 8, 1, 4 | +0.05 |
| `_trueg_sched` | 36 | 13 | 1, 0, 0, 6, 6, 8, 2, 13 | +0.14 |
| `_lin` (round 1) | 47 | 6 | 1, 0, 4, 13, 7, 2, 11, 9 | +0.14 |
| `_lin_sched` | 60 | 17 | 1, 2, 5, 13, 13, 8, 7, 11 | +0.20 |
| `_wlin` | 39 | 15 | 2, 0, 0, 9, 10, 3, 8, 7 | +0.14 |
| `_wlin_sched` | 63 | 36 | 1, 0, 2, 10, 19, 4, 10, 17 | +0.53 |
| `bope_then_refine` | 14 | 8 | 0, 0, 3, 3, 5, 0, 0, 3 | +0.05 |
| `mobo_pick_refine` | 10 | 1 | – | +0.02 |

  Per task: `_wlin` has 0–5 of 20 (most on tasks 10, 13, 18); `_lin_sched` 0–8 (tasks 10, 13, 18, 16); `_wlin_sched` 0–11 (task 12: 11). Stuck runs end 0.25 from x* in a coordinate that a depends on (others: 0.06), with more coordinates on the cube boundary (0.5 against 0.3) (`d3_stuck_frozen.py`). They are not specifically at the proxy's optimum: every run's recommendation, stuck or not, is above the 99th percentile of the linear proxy.
- **Usable as baselines?** Yes, with the cost stated. The arms are not broken; about 8–13 % of their runs stop exploring, which adds 0.14–0.20 s to mean R100 (0.53 for `_wlin_sched`). That is the size of ours' whole R100 margin over these arms (R2.5). Direction: favours ours at R100; it does not affect R20, where these arms lead.
- **Fix.** Carry the scale variance (`cvar` in `d2_stuck_interventions.py`, about 15 lines), fixed by a stated rule and rerun for `_lin`, `_wlin` and the matched-schedule arms.

## R2.3 My round-1 advice on the challenger pair was wrong at 100 comparisons

- In issue 5 I recommended challenger-against-incumbent from ten development seeds. On the frozen tasks (`random_then_pick_chal` against `random_then_pick`, same candidate sets, floors equal in all 480 runs): at 20 comparisons it is closer to the floor (1.04 s above against 2.44), but at 100 it is **worse on 8 of 8 problems** (+0.34 s, p = 0.0078), 0.54 s above the floor against 0.16, with 81 runs more than 1 s above the floor against 28.
- So the statement in notes/21 R2.1 that the challenger rule "tests the most optimistic candidate every round by construction" and therefore cannot strand a candidate is false in practice (`baselines.py:143–146`): with β = 1 the optimistic challenger is soon the runner-up.
- Consequences: `bope_then_pick_k30` uses this rule and has 47 of 480 runs more than 1 s above its floor (round-1 k = 10 with the old rule: 10). That costs it about 0.2 s of a 2.1 s deficit; no conclusion moves. `mobo_pick_refine` uses it only for 20 pick duels and then refines; unaffected. Direction: against the baseline, small.

## R2.4 Parity, tuning, unchanged code, integrity

- **Comparisons asked.** Exactly 100 in every run of every round-2 arm, except `mobo_then_pick_sched` on task 4 (0, by design). `counts` equal the number of logged queries everywhere.
- **Simulations** (mean; before the first comparison): ours 28.0; 12.3. `mobo_pick_refine`, `_wlin`, `_simsfirst`, R1: 62.3; 62.3. `bope_then_refine`, `k30`: 62.3; 12.3. Matched-schedule arms: 37.5–45.4; 13–14.
- **Tuning tries.** Ours 5 (β 3, action rule 2); no baseline setting more than 2. It matters for one conclusion only: β = 1 was chosen for ours and `pbo_v2`, and the residual engine inherits it with no try of its own, although its exploration behaves differently (R2.2). Any claim that ours ends better than proxy-plus-residual rests on that. It does not matter for `mobo_pick_refine` (after 20 duels it *is* `pbo_v2_beta1`, for which β = 1 was the best value in notes/15) or for the frozen-set arms.
- **Existing methods unchanged.** `diff -r` against the reviewed suite snapshot: two new modules, appended registry lines, the test exclusion. Reruns from the round-2 copy of three logged development-task runs of the reviewed snapshot (`ours_v2_beta1` seed 0, `pbo_v2_beta1` seed 1, `sim_design_composite_v2_beta1` seed 2; budget 60) are identical in every query and checkpoint (`v1_rerun_logged.py`). Full suite in my copy: 122 passed. Round-1 names keep round-1 behaviour except `mobo_then_pick_sched`, which is deliberately different under the same name: keep the two result directories apart.
- **Integrity.** 5,280 logs, every cell seeds 0–19, one code hash, 0 `.failed`, 0 `.tmp`, no `FAILED` or `Killed` line. No regret below a candidate floor. 21 runs with a negative regret, all RE35 (cached optimum). No fit or acquisition failure flagged.
- **Predictions.** notes/21 was last saved at 17:17:25; the node jobs started at 17:17:49; the first log is from 17:18:39. Code last changed 17:09:38 and its test run finished 17:17:07. The predictions precede the runs. Unlike round 1 they have margins, the problem as unit, and can fail both ways (three did). Q5 and Q10 are floor statements.

## R2.5 Results (ours = `ours_v2_beta1`, same tasks and seeds; negative = ours better)

Levels, mean over 24 tasks (R20 / R100 / AUC): ours 4.28 / 0.48 / 1.69; `pbo_v2_beta1` 4.51 / 0.43 / 1.72; `mobo_pick_refine` 6.18 / 0.54 / 2.22; `bope_then_refine` 11.46 / 0.62 / 2.92; `bope_then_pick_k30` 11.46 / 2.83 / 5.90; `_lin` 3.11 / 0.66 / 1.58; `_wlin` 3.63 / 0.73 / 1.74; `_trueg` 2.37 / 0.50 / 1.24; `_simsfirst` (ours) 4.34 / 0.47 / 1.71.

| ours − … | metric | RE37 | RE21 | RE35 | RE61 | RE33 | RE41 | RE34 | RE42 | mean | ours better / worse | p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `mobo_pick_refine` | R100 | +0.01 | +0.11 | +0.08 | −0.07 | −0.20 | −0.04 | +0.05 | −0.20 | −0.03 | 4 / 4 | 0.74 |
| | AUC | −0.42 | +0.01 | −0.05 | −0.06 | −2.18 | +0.46 | −0.58 | −0.84 | −0.46 | 6 / 2 | 0.11 |
| | R20 | −1.53 | −0.81 | −0.57 | −0.55 | −6.85 | +1.77 | −0.21 | −4.21 | −1.62 | 7 / 1 | 0.11 |
| `bope_then_refine` | R100 | −0.08 | +0.01 | +0.04 | −0.34 | −0.48 | −0.05 | −0.13 | −0.03 | −0.13 | 6 / 2 | 0.055 |
| | AUC | −1.58 | −1.75 | −1.17 | −1.78 | −2.27 | −0.58 | −1.28 | −0.34 | −1.34 | 8 / 0 | 0.0078 |
| | R20 | −5.72 | −8.13 | −7.12 | −6.92 | −6.55 | −2.51 | −7.15 | −11.23 | −6.92 | 8 / 0 | 0.0078 |
| `bope_then_pick_k30` | R100 | −1.99 | −0.67 | −3.31 | −1.28 | −2.45 | −2.54 | −1.42 | −3.35 | −2.13 | 8 / 0 | 0.0078 |
| `_lin` | R100 | −0.17 | −0.04 | −0.03 | −0.71 | −0.39 | +0.10 | −0.25 | +0.05 | −0.18 | 6 / 2 | 0.15 |
| | AUC | −0.68 | +0.25 | +0.43 | −0.55 | −0.69 | +0.46 | +0.18 | +0.99 | +0.05 | 3 / 5 | 1.00 |
| | R20 | +0.21 | +0.96 | +1.33 | −0.43 | −0.92 | +1.63 | +2.21 | +3.01 | +1.00 | 2 / 6 | 0.078 |
| `_wlin` | R100 | −0.16 | −0.06 | +0.05 | −0.53 | −0.67 | +0.11 | −0.40 | −0.21 | −0.23 | 6 / 2 | 0.055 |
| | AUC | −0.68 | +0.13 | +0.51 | −0.35 | −0.83 | +0.16 | +0.11 | +0.39 | −0.07 | 3 / 5 | 0.95 |
| | R20 | −1.42 | +0.54 | +1.36 | −0.38 | −0.83 | +0.35 | +2.34 | +2.14 | +0.51 | 3 / 5 | 0.46 |
| `_trueg` | R100 | −0.08 | −0.19 | +0.10 | −0.20 | −0.18 | +0.15 | +0.06 | +0.08 | −0.03 | 4 / 4 | 0.46 |
| | AUC | +0.04 | −0.02 | +0.47 | −0.03 | −0.16 | +0.76 | +0.47 | +1.22 | +0.34 | 3 / 5 | 0.15 |
| | R20 | +1.32 | +0.07 | +1.45 | +0.20 | +0.32 | +2.72 | +2.72 | +3.94 | +1.59 | 0 / 8 | 0.0078 |

**Holm.** With 8 problems the smallest possible p is 0.0078. Within one metric over these six comparisons, it survives as 0.047: ours over `k30` (all three metrics), ours over `bope_then_refine` on AUC and R20, and **`_trueg` over ours at R20**. Over all 18 tests nothing is below 0.14. Everything else is not established in either direction.

What the table says:
- **At 100 comparisons nothing separates ours from `mobo_pick_refine` (|D_p| ≤ 0.20 on all 8) or from `_trueg`.** `bope_then_refine` is within 0.3 s on 6 problems and 0.34–0.48 s behind on RE61 and RE33. `_lin` and `_wlin` are nominally 0.2 s behind, which is the size of their stuck-run excess (R2.2); without a fixed residual engine this is a tie, not a win.
- **On AUC ours leads the two refine variants** by their first-stage cost: all 8 problems against `bope_then_refine` (−1.34); 6 of 8 against `mobo_pick_refine` (−0.46, driven by RE33 −2.18; RE41 goes the other way).
- **Proxy-plus-residual is not behind ours on AUC and is ahead at 20 comparisons**: `_trueg` on 8 of 8 problems (1.59 s), `_lin` on 6 of 8 (1.00 s; behind on RE61 and RE33).
- `mobo_pick_refine` against `pbo_v2_beta1`: R100 +0.08 (worse on 7 of 8, p = 0.11), AUC +0.40 (worse on 5 of 8). The multi-objective stage buys nothing over preference-only BO on these tasks.

**Is the early lead of proxy-plus-residual the simulations up front, or the proxy? The proxy.**
- Up-front simulations do not make ours faster: `_simsfirst` − ours at R20 is +0.24 (worse on 6 of 8, p = 0.31), AUC +0.08. Same for `sim_design_composite`: +0.05 at R20.
- Taking the up-front simulations away from the baseline does not remove its lead: `_trueg_sched` − `_trueg` is −0.22 at R20 and −0.02 on AUC. `_trueg_sched` − ours at R20: −1.81 (7 of 8, p = 0.016). `_lin_sched` − ours: −1.29 (6 of 8, p = 0.078).
- With simulations equalised the other way: `_trueg` − `_simsfirst` at R20 −1.83 (8 of 8, p = 0.0078); `_lin` − `_simsfirst` −1.24 (7 of 8, p = 0.039).
- The lead is on RE35, RE41, RE34 and RE42 (1.0–4.4 s at 20 comparisons). On RE37, RE61 and RE33 a guessed proxy gives none.

**Predictions of notes/21 R2.6** (`a2_predictions.py`):

| | verdict | numbers |
| --- | --- | --- |
| Q1 R100 tie with `mobo_pick_refine` | **holds** | \|D_p\| < 0.3 on 8 of 8 |
| Q2 ours ≥ 0.5 s better on AUC on ≥ 6 | **fails** | 3 of 8 (RE33, RE34, RE42); the lead exists but is smaller than predicted |
| Q3 front start costs AUC against `pbo_v2` on ≥ 5 | holds, barely | 5 of 8 |
| Q4 `bope_then_refine`: R100 tie; AUC ours ≥ 0.5 better on ≥ 6 | **both hold** | R100 within 0.3 on 6 of 8 (the other two favour ours); AUC 7 of 8 |
| Q5 ours ≥ 0.3 better than `k30` on ≥ 5 | holds | 8 of 8; floor statement |
| Q6 simulating first gives ours no systematic R20 gain | holds, barely | \|D_p\| < 0.5 on 5 of 8; better by ≥ 0.5 on 1 (RE42), worse on 2 |
| Q7 `_trueg` ≥ 0.5 better at R20 on ≥ 5; `_trueg_sched` within 0.3 on AUC on ≥ 6 | **both hold** | 5 of 8; 7 of 8 |
| Q8 `_lin_sched` worse than `_lin` on AUC by ≥ 0.3 on ≥ 5 | **fails** | 0 of 8 (mean −0.06) |
| Q9 `_wlin` beats `_lin` on the badly guessed tasks (my expectation) | **fails**, as the author expected | 0 of 8 tasks; AUC +0.03 to +0.88 worse on 6. His "≥ 5 % of runs above 3 s" is not met (15 of 480 = 3.1 %; `_lin` 6, ours 2) |
| Q10 challenger R1 on its floor by 20, and within 0.2 s of round 1 at 100 | **fails, both parts** | 0 of 24 tasks; 8 of 24 (R2.3) |

## R2.6 What the paper can and cannot say after round 2

- Can say: frozen-set forms of the standard workflows are bound by their candidate set; given a refinement stage they reach ours' final regret; ours gets there with fewer comparisons than the two refine workflows (established against `bope_then_refine`, 8 of 8 problems; 6 of 8 and not significant against `mobo_pick_refine`).
- Cannot say: that ours beats proxy-plus-residual. At 100 it is a tie once the residual engine's under-exploration is accounted for; on AUC it is a tie; at 20 comparisons a given proxy is ahead, with a guessed linear one on half the problems, and that is the proxy model, not its simulation timing.
- Not done: no rerun of the residual arms with the variance fix on frozen tasks (not mine to run); the fix was tried on three development seeds per arm. The stuck criterion is mine and post hoc; its thresholds were not varied.

---

# Round 3 — review of `bope_then_refine_knownS` (snapshot `v2_584c521_baselines3`, hash `a7c52214b133bf5b`) (2026-11-30, 19:45)

Scope: `methods/baselines3.py` and the port into `v5_R3`; notes/21 R3.1–R3.7; DEV_LEDGER entries 12–22; the 230 logs of `v5_K6_baselines/` (sanity only). My runs: lifted RE37 only, in a copy (`code/review_checks_baselines/round3/code_copy/`, same hash), at most two processes. **Isolation:** the fairness verdict below was written before I opened any held-out result of ours. I read only the development logs of `ours_v3_knownS` in `v5_R3_dev` (lifted RE37), which the baselines agent also used. Scripts and outputs: `code/review_checks_baselines/round3/`.

## R3.0 Verdict

**Fair, with one caveat stated below.** `bope_then_refine_knownS` is a competent representative of "simulator + outcome comparisons for g + known S for the residual".

- **Knobs that are the same as `ours_v3_knownS`:**
  - v3 continuous search: per-round maximiser, 16 optimistic challengers, the pool, and the optimiser limits from the same `MethodConfig` defaults (`n_cand` 256, `n_local` 64, `chal_raw` 256, `opt_restarts` 8, `opt_maxiter` 100).
  - Max-variance pair in the plausible set, β = 1, outcome-model slack `uh2` in the plausible set.
  - The same continuous recommendation (`V2Engine.checkpoint`, `rec_raw` 1024, 6 restarts).
  - Residual lengthscale prior located at `ls_prior_loc(|S|)`, as ours' a-part on S; the same amplitude prior.
  - S passed by the same `ka_known_S` flag.
  - 152 simulations at d = 50; ours also ends at 152.
- **Knobs that differ, each checked:**
  - *Simulation timing.* All 152 simulations come before the first design comparison; ours runs 102 first and paces the rest at plausible designs. I ran a paced variant (ours' rule: one simulation per two design duels at the plausible design with the largest outcome-model variance, same cap) on lifted RE37 d = 50, seeds 0–2 (`v1_paced.py`). It gave 0.23, 1.15, 0.23 against the frozen arm's 0.08, 1.35, 0.38. No handicap. Fitted outcome models are accurate in K6 too (RMSE of ĥ 0.005–0.02).
  - *Outcome comparisons.* 20 versus ours' adaptive 8–11 on the development task. Not a handicap at that task.
  - *Point-estimate scale.* The round-2 "confident wrong proxy" lock-in does not reappear as a trace defect: top-pair share 0.10–0.30, plausible set 6–13 % of candidates, and T1–T4 pass in all 230 K6 runs. The baseline does plateau, which I attribute to the frozen ĝ (next bullet).
  - *Residual on x_S only.* Proxy error outside S cannot be corrected. I ran a variant whose residual is pbo_v3_knownS's additive kernel k_all(x) + ρ·k_S(x_S), so it can correct the proxy anywhere (`v2_additive.py`). On the plateau seed (seed 1) it ends at 1.19 s with the same g∘h part (0.95 against 0.93). One seed; seed 2 had not finished when this was written. Not a handicap shown.
- **The caveat: frozen ĝ after 20 outcome comparisons.** This is the arm's real limit, and it is a property of the approach ("learn g first and separately"), not of the code. In K6 the final g∘h part equals the g∘h part already present at comparison 20, and design duels never revise ĝ. Examples: RE42 d = 50 (g = target-then-min) 2.1–4.2 s at both 20 and 100 in the seeds I read; median g∘h part 3.18 s. Whether 20 is "reasonable" depends on g: it is generous on RE37 (ours uses 8–11) and probably too few for target-then-min. **Fix if a referee asks:** a sensitivity arm with 40 outcome comparisons on the RE42 and RE41 cells (90 runs). This would favour the baseline, if anything.

## R3.1 Repair and acceptance test

- **Criteria came before the runs, by file times.** `dev3/acceptance.py` and its calibration output are dated 18:03:19. The four validation logs are dated 18:12–18:23. The script is unmodified since. The ledger's clock labels for entries 16–17 (18:55, 19:17) are inconsistent with those file times; the files, not the labels, carry the evidence.
- **All four runs pass all six criteria** (my rerun of the script agrees).
- **The test is meaningful for the defect it was written for**, the decided-pair loop of the marginalised model (T1–T4). The recorded-duel regression test reproduces that defect on real data and shows the point-estimate model avoids it.
- **It is blind to the round-2 failure mode.** A run locked at the proxy's optimum passes T3 (small plausible set), T5 (flat) and T6 (a part small). So "passes" does not mean "cannot lock in". The K6 trace statistics above, rather than the acceptance test, are the evidence on that.
- After K6 was launched, `residual_two_phase_lin_knownS` and `_trueg_knownS` were validated with the same script, unchanged code, 8 of 8 PASS (ledger 21–22), and K7 was queued.

## R3.2 Port

- `diff -r` against `v5_R3`: no v5 method file differs. The differences are added baseline modules and tests, the registry block, the test exclusion, and the data caches, which have one added key each with every common entry identical.
- My copy's hash is `a7c52214b133bf5b`.
- The validated hash `d02af…` differs from the frozen one by the `mobo_pick_refine` checkpoint line, which `PBopeRefine` does not reach.
- `ours_v3_knownS` (native) and `pbo_v3_knownS` (native, d = 20) reproduce per the agent's `verify_unchanged3.out`. I did not rerun them myself.

## R3.3 Excluded arms

Excluding `_trueg_knownS` and `_lin_knownS` would have left a gap a referee would notice. Proxy-plus-residual was the family closest to ours in round 2, and `_trueg` is the "knowing g is worth this" ceiling.

This is now being closed: both arms are validated, and K7 has 460 runs queued with the same cells and seeds. The cheapest addition beyond that is my stuck criterion, reported per run in K7, because the acceptance test cannot see lock-in.

The `_v3` no-S references stay excluded. They are not needed for the known-S question.

## R3.4 K6 sanity (logs only; no comparison with any other method; `s1_k6_sanity.py`)

- **Completeness and integrity.** 230 of 230 logs, every cell seeds 0–9, one hash, 0 `.failed`, 0 `.tmp`, no FAILED/Killed lines. Checkpoints 10–100; N_O / N_D = 20 / 80 everywhere; S = {0, 1, 2}. 3 negative regrets, all RE35 (cached optimum). No fit or acquisition failures.
- **Simulations.** N_def in every run (152 / 92 / 72 / 58–66 by d), all before the first design duel, none after.
- **Decided-pair traces.** None. The top pair is at most 0.60 of the last 30 duels and the mean is 0.09–0.30. T1–T4 pass in 230 of 230.
- **T5 and T6.** T5 fails in 4 runs and T6 in 5, the latter all native cells where the method traded the a-part for the g∘h part. Neither is a trace defect.
- **Plateaus.** My round-2 criterion (≥ 1 s, flat, recommendation moved < 0.05 from 60 to 100) flags 50 of 230 runs, concentrated on RE42 and RE41. These are frozen-ĝ plateaus: the g∘h part is set by comparison 20. They are not the lock-in that the variants above could release.
