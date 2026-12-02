# 15 — Adversarial review of code v2 (snapshot `v2_584c521`) and of notes/13 (2026-11-30)

Scope: the frozen snapshot `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521/` (read in full: `laplace.py`, `methods/v2.py`, `methods/core.py`, `models.py`, `task.py`, `hidden.py`, `scoring.py`, `problems.py`, `human.py`, `run.py`, `util.py`, `tests/test_v2.py`, `scripts/`), the logs in `results_v2/`, notes/12 and notes/13, and a read-only look at the confirming runs in `/pscratch/sd/i/istewart/prefbo_runs/v2_E*` as they stood between 12:51 and 13:42 (jobs still running). Nothing in the snapshot or in the run directories was modified; everything I executed ran from a copy (`code/review_checks_code_v2/snapshot_copy/`, same code hash `584c521550c7dbea`). Scripts and outputs: `code/review_checks_code_v2/` (file names are given with each finding). Compute: login node, at most 4 single-thread processes. Everything below was measured unless marked "read only".

## Verdict

- **No bug found in the model, the ground truth, the scoring, the human, the budgets or the information access.** The Laplace duel GP agrees with two independent implementations to 1e-14 (1e-8 at amplitude 200); no cached optimum could be beaten (143 keys); `ours`, `sim+design` and `pbo_v2` get the same pair rule, β, recommendation rule and human budget at every checkpoint; the exact-h ablation reads h and nothing else; node runs are bit-reproducible on the login node.
- **The ours-vs-`pbo_v2_beta1` comparison is fair in code.** Three asymmetries exist (prior amplitude, candidate-set size, outcome normalisation from true simulations); I measured each and none moves the result ("What I tried to break", item 2).
- **Problems that do matter, ranked** (details in "Issues"):
  1. `summarize_v2.py`, `compact_tables.py` and `cost_table.py` give wrong tables on the E1–E4 directories (RE33 is silently dropped; BOPE arms are merged; E4 comes out empty). No rerun; do not use them.
  2. BOPE runs with 600 initial simulations are being killed on the node (6 so far) and leave no `.failed` record. That arm of E2 is incomplete and must be rerun.
  3. β: the matched-β comparison depends on β; β = 1 is the best value for `pbo_v2` on both held-out tasks I tried, ours is less sensitive. The comparison at β = 1 is therefore the one least favourable to ours, not a choice that flatters it.
  4. Task rules: both λ = 0 arms of E1 and RE33 at noise target 0.4 in E3 fail the stated screening rule; the "BOPE floor" of lifted tasks is the regret of one arbitrary member of a set; the E5 d_a arms differ eight-fold in that floor; the E1 and E2 decision rules give several chances.
  5. In E5 (budget 150) the hyperparameter optimiser hits its 60-iteration limit in 1–6 % of starts at d ≥ 10, for the joint-model methods far more often than for `pbo_v2` at d = 10 and 20. Raising the limit changes individual runs by up to ±0.014 but shows no net effect in 7 seeds (−0.0013 ± 0.0040): unequal exposure, no bias demonstrated.
  6. Smaller: self-duels (a design compared with itself), counters that would hide a frozen model, statements in notes/13 that are stronger than the logs.
- **Trust in E1–E5 as they are running:** table at the end. In short: E1, E3, E4, E5 and E2 without its BOPE N_S = 500/600 arm are usable as they stand, with the labels given there; the BOPE N_S = 600 arm of E2 is being killed and needs rerunning.

## Issues, ranked

### 1. Summary scripts mix or drop tasks on the confirming directories — would make reported E1–E4 tables wrong

