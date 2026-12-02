# DEV_LEDGER — method v3 development (append-only)

Rules: entries are appended, never edited or deleted; corrections are new entries. Every development run or batch gets an
entry BEFORE it starts and a result entry AFTER it ends (also when it crashed, was stopped, or looked bad).

## Entry 0 — 2026-11-30 15:31:36 — acknowledgement of the binding rules

I acknowledge the coordinator's rules 1–7:
1. this ledger is append-only; an entry precedes every development run/batch and a result entry follows it; every log in
   results_v5/ is traceable to an entry; every variant here appears in the final report.
2. development only on RE37 (native and lifted); NO method is run on RE33, RE41, RE34, RE35, RE42, RE61 (any form) or on
   the non-RE37 breadth tasks — not for smoke tests or timing (timing uses lifted RE37 at the same d). On held-out tasks
   only method-free task properties are computed, and the task-selection rule is written (notes/26) before computing them.
3. at most THREE design rounds; expectations and the action per outcome are stated at the start of each round; if after
   round three ours_v3 does not beat pbo_v3 at d = 50 on the development task by the pre-stated margin, I stop and report
   the negative result.
4. every free setting is tabulated in notes/26 (name, value, how chosen, on which runs); settings chosen from development
   results are marked "selected on dev"; any knob tried for ours_v3 is tried equally often for pbo_v3 / sim_design_v3.
5. the development result is selected, not evidence; it is quoted only as "development".
6. at the end: code hash of code_v5, frozen held-out task list, primary test, predictions and refutation criteria go to
   notes/26; code_v5 is not changed afterwards.
7. the report states the number of variants, of development runs, total compute and the spread across variants.

## Entry 1 (reconstructed) — state before this ledger existed