- `scripts/summarize_v2.py:63` keys runs by (directory, λ, dimension tag, noise target, method); `dim_tag` (line 31–36) returns the literal `"native d=4"`. Problem, `a`, `a_coords`, budget, `n_init_sim` and `c_D` are not in the key. E1–E4 hold RE37 and RE33 in one directory with the same seeds.
- Demonstrated (`s1_summarize_v2_on_E1.out`): on `v2_E1_confirm` (480 logs, two problems) the script prints two tables, both RE37 (u_opt −0.18999 and −0.22472, "20 seeds"); the 240 RE33 logs are overwritten without a message. This is notes/12 item 2 again; notes/13 section 2 says `summarize_v2.py` "refuses to merge" — it does not. `summarize.py` does group correctly (same directory: two tasks, four tables; `s1_summarize_on_E1.out`).
- `scripts/compact_tables.py:26–36`: the cell is (a kind and d_a, λ, noise target, dimension tag, setting) — no problem, no `a_coords` (bump on coordinate 0 and on coordinate 1 are both "d_a=1"), no budget. Line 47 moves every `bope` / `pbo_eubo` / `pbo_v2_beta1` log that has an `n_init_sim` into the plain cell, so in E2 BOPE with 100–600 initial simulations would overwrite BOPE with the default number (read only).
- `scripts/cost_table.py:48` keeps only `a == "held_back"`; E4 uses `bump`, so the table is empty (read only).
- `scripts/summarize.py:71` prints the simulation / comparison counts of the first seed as if they were the cell's (E1, RE33, λ = 0: prints "40 / 1 / 59", the mean is 31 / 1.9 / 58.0). Cosmetic, but the adaptive methods' simulation counts are then misreported.
- Fix: key every table on `task_key` + budget + `n_init_sim` + costs, assert one task per group, print means of counts. Until then use `summarize.py` or `code/review_checks_code_v2/r1_logs.py`.

### 2. Killed runs leave no failure record — E2's BOPE large-N_S arm is incomplete

- `slurm_logs/E1234.log` at 13:29: six lines `Killed python … --method bope … --n-init-sim 600` (RE37 seeds 4, 6, 7; RE33 seeds 1, 4, 7; lifted d = 20), each followed by the driver's `FAILED:` line. At 13:42 BOPE had finished 20/20 runs at N_S = 100, 200 and 300, 0/20 at N_S = 500 and 0/20 at N_S = 600 (ours and sim+design: 20/20 in each); no `*.failed` file exists anywhere (0 in 19 directories). The cause of the kills was not established (the node has 126 processes and 488 GB; BOPE with 600 simulations is the largest job).
- `run.py:64–72` writes a `.failed` record only for Python exceptions; a SIGKILL bypasses it, and `scripts/check_runs.py` will list such runs as "missing", not "failed". The `.failed` mechanism itself works (test passes, and `check_runs.py` on E1 reports 80 done / 0 / 0 per method).
- Consequence: if only some BOPE seeds survive, the large-N_S BOPE cells have unequal seeds chosen by memory use. Direction: unknown. Fix: rerun the killed BOPE lines of `v2_E2_dim_NS600` (and whatever is missing in `NS500` when the job ends) with fewer parallel processes, and do not report a BOPE cell until all 10 seeds exist; let the driver write a `.failed` file when the exit status is non-zero.

### 3. β: sensitivity of the ours-vs-PBO-v2 difference on tasks not used for development

`b1_beta_sweep.py`, `b2_re33.out`, `b2_re37l20.out`; budget 60, final regret, mean ± SE. My β = 1 runs reproduce the node logs query by query (ours and `pbo_v2`, RE33, seed 0).

RE33, bump a on 4 coordinates, λ = 1, native d = 4 (an E1 task), 8 seeds:

| β | ours v2 | PBO v2 | ours − PBO at the same β |
| --- | --- | --- | --- |
| 0.5 | 0.0400 ± 0.0124 | 0.0286 ± 0.0121 | +0.0114 ± 0.0198 (3/8) |
| 0.75 | 0.0163 ± 0.0039 | 0.0213 ± 0.0068 | −0.0050 ± 0.0083 (4/8) |
| 1 | 0.0088 ± 0.0029 | 0.0101 ± 0.0014 | −0.0013 ± 0.0023 (5/8) |
| 1.5 | 0.0157 ± 0.0076 | 0.0550 ± 0.0196 | −0.0393 ± 0.0241 (6/8) |
| 2 | 0.0348 ± 0.0118 | 0.0534 ± 0.0131 | −0.0186 ± 0.0185 (6/8) |

RE37, bump a on coordinates 0–1, λ = 2, lifted d = 20 (an E5 task), 4 seeds:

| β | ours v2 | PBO v2 | ours − PBO at the same β |
| --- | --- | --- | --- |
| 0.5 | 0.0373 ± 0.0089 | 0.0538 ± 0.0110 | −0.0165 ± 0.0183 (3/4) |
| 1 | 0.0514 ± 0.0071 | 0.0465 ± 0.0087 | +0.0048 ± 0.0083 (2/4) |
| 2 | 0.0469 ± 0.0062 | 0.0820 ± 0.0076 | −0.0352 ± 0.0103 (4/4) |

- Each method has its own best β, but β = 1 is the best value for `pbo_v2` on both tasks and the best (RE33) or the worst-but-flat (lifted) value for ours. With each method at its own best β the difference is −0.0013 ± 0.0023 (RE33) and −0.009 ± 0.017 (lifted): no separation, as notes/13 says.
- The comparison is **not** robust to β in the other sense: off the diagonal it reaches ±2–6 SE (ours β = 1 against PBO β = 2: −0.0445 ± 0.0110, 8/8 on RE33; ours β = 0.5 against PBO β = 1: +0.0299 ± 0.0119). At the pre-registered β = 2 ours beats PBO v2 by 3.4 SE on the lifted task. So a win for ours can be manufactured by a β that is wrong for PBO; fixing β = 1 for both is the conservative choice, and the paper has to show the β curve of both methods.
- β = 0.5 is not "indistinguishable from β = 1" off the development cell: on RE33 it is 4.5 times worse for ours (0.040 against 0.009; paired +0.0312 ± 0.0113, worse in 7/8 seeds; for PBO +0.0184 ± 0.0118). The usable window is about 0.75–1.5 for ours and 0.75–1 for PBO.

### 4. Task construction, screening and decision rules

- **Optima** (`o1_optima.py`, `o2_show.out`): 143 of the 146 cached keys searched independently (2^16 Sobol + corners + 48 L-BFGS-B starts + differential evolution; lifted tasks in an exact 8-dimensional reduction, x_j = v_j for j < 4 and every other variable of group j = r_j). Largest improvement over a cached optimum: 2.4e-9 in U (1.5e-6 s, RE32 λ = 1, as in notes/12). No lifted optimum at d = 10, 20, 50 was beaten. Not checked: CTS1, and the two test-only `lift=6` keys (my reduction needs groups of at least two variables).
- **Best corner at d ≥ 20** (cached as an upper bound): my block-exhaustive search over groups finds values within 0.06 s of the cached ones (26 keys: better in 8, by at most 0.014 s; the 13 exhaustive d = 10 values are reproduced exactly). No screening decision changes.
- **Screening numbers of the E1–E5 tasks** recomputed (`t1_screen_E.out`): they match notes/13. Tasks that fail the stated rule but are in the task files: E1 at λ = 0 on both problems (best corner 1.8 s on RE37 and **0.0 s on RE33**; the floor is 0 by construction), and E3's RE33 at noise target 0.4 (sd(U)/s = 1.6 < 2). RE33 lifted (E2) was never screened in notes/13; it passes (floor 18–20 s, corner 5.1–6.8 s, sd(U)/s 3.6–3.7).
- **The E1 decision rule** ("ours − PBO v2 < 0 by 2 SE at λ = 0 or λ = 1, on both tasks") therefore leans on two arms that fail the screening rule, and gives two chances per task. E1 is complete (480 logs, 20 seeds, `r1_E1_partial.out`): ours − PBO v2 = −0.0039 ± 0.0018 (RE37, λ = 0), −0.0016 ± 0.0015 (RE37, λ = 1), +0.0017 ± 0.0010 (RE33, λ = 0; all methods have median regret 0, the optimum is a corner), −0.0056 ± 0.0058 (RE33, λ = 1). The only 2-SE cell is one that fails the screening rule.
- **The E2 decision rule** ("negative by ≥ 2 SE at some (d, N_S)") has up to 16 chances over two tasks; state the correction or name the cell in advance.
- **"BOPE floor" on lifted tasks** (`scoring.py:155, 181–183`): the maximiser of g∘h is a set (any x with A x = z*), and the cached floor is the regret of the point the λ = 0 optimiser happened to return, not the "group-constant representative" the docstring names. Over that set the regret ranges (in s; cached value first):