Reconstructed at 15:31 from my own session; **no method had been run by me on any task at this point.**
What was done (all method-free or log-only):
- code_v5 = copy of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (package unchanged so far; code hash
  584c521550c7dbea = the v2 snapshot's hash if the package is unchanged). Its data/ caches (optima, refs, task stats, outcome ranges)
  were merged with those of v2_584c521_suite (cache entries only; 146 -> 307 optima).
- code_v5/scripts/screen_v5.py: copy of suite/screen.py pointed at code_v5, plus the cube-centre regret column.
- results_v5/screening/rows_dev_RE37_L50.json: method-free screening of the DEVELOPMENT task at d = 50
  (RE37, chebyshev, bump[0,1,2], lift 50): matched lambda = 3.12 (cost 10.0 s, corner 16.3 s, centre 13.1 s, sd(U)/s 14.8;
  "min cost over near-maximisers" 1.73 s < 3 s — recorded, the development task was prescribed). 34 s.
- analysis_v5/d1_decomp.py (+ .out): regret decomposition, query counts and location of queries from EXISTING logs
  (suite_lift RE37 native/L10/L20; v2_E2_dim_NS0 RE37 L20/L50 and RE33 L50; v2_E5_da1 RE37 L50). Log reading only.
  Note: this read existing v2 logs of one held-out problem (RE33 lifted, E2) because the brief asked me to verify the
  diagnosis on those logs; I ran nothing on it. I have not opened the suite_lift RE41 logs.
- analysis_v5/d2_model.py (+ d2_L20.out, d2_L50.out): rebuilds ours_v2_beta1's final model from existing RE37 logs
  (5 seeds each: suite_lift RE37 L20, E2 RE37 L50) and re-optimises its posterior mean / its g-part / true-g-with-h-hat.
  No query to the simulated human, no method run. About 6 process-minutes; counted as diagnosis, not as development runs.
- a log-only look at ours_v2_beta1 round records (u_O, u_D, plausible-set sizes, fitted lengthscales) on RE37 native/L20/L50.
Design decisions taken so far rest on these RE37 diagnostics only; they are written up in notes/26 before any run.

## Entry 2 — 2026-11-30 15:35:50 — BEFORE: functional debugging + v2-identity check (not a design round)
Code hash 0bd649727a0cbe74 (v3 engine, bope_then_pick, regret-decomposition logging added; notes/26 sections 0–3 written before this).
Runs, all RE37 native d = 4 (bump 0–2, lambda 3.93), seed 0, to results_v5/debug/:
- ours_v3, sim_design_composite_v3, pbo_v3, ours_v3_costaware, ours_v3_O30 (n/a at budget 20: uses min), budget 20, checkpoints every 10
- bope_then_pick budget 12
- identity check: pbo_v2_beta1 and ours_v2_beta1 at budget 100 (checkpoint every 10), to be compared with the existing
  suite_lift logs of the same task/seed (expected: identical regret at every checkpoint), and pbo_v3_pool (expected = pbo_v2_beta1).
Purpose: does the code run, schema, timing. No setting will be chosen from these.

## Entry 3 — 2026-11-30 15:37:12 — AFTER entry 2 (debugging / identity check)
All 7 runs finished, none failed (bope_then_pick not yet run; it is in entry 4). Wall: ours_v3 15.7 s, sim_design_v3 13.2 s,
pbo_v3 5.5 s, costaware 11.1 s (budget 20); pbo_v2_beta1 15.0 s, pbo_v3_pool 15.2 s, ours_v2_beta1 53.7 s (budget 100).
- Identity: pbo_v2_beta1 and ours_v2_beta1 run from code_v5 reproduce the existing suite_lift logs (same task, seed 0)
  at every checkpoint and in the action sequence (final regret 0.057 s and 0.780 s); pbo_v3_pool == pbo_v2_beta1 exactly.
- Budget-20 behaviour, single seed, not a result: ours_v3 asked 10 O (cap = 10 at budget 20; u_O went 2.83 -> 1.35, target
  1 not reached), then 10 D: regret 5.91 s @10 (= g∘h −2.17 + a 8.08) and 3.99 @20; sim_design_v3 6.95 @20; pbo_v3
  11.18 @20; ours_v3_costaware 7.23 @20 (2 O). Nothing was chosen from these.

## Entry 4 — 2026-11-30 15:37:12 — BEFORE: DESIGN ROUND 1 (the design of notes/26 section 2, settings of section 3, unchanged)
Code hash 0bd649727a0cbe74. Variant names: ours_v3, sim_design_composite_v3, pbo_v3 (first variants; nothing to diff against).
Cells: RE37 bump[0,1,2] lifted d = 20 (lambda 3.14) seeds 0,1,2; lifted d = 50 (lambda 3.12) seeds 0,1. Budget 100,
checkpoints every 10. 15 runs, 3 processes, to results_v5/dev_r1/. Plus one debug run of bope_then_pick (RE37 native,
budget 12, seed 0, results_v5/debug/) to check that the control runs.
Expectation (notes/26 0.3): ours_v3 g∘h part <= 1 s at both d; N_O between 10 and 50; ours_v3 below pbo_v3 at d = 50.
If it holds: no change, final batch adds seeds and d = 4. If N_O hits the cap (50) with u_O above target or g∘h part > 1 s:
round 2 changes the outcome-duel rule only. If the a part > 2 s: round 2 changes the stage-2 rule only.

## Entry 5 — 2026-11-30 15:56:21 — AFTER entry 4 (design round 1); wall 15:37:12 -> ~15:57, 3 processes, ~40 process-minutes
All 15 runs + the bope_then_pick debug run finished; 0 failures (r1.err empty). Regret at 100 comparisons in s = g∘h part + a part:
- d = 20 (seeds 0,1,2): ours_v3 0.69 ± 0.07 = 0.49 + 0.21, N_O 11.0 (9, 10, 14) [0.63 0.61 0.84];
  sim_design_composite_v3 1.04 ± 0.24 = 0.66 + 0.38 [0.59 1.09 1.44]; pbo_v3 2.41 ± 0.17 = 2.27 + 0.13 [2.68 2.10 2.44].
  Paired pbo_v3 − ours_v3 = +1.71 ± 0.17 (3/3); sim_design_v3 − ours_v3 = +0.35 ± 0.20 (2/3).
- d = 50 (seeds 0,1): ours_v3 4.58 ± 3.17 = 1.49 + 3.09, N_O 8.5 (9, 8) [7.75 1.41];
  sim_design_composite_v3 1.65 ± 0.68 = 1.29 + 0.37 [2.33 0.98]; pbo_v3 3.81 ± 0.87 = 3.46 + 0.35 [2.94 4.68].
  Paired pbo_v3 − ours_v3 = −0.77 ± 4.04 (1/2); sim_design_v3 − ours_v3 = −2.93 ± 2.49 (0/2).
- Wall per run (median): d = 20: ours_v3 230 s, sim_design_v3 242 s, pbo_v3 27 s; d = 50: 263 s, 282 s, 28 s.
- bope_then_pick debug (native, budget 12): ran (6 O + 6 D, 16 candidates); not a result.
Reading against the pre-stated expectation: (a) g∘h part <= 1 s: holds at d = 20 (0.49), FAILS at d = 50 (1.49);
(b) N_O in [10, 50]: stage 1 ended after 8–14 outcome duels (target u_O <= 1 reached almost immediately), below the
expected range at d = 50; at the end of stage 1 the g∘h part was −0.4…−0.2 s at d = 20 but 2.06 and 0.13 s at d = 50, i.e.
the stage-1 stop fired before g∘h was resolved in one of two d = 50 runs; the stage-2 confound check never fired (0 later
outcome duels in 5 runs: sd_a of the chosen pair always exceeds sd_g); (c) ours_v3 below pbo_v3 at d = 50: NOT shown
(1 of 2 seeds; seed 0 has an a-part of 5.83 s — the fitted a-lengthscales missed coordinate 1).
Both pre-stated triggers fired at d = 50 (g∘h part > 1 s; a part > 2 s), on TWO seeds with a spread of 6 s. One change per
round was pre-stated; the g∘h trigger is listed first and is the one the diagnosis is about, so round 2 changes the
outcome-duel rule only. The a-part trigger rests on a single run and is first checked with more seeds of the SAME variant.

## Entry 6 — 2026-11-30 15:56:21 — BEFORE: DESIGN ROUND 2 (outcome-duel rule only) + more seeds of the round-1 variants
Code hash 0bd649727a0cbe74 (unchanged since entry 4).
(i) More seeds of the unchanged round-1 variants (not a new variant): ours_v3, sim_design_composite_v3, pbo_v3 at d = 50,
    seeds 2,3,4 -> results_v5/dev_r1/ (9 runs).
(ii) Round-2 variant: **ours_v3_O30** = ours_v3 with the stage-1 stopping rule and the stage-2 confound check replaced by
    "exactly 30 outcome duels first (same pair rule on the measured part's plausible set), then design duels only".
    It was registered before round 1 as the fixed-share control; nothing else differs. d = 50 seeds 0–4, d = 20 seeds 0,1,2
    -> results_v5/dev_r2/ (8 runs). Why: in round 1 the adaptive stop ended stage 1 after 8–14 duels and left g∘h
    unresolved at d = 50 in one of two runs; a fixed share is the simplest rule that cannot stop early.
    The baselines have no outcome-duel rule, so there is no matching knob to try for pbo_v3 / sim_design_composite_v3.
Expectation: with 30 outcome duels the g∘h part at the end of stage 1 is <= 0.5 s at both d and the final g∘h part <= 1 s;
the a part may be worse than staged's because 20 fewer design duels are left.
Decision rule (fixed now): the fixed share REPLACES the staged rule in ours_v3 iff its mean regret at 100 comparisons is
lower than staged's at d = 50 on seeds 0–4 AND not higher by more than one SE of the paired difference at d = 20 on seeds
0–2. Otherwise staged stays and O30 remains an ablation. In either case the a part at d = 50 over 5 seeds decides whether
round 3 touches stage 2: if ours_v3's (chosen rule's) mean a part at d = 50 is > 2 s while sim_design_v3's is < 1 s, round 3
tries one stage-2 change; if not, there is no round 3.