| lifted task | d = 10 | d = 20 | d = 50 |
| --- | --- | --- | --- |
| RE37 bump[0–3], λ = 1 (E2, E5) | 9.8; range 9.1–18.3 | 10.6; 9.5–19.1 | 10.9; 9.6–19.3 |
| RE37 bump[0,1], λ = 2 (E5 d_a = 2) | 3.7; **1.7–27.7** | 3.9; **0.6–27.7** | 3.7; **0.0–27.7** |
| RE37 bump[1], λ = 2 (E5 d_a = 1) | 29.5; 23.4–33.1 | 31.6; 17.5–33.2 | 29.7; 4.0–33.2 |
| RE37 held-back, λ = 1 | 11.0; 5.6–15.1 | 13.9; 7.9–17.4 | 14.3; 8.8–18.4 |
| RE33 bump[0–3], λ = 1 (E2) | 17.9 (single point) | 19.5 | 20.5 |

  The task selection of E5 does not change (the rule also has to hold at d = 4, where the floor is unique), but the floor line drawn for lifted tasks is not a floor: for d_a ≤ 2 a method that ignores a can end anywhere between 0 and 28 s. Fix: report the range (or the mean over the set), and say "BOPE's regret" rather than "floor" on lifted tasks.
- **λ in E5.** The d_a = 4 arm exists at λ = 2 as well, so the d_a comparison can be made at equal λ; that part is sound. What is confounded is how much the unmeasured part matters: at λ = 2 the cost of ignoring a is 27–32 s (d_a = 1, coordinate 1), **3.2–3.9 s** (d_a = 2, coordinates 0–1) and 19–22 s (d_a = 4), because coordinate 0 of the bump sits where g∘h already wants it. The d_a = 1 arm also uses a different coordinate from the first coordinate of the d_a = 2 arm. A trend over d_a ∈ {1, 2, 4} will mix "fewer coordinates" with "a matters eight times less". Fix: compare d_a = 1 with d_a = 4 only, or move the bump centre so that the three floors are comparable.
- `bump` (`hidden.py:100–109`), the λ scaling and the lift matrix are implemented as documented (tests are real; a depends on its coordinates only; h depends on all d variables through A x). c_a and s are computed on the native space, so on lifted tasks sd(U)/s is 5–6 rather than 8 (in the task table).

### 5. Iteration limit of the hyperparameter fit — unequal exposure in E5, no bias demonstrated

- `laplace.py:244` (`fit(..., maxiter=60)`), two starts per fit. In `results_v2` every one of 42,600 optimiser starts ended "ok" (notes/13 counts these starts as "38,040 fits"; they are two starts per fit, and the count is now 355 runs, not 317). In the confirming runs this no longer holds (`e2_fit_tally_by_exp.out`, 13:29; share of optimiser starts that stopped at the limit, and runs with at least one such stop):

| experiment | method | d = 10 | d = 20 | d = 50 |
| --- | --- | --- | --- | --- |
| E5 (budget 150) | `ours_v2_beta1` | 1.1 % of starts, 8/30 runs | 1.7 %, 28/57 | 3.7 %, 46/50 |
| E5 | `sim_design_composite_v2_beta1` | 0.9 %, 7/30 | 2.7 %, 19/30 | 5.6 %, 27/30 |
| E5 | `pbo_v2_beta1` | 0, 0/30 | 0.0 %, 2/30 | 1.9 %, 24/30 |
| E5 | `pbo_eubo` (50 iterations, one start) | 1.2 %, 14/30 | 9.8 %, 30/30 | 5.9 %, 30/30 |
| E1–E4 (budget 60–120) | all v2-engine methods | 4 events in total | | |
| E2 (budget 60) | `pbo_eubo` | 1.4 % | 4.5 % | 3.5 % |

- Effect, measured (`m1_maxiter.py`, `m1b_maxiter_more.py`, `m2_final.out`): E5 cell d_a = 2, lifted d = 20, budget 150, rerun with `maxiter=200`, same seeds as the node. `pbo_v2` (no stops on the node): identical queries and regret in 4/4 seeds. Ours: identical in the seed without stops; in the six seeds with 3–33 stops the trajectories diverge after comparison 60 and regret at 150 changes by −0.0071, −0.0095, −0.0140, −0.0042, +0.0119, +0.0136. Over the 7 seeds: −0.0013 ± 0.0040. (After the first four seeds this looked like a bias against ours, −0.0076 ± 0.0029; three more seeds removed it.)
- So the stops change single runs by about as much as a cell's SE (ours − PBO v2 in that cell: −0.0004 ± 0.0088 at 150, 10 seeds) but I could not show a direction. Budget-60 results are untouched (4 stops in all v2-engine runs of E1–E4). Not tested at d = 50, where every ours run and 24 of 30 `pbo_v2` runs have stops.
- `pbo_eubo` (one start, 50 iterations, `models.py:48`) stops at its limit in 5–10 % of fits at d ≥ 20; effect not measured; if anything it handicaps that baseline.
- Fix: `maxiter` ≥ 200 for future runs and a per-cell count of limit stops in the tables. A rerun of E5 is not required on this evidence; a cell that lands near the 2-SE line at d ≥ 10 and 150 comparisons deserves a check with the higher limit.

### 6. Crash handling and silent freezes

- Counts in the logs: `results_v2` (457 logs): no `map_failed`, no `kept_previous_model`, no exception, no `.failed`. Confirming runs (2,791 logs at 13:29 for the fit counters, 2,986 at 13:36 for the integrity checks; one code hash): one `map_failed` with a successful retry and one fit exception (`pbo_eubo`, E3), 15 "ABNORMAL" line-search stops (`bope` 5, `pbo_eubo` 1, `sim_design_composite_v2_beta1` 6, its exact-h variant 3, all at d = 4), no `kept_previous_model`, no `refresh_failed`, 0 `.failed` records, 0 negative regrets, 0 budget or checkpoint-grid violations. So no method was frozen by the fit guards in any log I read.
- The guard can freeze a baseline, and would not be seen (`c1_freeze.out`): after one unusable pair, `models.fit_pairwise` (lines 332–343) returned the old 3-comparison model for ten further good comparisons; the log field `fit_failures` (`core.py:427`) stayed 0, and no summary script prints `kept_previous_model` or `map_failed`. This path is used by `bope` and `pbo_eubo` only, so if it ever fires the bias is in favour of ours. Fix: add both counters to `fit_failures`, print them, and treat a run with `kept_previous_model` > 2 as failed.
- v2 engine: if every optimiser start raises, the hyperparameters are kept and only `exception` is counted (`laplace.py:264–268`); `refresh_failed` is not in `fit_failures` (`v2.py:493`); a Newton iteration that stops without converging is not counted at all (`laplace.py:167`). None of these occurred; at extreme hyperparameters (amplitude 1000, lengthscale 0.025, 150 duels) the Newton solver still reached a stationarity residual below 1e-11 (`l1_laplace.out`, part D).
- **Self-duels** (`v2.py:264`): when every member of the plausible set is a copy of the incumbent (at a cube corner of the d = 4 cube each local candidate is clamped back onto the corner with probability 1/16, so a few of the 64 are exact copies; the logged plausible sets at those rounds have a median of 6 members), no allowed pair exists, `max_var_pair` returns index (0, 0) and the human is asked to compare x̂ with itself. Counts (`q2_selfduel.out`, `q2_selfduel_results_v2.out`): E1, RE33, λ = 0: `pbo_v2_beta1` 77 of 1,200 comparisons (6.4 %, 8 of 20 runs), `sim+design` 8, ours 3; `results_v2/lam3`: 15–24 % of the comparisons of all three methods; development cell: one `pbo_v2_beta05` run spent 45 of its 60 comparisons this way. Effect on regret: none that I could find — all 13 affected E1 runs already had regret 0 (the only other case in the confirming runs is a single self-duel in one E5 `pbo_v2` run), and with a one-line fix (add the optimistic challenger to the set) the development-cell run ends at the same regret (0.0363) with 0 self-duels (`q3_selfduel_fix.out`). Wasted questions, not a biased comparison. Fix as tested in `q3_selfduel_fix.py`.
- Checkpoints feed back into the v2 methods: the recommendation becomes a candidate and a start point (`v2.py:382`), and the checkpoint counter shifts the candidate seeds, so a run with `--checkpoint-every 10` is not the same trajectory as one with 5. Equal for all v2 methods; cosmetic, but "60 is read off the 150 run" is a different run from the budget-60 experiments.