## Entry 7 — 2026-11-30 16:26:59 — AFTER entry 6 (round 2 + more seeds); wall 15:56:21 -> ~16:24, 3 processes, ~68 process-minutes
All 17 runs finished, 0 failures (r2.err empty). Regret at 100 comparisons, s, = g∘h part + a part:
- d = 50, seeds 0–4: ours_v3 (staged) 3.69 ± 1.08 = 2.14 + 1.55, N_O 9.2 [7.75 1.41 3.36 2.47 3.46];
  ours_v3_O30 3.90 ± 0.94 = 2.99 + 0.91, N_O 30 [1.80 7.05 2.25 3.74 4.67];
  sim_design_composite_v3 2.68 ± 0.55 = 2.52 + 0.16 [2.33 0.98 2.33 3.86 3.92];
  pbo_v3 4.21 ± 0.67 = 3.93 + 0.28 [2.94 4.68 6.34 2.60 4.50].
  Paired pbo_v3 − ours_v3 = +0.52 ± 1.46 (4/5 seeds); sim_design_v3 − ours_v3 = −1.01 ± 1.18 (2/5).
- d = 20, seeds 0–2: ours_v3_O30 7.23 ± 4.53 = 1.21 + 6.02 [0.51 5.33 15.85] against ours_v3 0.69 ± 0.07.
- Expectation check for O30: g∘h part at the END of stage 1 (30 outcome duels, read at the 30-comparison checkpoint):
  d = 50: −0.15, −0.10, −0.17, +0.27, −0.01 s; d = 20: −0.16, −0.51, −0.48 s -> HOLDS (BOPE's level).
  Final g∘h part <= 1 s: FAILS — d = 50: 0.35, 5.43, 2.18, 3.22, 3.78 s; d = 20: 0.07, −0.21, 3.77 s. The measured part is
  resolved by the outcome duels and then LOST again once design duels start (the maximiser of the joint posterior mean
  leaves the g∘h optimum). Same pattern in staged ours_v3 at d = 50 (g∘h part at 10 comparisons 2.06, 0.13, −0.21, 0.38,
  0.93 -> final 1.92, 1.06, 2.54, 2.41, 2.78).
- Decision by the rule fixed in entry 6: O30's mean at d = 50 (3.90) is not lower than staged's (3.69), and at d = 20 it is
  far worse -> the staged rule STAYS; ours_v3_O30 remains an ablation.
- Round-3 trigger fixed in entry 6: ours_v3's mean a part at d = 50 is 1.55 s, not > 2 s -> the trigger did NOT fire ->
  **there is no round 3.** (I record that the logs point at a different cause than the trigger anticipated — the g∘h part
  is lost in stage 2 for every simulator method, see notes/26 section 4 — and that I am not acting on it: the action for
  this outcome was fixed in advance as "no round 3".)
- Stop rule (notes/26 0.3): ours_v3 beats pbo_v3 at d = 50 iff paired difference >= 1 s and >= 2 SE over 5 seeds.
  Observed +0.52 ± 1.46 s -> **NOT MET. Development stops here with a negative result at d = 50.**
- Correction to entry 5: the bope_then_pick debug run had 14 candidates (13 simulated designs + its recommendation), not 16.

## Entry 8 — 2026-11-30 16:26:59 — BEFORE: completion batch for the development table (NO new variant, no design round)
Code hash 0bd649727a0cbe74 (unchanged). Unchanged variants, remaining cells of the table promised in notes/26 0.2:
- ours_v3, sim_design_composite_v3, pbo_v3: d = 4 (native, lambda 3.93) seeds 0–4; d = 20 seeds 3,4 -> results_v5/dev_r1/
- "before" arms at d = 50 (not in any existing log for this task): ours_v2_beta1, pbo_v2_beta1 seeds 0–4 -> results_v5/dev_final/
- bope_then_pick at d = 50, seed 0 only (control; also the only timing/memory measurement of a BoTorch-based method at
  d = 50 that I may make) -> results_v5/dev_final/
32 runs, 2 processes (the third process runs the method-free held-out screening, entry 9). Each run is wrapped in
/usr/bin/time to record peak memory (results_v5/dev_final/mem.log). Nothing will be selected from this batch.

## Entry 9 — 2026-11-30 16:26:59 — BEFORE: method-free screening of the held-out cells (no method is run)
Rule: notes/26 section 0.4 (written at 15:40, before this). Script code_v5/scripts/heldout_screen.py ->
results_v5/screening/rows_heldout.json: for RE33, RE41, RE34, RE35, RE42, RE61 the cells native, d = 10, 20, 50; matched
lambda, cost of ignoring a, best corner, cube centre, sd(U)/s, optimum check. Only hidden functions and optimisers of U.

## Entry 10 — 2026-11-30 16:38:04 — AFTER entry 9 (screening) + a log rescoring
- Screening finished: 24 rows (results_v5/screening/rows_heldout.json, heldout.log), no method run. Frozen by
  code_v5/scripts/freeze_v5.py -> results_v5/frozen_heldout.json (rule of notes/26 0.4 applied mechanically).
- BOPE at d = 50 for the development table: the five existing E5 logs (v2_E5_da1, RE37 lifted d = 50, seeds 0–4, budget 150)
  rescored under the development utility (bump 0–2, lambda 3.12) with code_v5/scripts/rescore_bope.py ->
  results_v5/dev_bope_rescored/. Log rescoring only (BOPE's queries do not depend on a); no method run.

## Entry 11 — 2026-11-30 16:38:24 — BEFORE: test suite (pytest), one process
code_v5/pmpbo/tests (existing tests + new test_v3.py). The tests run short method calls on RE37 only (native, budget <= 8;
existing v2 tests use RE37 and synthetic duels) and write no log into results_v5/. test_v3.py exercises ours_v3,
sim_design_composite_v3, pbo_v3, ours_v3_costaware, ours_v3_O30, ours_v3_nosim, ours_v3_pool, pbo_v3_pool at budget 6–8:
functional checks only, no regret is read. Output: results_v5/pytest.log.
(note to entry 11: test_scoring.py contains one METHOD-FREE optimum check on a RE33 task — hidden functions and scipy only, no method.)
(entry 11, first pytest pass at 16:41: 1 failed / 7 passed then stopped (-x): the existing budget-accounting test assumed N_S = 10 + budget/2 for every non-v2 registry method; bope_then_pick simulates only in its BOPE half. Test expectation adjusted for that method and v3 names moved to test_v3.py; package code unchanged. Rerun follows.)
(entry 11 result, 16:51: pytest rerun: 90 passed in 199 s, results_v5/pytest.log.)

## Entry 12 — 2026-11-30 16:51:08 — BEFORE: log-only mechanism analysis (no method run)
analysis_v5/d4_pairs.py (what the design duels of the round-1 runs look like) and d5_stage2.py (rebuild the final model of
the five ours_v3_O30 d = 50 runs from their logs; compare the model's view of the final recommendation, of the stage-1
recommendation and of a hybrid). Purpose: explain why the measured part is lost in stage 2. Nothing is selected from it.

## Entry 13 — 2026-11-30 16:55:27 — AFTER entries 8 and 12; FREEZE
- Completion batch (entry 8): 32 runs finished, 0 failures (final.err empty), wall 16:27 -> 16:52 on 2 processes.
  Final development table (seeds 0–4, regret at 100 comparisons, s = g∘h part + a part; analysis_v5/dev_table_final.out):
  d = 4: ours_v3 0.18 ± 0.04 = 0.12 + 0.07 (N_O 12.0); sim_design_composite_v3 0.18 ± 0.04 = 0.17 + 0.01; pbo_v3 0.21 ± 0.06 = −0.20 + 0.41.
  d = 20: ours_v3 0.87 ± 0.16 = 0.69 + 0.17 (N_O 11.0); sim_design_composite_v3 1.10 ± 0.27 = 0.77 + 0.32; pbo_v3 1.80 ± 0.42 = 1.65 + 0.15.
  d = 50: ours_v3 3.69 ± 1.08 = 2.14 + 1.55 (N_O 9.2); sim_design_composite_v3 2.68 ± 0.55 = 2.52 + 0.16; pbo_v3 4.21 ± 0.67 = 3.93 + 0.28;
          ours_v2_beta1 3.81 ± 0.37 = 3.57 + 0.24 (N_O 4.4); pbo_v2_beta1 4.25 ± 0.33 = 4.06 + 0.19; bope_then_pick seed 0: 5.58 = −0.14 + 5.72 (N_O 50);
          BOPE (rescored E5 logs, at comparison 100): 23.16 ± 4.77 = −0.03 + 23.19.
  Paired pbo_v3 − ours_v3: +0.02 ± 0.08 (d = 4), +0.93 ± 0.49 (d = 20; the 3-seed value of entry 5 was +1.71 ± 0.17), +0.52 ± 1.46 (d = 50).
  Peak memory 0.40–0.63 GB per v2/v3 run, 2.1 GB for bope_then_pick at d = 50 (results_v5/dev_final/mem.log).
- Mechanism analysis (entry 12): analysis_v5/d5_stage2.out — hybrid design (a-coordinates of the recommendation, other 47
  coordinates re-optimised on the model's g-part) has true regret 1.10 s against 3.90 s for the recommendation; the model's
  a-part penalises it by 6.9 latent units although a is identical. Not acted on (no round 3, entry 7).
- Totals: 2 design rounds (of 3 allowed); variants run: ours_v3, sim_design_composite_v3, pbo_v3, ours_v3_O30, plus
  ours_v3_costaware / bope_then_pick in debugging and one bope_then_pick control run; 72 method runs; 161 process-minutes
  inside runs; ~75 min wall.
- Log traceability: results_v5/debug/ <- entries 2, 4 (bope_then_pick b12); dev_r1/ <- entry 4 (d20 s0-2, d50 s0-1),
  entry 6(i) (d50 s2-4), entry 8 (d4 s0-4, d20 s3-4); dev_r2/ <- entry 6(ii); dev_final/ <- entry 8;
  dev_bope_rescored/ <- entry 10 (derived logs); screening/ <- entries 1, 9; tasks/, timing.json, frozen_heldout.json <-
  this entry (generated by code_v5/scripts/make_v5_tasks.py and freeze_v5.py; no method run).
- **FROZEN: code_v5 package hash 0bd649727a0cbe74** (unchanged since entry 4). Held-out list results_v5/frozen_heldout.json
  (23 cells; dimension-test problems RE34, RE35, RE41, RE42, RE61). Primary test, predictions, refutation criteria:
  notes/26 section 0.5 (unchanged since 15:40); post-development expectations recorded separately in section 6.
  Task files results_v5/tasks/{H1_heldout_core,H2_heldout_bope,N1_breadth_noregression}.tasks, 3,080 runs.
  code_v5 will not be changed after this entry. No method has been run on any held-out task.

## Entry 14 — 2026-11-30 16:58:22 — coordinator decision; BEFORE: DESIGN ROUND 3 (third and final), content fixed by the coordinator
The coordinator decided NOT to run the held-out evaluation on the v3 frozen in entry 13 and authorised round 3, with its
two variants fixed by the coordinator from the diagnosis of notes/26 4.3. The freeze of entry 13 ("code_v5 will not be
changed") is therefore lifted by that decision; the hash 0bd649727a0cbe74 remains the round-1/2 code. Round-3 code is
ADDITIVE (new switches, defaults reproduce 0bd6…; checked by tests and by an identity run before the batch).
Variants (exactly these, nothing else changes: stage rule, challengers, simulation schedule, beta, all settings of notes/26 section 3):
- R3-A sparse: SAAS prior on the per-variable lengthscales of the kernel that models the design dependence:
  ours_v3_sparse and sim_design_composite_v3_sparse (a-kernel, all D variables), pbo_v3_sparse (its single design kernel).
  Exact prior, fixed a priori and not tuned = BoTorch 0.18.1's MAP implementation of the SAASBO prior
  (botorch.models.map_saas.add_saas_prior; Eriksson & Jankowiak 2021 defaults): tau / l_i^2 ~ HalfCauchy(1) for every
  variable i, global shrinkage tau ~ HalfCauchy(0.1) inferred jointly by MAP, densities evaluated in the space of
  tau / l^2 and tau (as BoTorch does), bounds l in [0.01, 1e4], tau in [1e-3, 10], start l = 1, tau = 0.1 (second
  optimiser start as before: the default). It REPLACES the dimension-scaled LogNormal lengthscale prior on those
  lengthscales only; amplitude and rho priors, the outcome-kernel lengthscale prior and the optimiser are unchanged.
- R3-B knownS — A DIFFERENT INFORMATION SETTING (the method is told the set S of design coordinates that the unmeasured
  part depends on; assumption A7 of paper/setting_and_identifiability.tex): ours_v3_knownS and
  sim_design_composite_v3_knownS: k_a acts on x_S only (|S| lengthscales, dimension-scaled LogNormal prior with dim = |S|).
  pbo_v3_knownS: additive kernel s2 * [ k_all(x, x') + rho * k_S(x_S, x_S') ] with the same S, same priors as the joint
  kernel (k_all: dim-scaled prior with dim = D; rho ~ LogNormal(0, 1.5)). Preference-only BO cannot use S the way ours
  can: U depends on all variables through g(h(x)), so k_all must still model a D-dimensional function; S only gives it an
  extra low-dimensional component. S = the task's a_coords (here {0, 1, 2}).
Evaluation (fixed by the coordinator): lifted RE37 only, d in {4, 20, 50} (lambda 3.93 / 3.14 / 3.12), budget 100,
checkpoints every 10, seeds 0–9; the six new arms on seeds 0–9 and ours_v3, sim_design_composite_v3, pbo_v3 on seeds 5–9
(seeds 0–4 exist in results_v5/dev_r1). Node job by the manager: results_v5/tasks/R3_dev.tasks ->
/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/. Before it, on the login node: unit tests and one smoke run per new arm
(RE37 native, budget 20, seed 0 -> results_v5/debug_r3/), plus an identity check that ours_v3 / pbo_v3 are unchanged.
Criterion (unchanged): at d = 50, paired pbo − ours >= 1 s and >= 2 SE over the 10 seeds, judged separately for
R3-A (pbo_v3_sparse − ours_v3_sparse) and R3-B (pbo_v3_knownS − ours_v3_knownS). Also reported: ours − sim_design per
variant, and the g∘h / a split at the end of stage 1 and at the end.
My expectations, written before any round-3 run:
- R3-B: ours_v3_knownS at d = 50 about 1 s (g∘h part <= 1 s, a part <= 0.5 s); pbo_v3_knownS close to pbo_v3 (about 4 s);
  criterion MET (I put this at roughly 80 %). d = 4: all arms within 0.2 s of each other.
- R3-A: the MAP SAAS prior switches a off in every variable until the duels show otherwise; ours_v3_sparse's g∘h part at
  d = 50 should fall below 1.5 s, but the three a-variables may be found late or not at all in some seeds (a part of
  several s in those). pbo_v3_sparse: not better than pbo_v3 (U is dense in x). Criterion: about even odds; I would not
  be surprised by a miss caused by the a part. At d = 4 the sparse prior may cost a few tenths of a second.
- Outcome duels (ours − sim_design within each variant): I expect a difference below 0.5 s and below 2 SE at d = 50 in
  both variants, i.e. outcome duels still NOT shown to matter; if ours is better by >= 2 SE I was wrong.
If neither variant meets the criterion the line is closed and no fourth round is proposed. If one does, that variant is
frozen (held-out list and primary test unchanged) for the single held-out run.
(entry 14 addendum 16:58:55: round-3 code written, package hash e450d3c649c72ddc. Next: pytest -> results_v5/pytest_r3.log; identity run ours_v3 + pbo_v3 at RE37 d = 20 seed 0 budget 100 against results_v5/dev_r1; smoke runs of the six new arms, RE37 native, budget 20, seed 0 -> results_v5/debug_r3/.)
(entry 14 addendum 17:00:08: test_v3.py 23 passed. In addition to the smoke/identity runs: ONE timing+memory run at d = 50, seed 0, budget 100 for ours_v3_sparse, ours_v3_knownS, pbo_v3_sparse, pbo_v3_knownS -> results_v5/debug_r3/ (needed for the node estimate; these four runs are seed 0 of the pre-fixed evaluation and will be reported as such, the node job reruns them).)

## Entry 15 — 2026-11-30 17:13:38 — AFTER the login-node checks of entry 14; BEFORE the round-3 node batch
- Tests: full suite 99 passed in 184 s (results_v5/pytest_r3.log; 9 new round-3 tests in test_v3.py).
- Identity: ours_v3 and pbo_v3 at RE37 d = 20, seed 0, budget 100, run from the round-3 code (e450d3c649c72ddc), reproduce
  the round-1 logs (hash 0bd649727a0cbe74) at every checkpoint (ours_v3 also in its action sequence) -> seeds 0–4 of the
  three old arms in results_v5/dev_r1 can be combined with seeds 5–9 from the node batch.
- Smoke runs (RE37 native, budget 20, seed 0; results_v5/debug_r3/): all six new arms ran, 0 failures. Not results.
- Timing/memory runs at d = 50, seed 0, budget 100 (single seed, NOT a result; the node batch reruns this seed):
  ours_v3_sparse 0.69 s = 0.63 + 0.06 (N_O 13; 313 s; 0.88 GB); ours_v3_knownS 0.12 = 0.03 + 0.09 (N_O 9; 286 s; 0.88 GB);
  pbo_v3_sparse 5.23 = 5.17 + 0.06 (86 s; 0.41 GB); pbo_v3_knownS 2.38 = 2.17 + 0.22 (64 s; 0.44 GB).
  Observation recorded, nothing changed: with the SAAS prior 40–43 % of hyperparameter fits stop at the optimiser's
  60-iteration limit at d = 50 (7 of 200 for pbo_v3_knownS, 0 for ours_v3_knownS); tau sits at its lower bound 1e-3.
- Frozen copy for the node: /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3 (package hash e450d3c649c72ddc,
  identical to code_v5 now).
- Batch: results_v5/tasks/R3_dev.tasks, 225 runs, RE37 only (d = 50 / 20 / 4), six new arms x seeds 0–9 (180) + ours_v3,
  sim_design_composite_v3, pbo_v3 x seeds 5–9 (45) -> /pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/.
  Estimate: about 10 core-hours; longest run about 5.5 min; one node at 126 parallel about 20 min wall incl. warm-up;
  peak memory below 1 GB per run. Expectations and criterion: entry 14 (unchanged). Handed to the manager now.

## Entry 16 — 2026-11-30 17:22:49 — AFTER the round-3 node batch (coordinator: job 62329612, 225/225 logs, no failures, code v5_R3 e450d3c649c72ddc)
Analysis: analysis_v5/r3_table.py -> r3_table.out (per-seed values, exact Wilcoxon, leave-one-out). Seeds 0–9 for every arm
(ours_v3 / sim_design_composite_v3 / pbo_v3: seeds 0–4 from results_v5/dev_r1 [hash 0bd6…], 5–9 from the node [e450…];
identity of the two code states for these arms was checked in entry 15). Regret at 100 comparisons, s, = g∘h part + a part.
d = 50:
  ours_v3 3.44 ± 0.60 = 2.45 + 0.99 | sim_design_composite_v3 3.12 ± 0.46 = 2.71 + 0.41 | pbo_v3 3.84 ± 0.41 = 3.63 + 0.21
  ours_v3_sparse 3.94 ± 1.14 = 0.47 + 3.47 (median 3.15) [0.69 4.32 0.42 1.98 8.94 5.89 0.33 10.04 5.65 1.11]
  sim_design_composite_v3_sparse 2.47 ± 1.27 = 1.12 + 1.35 (median 0.75) [13.02 1.77 1.47 0.29 0.38 5.52 0.78 0.27 0.73 0.48]
  pbo_v3_sparse 6.01 ± 0.77 = 4.76 + 1.25 [5.23 9.55 4.37 5.88 5.42 11.00 4.63 6.39 3.31 4.29]
  ours_v3_knownS 0.30 ± 0.07 = 0.08 + 0.22 [0.12 0.47 0.11 0.35 0.17 0.18 0.09 0.42 0.79 0.30]
  sim_design_composite_v3_knownS 0.16 ± 0.03 = 0.08 + 0.08 [0.17 0.12 0.11 0.18 0.29 0.17 0.15 0.06 0.06 0.28]
  pbo_v3_knownS 3.65 ± 0.37 = 3.49 + 0.16 [2.38 3.31 3.65 4.30 5.51 4.01 4.16 2.22 2.00 4.91]
d = 20: ours_v3 1.02 ± 0.23, sim_design_v3 1.23 ± 0.19, pbo_v3 1.58 ± 0.25; sparse: 0.39 ± 0.09, 0.71 ± 0.28, 2.64 ± 0.31;
  knownS: 0.29 ± 0.06, 0.28 ± 0.05, 0.78 ± 0.11.
d = 4: ours_v3 0.17 ± 0.03, sim_design_v3 0.16 ± 0.03, pbo_v3 0.19 ± 0.04; sparse: 0.26 ± 0.13, 0.27 ± 0.06, 0.27 ± 0.14;
  knownS: 0.10 ± 0.03, 0.08 ± 0.02, 0.22 ± 0.08.
CRITERION at d = 50 (paired pbo − ours >= 1 s AND >= 2 SE, seeds 0–9):
  R3-A: pbo_v3_sparse − ours_v3_sparse = +2.07 ± 1.16 s = 1.8 SE, 7/10 seeds (three seeds −3.5, −3.7, −2.3) -> **NOT MET** (size
        yes, 2 SE no). Moreover pbo_v3_sparse (6.01) is worse than plain pbo_v3 (3.84; −2.17 ± 1.02, 2/10), so against the
        better preference-only arm ours_v3_sparse (3.94) shows nothing. (d = 20: +2.26 ± 0.28, 10/10 — not the criterion.)
  R3-B: pbo_v3_knownS − ours_v3_knownS = +3.35 ± 0.41 s = 8.2 SE, 10/10 seeds, leave-one-out +3.12…+3.58 -> **MET**
        (different information setting: the method is told S). d = 20: +0.49 ± 0.11 (9/10); d = 4: +0.12 ± 0.08 (7/10).
Outcome duels (sim_design − ours, positive = outcome duels help): d = 50: v3 −0.32 ± 0.82; sparse −1.47 ± 1.93 (3/10);
  knownS −0.14 ± 0.08 (3/10). d = 20: +0.21 ± 0.32; +0.32 ± 0.31; −0.01 ± 0.07. -> NOT shown to matter in any variant; in
  the passing variant the arm without outcome duels is nominally better at d = 50.
End of stage 1 (first checkpoint at/after the last stage-1 outcome duel, i.e. comparison 10–20) -> end, d = 50, g∘h / a parts:
  ours_v3 0.62 / 14.66 -> 2.45 / 0.99; ours_v3_sparse 0.49 / 18.32 -> 0.47 / 3.47; ours_v3_knownS 0.41 / 21.35 -> 0.08 / 0.22.
  N_O: 9.0, 11.1, 9.4.
Fits stopped at the 60-iteration limit, d = 50 / 20 / 4: sparse arms 46 / 22 / 0.3 % (ours), 47 / 23 / 1.6 % (sim_design),
  37 / 9 / 0 % (pbo); knownS arms 0 / 0 / 0, 0 / 0 / 0.1, 5 / 1.3 / 0.3 %; plain v3 arms <= 0.8 %.
Expectations of entry 14 against outcomes:
  R3-B "ours about 1 s, pbo_knownS about 4 s, criterion met (~80 %)": met; ours is better than I expected (0.30 s).
  R3-A "g∘h part below 1.5 s but the a-variables may be missed in some seeds; about even odds": exactly that pattern
       (g∘h 0.47 s; a part 3.47 s, five seeds between 4 and 10 s) and a miss. "pbo_v3_sparse not better than pbo_v3": it is worse.
  "at d = 4 sparse may cost a few tenths": +0.08–0.11 s. "outcome duels still not shown to matter": correct.
The 3-seed/5-seed development numbers of entries 5 and 13 for the plain v3 arms moved again with 10 seeds
  (pbo_v3 − ours_v3 at d = 20: +1.71 -> +0.93 -> +0.56 ± 0.44).

## Entry 17 — 2026-11-30 17:22:49 — FREEZE after round 3 (final; no further round)
- R3-A is closed (criterion not met). R3-B passed: the frozen variant is **ours_v3_knownS** with its matched arms
  pbo_v3_knownS and sim_design_composite_v3_knownS — a DIFFERENT INFORMATION SETTING (S given), to be labelled so everywhere.
- Frozen code: code_v5 = /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3, package hash e450d3c649c72ddc
  (unchanged since entry 15; nothing was changed after the round-3 logs were read).
- Held-out list unchanged: results_v5/frozen_heldout.json (23 cells). Primary test unchanged in form (notes/26 0.5), with
  D = regret(pbo_v3_knownS) − regret(ours_v3_knownS).
- Task files (results_v5/tasks/, written by code_v5/scripts/make_v5_R3_tasks.py; estimates_knownS.json): K1_heldout_core
  (1,840), K2_heldout_bope (460), K3_breadth_noregression (420), K4_optional_sparse (690), K5_residual_CODE_baselines (460;
  run from the reviewed baselines copy, not from code_v5). The task files of the v3 frozen in entry 13 were moved to
  tasks/superseded_v3_frozen_entry13/ (not to be run).
- Totals over all three rounds: 3 design rounds; 10 distinct arms evaluated (ours_v3, sim_design_composite_v3, pbo_v3,
  ours_v3_O30, three sparse, three knownS) + debugging-only runs of ours_v3_costaware and bope_then_pick (1 control run);
  method runs: 72 (rounds 1–2) + 13 (round-3 smoke/identity/timing) + 225 (node) = 310, all on RE37.
- No method has been run on any held-out task by me.