### 7. Statements in notes/13 against the logs

All numbers of the tables in sections 3–6 of notes/13 were recomputed per task from the logs (`r1_results_v2.out`, `v2_notes_claims.out`); every mean, SE, seed count and paired difference I compared agrees. What does not follow from them:

| statement | what the logs say | reads as |
| --- | --- | --- |
| Summary 1: "leaves the BOPE floor in padded dimensions (0.004–0.006 at d = 20–50 against 0.093–0.096)" | The pilot numbers are single seeds under noise target 0.2; the v2 numbers quoted are under 0.3. Under the pilot's rule v2 has 0.0009 ± 0.0002 (d = 20) and **0.0373 ± 0.0205** (d = 50), 3 seeds | favourable selection of the noise setting |
| Summary 1: "0 failures in 38,040 fits" | 42,600 optimiser starts = 21,300 fits, all "ok" by the optimiser's flag; not true of E5 (issue 5) | stale, and too broad |
| Section 3: `pbo_eubo` "0.7–2.0 per run at d ≥ 20" non-converged | 3.0 per run in `lifted_interior` d = 20 | minor |
| Summary 3: "ahead of it by about 0.005 in most native and padded cells" | 12 cells: −0.0087 to +0.0022, median −0.0025; two positive, six with \|diff\| ≤ 0.0022. With 20 seeds (E1): −0.0016 ± 0.0015 and −0.0056 ± 0.0058 at λ = 1 | slightly strong |
| Summary 5: "not distinguishable … in 20 of 22 cells" | 22 cells, 2 at ≥ 2 SE — agrees | fine |
| Summary 6: beats BOPE "in every seed of every such cell" | true in all 11 cells with floor ≥ 3 s, but on 2–3 paired seeds in 10 of them (BOPE has 2 seeds in the padded cells) | true, thin |
| Section 5: "An exact outcome model does not help" | paired differences −0.017 ± 0.019, +0.014 ± 0.019, +0.012 ± 0.053 on 3, 3, 2 seeds: an effect of ± 0.04 is not excluded | stronger than the evidence, and pessimistic |
| Regime map, λ: "the gain over PBO is largest where a is small" | −0.0087 ± 0.0052 (λ = 0) against −0.0055 ± 0.0039 (λ = 1); E1: RE37 −0.0039 against −0.0016, RE33 +0.0017 against −0.0056 | not supported |
| Regime map, budget: "the simulator gives the advantage in the middle of the budget" | development cell at 40 comparisons: −0.0084 ± 0.0055 (3/5) — unresolved. E1 with 20 seeds supports it on RE37: at 20 comparisons −0.0232 ± 0.0081 (λ = 1) and −0.0166 ± 0.0042 (λ = 0), at 30: −0.0099 ± 0.0037 and −0.0093 ± 0.0033; on RE33 unresolved at every checkpoint (`v3_E1_budget.out`) | understated for RE37 |
| "final regret at 60" as the only test | at 60 comparisons ours and PBO v2 are at 0.003–0.007, i.e. 0.2–0.4 s, on the RE37 native tasks (E1): the pre-stated metric is read where little difference can remain | pessimistic about ours |
| Section 3 reading: "β = 0.5 … worse for PBO" | mean 0.0218 ± 0.0129 against 0.0065 ± 0.0040, median 0.0055 against 0.0031, 5 seeds: unresolved on the development cell (it is true on RE33, issue 3) | stronger than the evidence |

Unequal seeds within a cell: every BOPE comparison outside the development cell (BOPE 5, 3 or 2 seeds against 3 or 5; paired on the intersection, which the tables state); `ours_v2` (β = 2) at padded and lifted d = 20 (3 against 5); lifted interior d = 50 (2 seeds, BOPE 3). 42 BOPE logs are rescored, not run; I checked the rescoring against real BOPE runs of E1 (RE37 bump, λ = 1, seeds 0–4: identical queries and regrets) and BOPE's queries and recommendations are identical at λ = 0 and λ = 1 in 40/40 E1 seed pairs. One development log (`pbo_v2_beta05`, seed 2) is not reproduced query-for-query by the snapshot (it predates the near-duplicate guard); its regret is.

### 8. Tests

75 pass in 174 s in the copy (`p1_pytest.out`). Tautological: `test_lifted_optimum_bounds` ends with "regret at the cached optimiser is 0", true by construction; `test_near_duplicate_pairs_do_not_crash` asserts that the stale model is returned, i.e. it pins the freeze path of issue 6 as intended behaviour. Untested and relevant: the exact-h methods (no test that N_S = 0 and that only h is read; I checked it; item 3 of the next section); the three-action gain computation (`duel_gain`, the simulation gain) and the simulation-variance term; `plausible_set` when every member is a copy of the incumbent (the self-duel); `--n-init-sim`, `--c-D` reaching the engine; the registry's β values; `summarize_v2.py`, `compact_tables.py`, `cost_table.py` on a directory with two problems (the existing test covers `summarize.py` only); `find_refs` on lifted tasks; `rescore_bope.py` against a real run; a process killed from outside.

## What I tried to break and could not

1. **Laplace model** (`l1_laplace.py`, `l1_laplace.out`). Against an independent point-space numpy Newton solver, joint kernel, five data sets (12–45 duels, amplitudes up to 200): posterior mean, full covariance, variance of differences, the a-component and the cross-covariance agree to 1e-14…2e-8; the Laplace evidence agrees to 8 decimals; autograd gradient against central differences of the numpy evidence: ≤ 7e-9. Against BoTorch `PairwiseGP` at equal hyperparameters (three data sets, up to 60 duels): mean, covariance and difference variance agree to 3e-14. Log-prior equals its formula; default lengthscales equal the prior mode and BoTorch's initial value at d = 4, 10, 20, 50 (0.41, 0.65, 0.92, 1.45) for the plain and the joint kernel alike.
2. **Fairness of ours against `pbo_v2_beta1`** (read, plus three experiments).
   - Same class `PairModel`, same priors per parameter, same two-start fit, same pair rule on the total utility difference, same β, same recommendation rule (1,024 Sobol + 6 restarts on the posterior mean), same human random stream; human comparisons equal at every checkpoint in all 2,986 + 457 logs (`r1_E_all.out`, `r1_results_v2.out`: 0 violations of budget, checkpoint grid or query counts, 0 negative regrets). Logged configurations in E1 differ between the three v2 methods in nothing but the kind.
   - Prior amplitude: ours has prior variance s²(1 + ρ) for a design duel (median 8), PBO s² (median 4). `pbo_v2` with median 8 on RE33, 20 seeds: −0.0009 ± 0.0083 against stock (`f1_pbo_amp_prior.py`). No effect.
   - Candidate set: ours adds its simulated designs (mean size 452 against 376 at d = 50, 376 against 363 at d = 4). `pbo_v2` with 102 extra Sobol candidates per round on the E5 cell d_a = 1, lifted d = 50, regret at 60 comparisons, 10 seeds: −0.0021 ± 0.0051 against the node's stock runs (`k1_ncand.py`, `k1_ncand.out`; the stock setting reproduces the node's first 60 queries). No effect; ours − PBO v2 in that cell is −0.0175 ± 0.0050 against stock and −0.0154 ± 0.0046 against the enlarged set.
   - Outcome normalisation from 65,536 true simulations (`problems.py:117–139`): replaced by the min–max of the method's own initial simulations inside the joint model (`n1_own_ranges.py`, `n2_final.out`): own − true = +0.0010 ± 0.0007 (RE37 bump native, 8 seeds), +0.0022 ± 0.0071 (lifted d = 10, 10 seeds), +0.0026 ± 0.0047 (lifted d = 20, 10 seeds; the "true" runs are the node logs, which my reruns reproduce in 6/6 seeds). At most 0.06 s at d = 4 and unresolved; not a hidden advantage worth more than that.
   - Ground truth inside a method (`d1_diag_leak.out`, call-site spy with diagnostics off): `pbo_v2` calls nothing but the human and the scorer; ours additionally calls `simulate` only; diagnostics on/off give identical queries and recommendations for all three kinds. s, c_a, u_opt, the lift matrix, `a_coords` and the ranges of U are not read by any method (grep + spy). Simulations are counted and logged (N_S per checkpoint); only `summarize.py` misprints them (issue 1).
3. **Exact-h ablation**: with diagnostics off the method calls `task.h` (476 calls in 20 comparisons, from `hmean` and `posterior`) and nothing else beyond the human and the scorer; N_S = 0; the simulation-variance term is zero. It is "true h everywhere and nothing more". Note that it also removes the simulation action and the variance inflation of the plausible set, so it is not ours-plus-information in every respect.
4. **Reproducibility**: my login-node runs of `ours_v2_beta1` and `pbo_v2_beta1` equal the node logs query by query (E1 RE33 seed 0; E2 lifted d = 20, 6 seeds; E5 d = 20 budget 150 `pbo_v2`, 4 seeds). All 2,791 confirming logs carry code hash `584c521550c7dbea` and `threads = 1`. Task files: no two lines write the same output file (`t0_taskfiles.out`).
5. **notes/12 fixes**: (1) smooth output-scale prior — applied, mode 4, no cliff; (2) crash guards, pair separation, `.failed` records, `check_runs.py` — applied, with the gaps of issues 2 and 6; (3) grouping by task — applied in `summarize.py` and `figures/plot_regret.py` (the latter without `a_coords`, `n_init_sim`, costs), **not** in `summarize_v2.py` and `compact_tables.py`; (4) reference numbers in every log — applied, with the lifted-floor caveat; (5) task table — applied; (6) one thread — applied.

## Can the confirming runs be trusted as they are?

| experiment | runs at 13:42 | verdict | what to do |
| --- | --- | --- | --- |
| E1 (native, 2 tasks, λ ∈ {0, 1}, 20 seeds) | complete, 480 logs, no failures | **usable as is.** The λ = 0 arms fail the screening rule and must be labelled so; 6.4 % of `pbo_v2`'s comparisons on RE33 λ = 0 are self-duels, without effect on its regret | no rerun; tables with `summarize.py`, not `summarize_v2.py` |
| E2, default N_S (d = 10, 20, 50; 7 methods) | complete, 420 logs, no failures | **usable as is** (1 iteration-limit stop in all v2-engine runs). `pbo_eubo` stops at its limit in 1.4–4.5 % of fits; the BOPE "floor" is a range | no rerun |
| E2, large N_S | ours and sim+design complete (20/20 per arm); BOPE complete at N_S = 100, 200, 300; 0/20 at 500; **0/20 at 600 with 6 killed** | ours / sim+design usable; BOPE usable where all 10 seeds per task exist; **BOPE at N_S = 600 not usable** | rerun the killed BOPE lines with less parallelism; check 500 when the job ends |
| E3 (noise × budget 120) | complete, 600 logs, no failures | **usable as is.** RE33 at target 0.4 fails the sd(U)/s rule (1.6); one `pbo_eubo` run had a MAP failure with a successful retry | no rerun |
| E4 (costs) | complete, 320 logs, no failures | **usable as is**; `cost_table.py` must be fixed before it can read it | no rerun |
| E5 (budget 150, d ∈ {4, 10, 20, 50}) | in progress, 1,057 of 1,200 logs, no failures | **usable as is.** Report the iteration-limit stops per cell (issue 5: unequal between methods at d = 10, 20, no net effect found in 7 seeds). The d_a trend is confounded with how much a matters (issue 4); the "floor" of the d_a ≤ 2 lifted tasks is a range from 0 to 28 s | no rerun required; a 150-comparison cell near the 2-SE line at d ≥ 10 should be rechecked with `maxiter` ≥ 200 |

E5 was not analysed here beyond the counters above; partial paired differences as of 13:36 are in `e3_E5_context.out` for whoever reads the final logs.

Not checked: CTS1; the E5 optional held-back file; E5 logs written after 13:36 (most of `da4_lam2`); the cause of the kills on the node; `pbo_eubo`'s and BOPE's acquisition settings at d = 50 (4 restarts, 128 raw samples; read only).
