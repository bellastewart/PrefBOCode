# 12 — Adversarial review of the experiment code (2026-11-30)

Scope: `code/pmpbo/` (all modules, tests), `code/scripts/summarize.py`, `figures/plot_regret.py`, pilot logs `results/pilot_re37/` (90 runs), and a read-only look at the wave-1 logs written so far. No file under `code/` was modified; my scripts and their outputs are in `code/review_checks_code/` (`c1_*` optima, `c4_*` task structure, `c5_*` model fits, `c6_*` pilot-log forensics, `c7_*` tests/summarize, `c8_*` reruns, `c9_*` wave-1 peek). Everything below was measured; where I only read code I say so.

## Verdict

- **No bug in ground truth, scoring, the simulated human, label orientation, budgets, or information access.** These parts are correct as far as I could break them.
- **Five real problems**, two of which affect wave 1 as it is running:
  1. runs crash on two uncaught exceptions (5 tracebacks in wave 1 by 11:24), so seeds will be missing for specific methods;
  2. `summarize.py` and `plot_regret.py` merge different problems into one row, so they give wrong tables on the wave-1 directory;
  3. the output-scale prior box [0.01, 100] binds at both edges and drives several pilot patterns;
  4. the optima of all five wave-1 problems sit on the cube boundary, and PBO+EUBO parks on cube corners, so PBO's regret is largely geometry;
  5. two of the five wave-1 problems (RE33, RE34) have no BOPE floor at λ = 1, so they cannot show the headline effect.
- **Pilot conclusions:** "BOPE has a floor at λ = 1" and "ours ≈ BOPE at λ = 0" stand. "Joint beats BOPE at λ = 1" stands for RE37 (5/5 seeds). "Offset two-phase fails" is true of the implementation but the cause is the collapsed a-kernel scale (item 3), not what notes/04 says. "PBO ties ours at λ = 1" is a corner artefact (item 4) and is not evidence about PBO's sample efficiency.
- **Wave 1:** oracle and BOPE logs are usable as they stand. Every other method must be rerun after fixes 1 and 3 (the joint and fixed-hyperparameter methods already have crashed seeds). Do not produce tables or figures from the wave-1 directory with the current scripts.

## Issues, ranked

### 1. Uncaught exceptions kill runs — invalidates the affected cells (seen in wave 1)

- `pmpbo/models.py:331` (`_prepare_mean_cache`) raises `FloatingPointError("PairwiseGP MAP is not finite")`; nothing in `methods/core.py` catches it. Wave-1 node log `slurm_logs/pmpbo_node_62315023.runs.err` had **4** such tracebacks by 11:24, all through `core.py:190` (`build_j`, i.e. the joint kernel: `ours_joint`, `ours_joint_interleaved`, `sim_design_composite`), two from `design_comparison` and two from `simulate_step`.
- `pmpbo/models.py:315` → BoTorch `PairwiseGP.__init__`: `RuntimeError: The size of tensor a (42) must match the size of tensor b (43)`, **1** traceback, through `core.py:176` (`ours_two_phase_fixedhp`). Cause reproduced in `c5b_selfpair.py`: when the two sides of one comparison lie within PairwiseGP's `consolidate_atol = 1e-4`, they are merged into one point and the logit likelihood crashes (separation 1e-3: fine; 5e-5 or 0: the same RuntimeError). The pilot had no such pair (0 of 2700 design pairs closer than 1e-2), so the pilot never exercised this; budget 100 does.
- Consequence: runs are deterministic at a fixed thread count (item 6), so resubmitting the task file should crash again (inferred, not rerun). The cells stay empty, means are taken over surviving seeds (survivorship), and `summarize.py` pairs over the seed intersection without saying so.
- Fix: in `fit_pairwise`, catch both; on a non-finite MAP retry from a cold `_x0`/previous hyperparameters and otherwise keep the previous model; reject or jitter an EUBO pair closer than 1e-3 before asking the human; write a `failed` record instead of no file; make `summarize.py` print missing seeds per cell. Rerun the joint-kernel methods and `ours_two_phase_fixedhp`.

### 2. `summarize.py` / `plot_regret.py` mix problems — would make reported wave-1 results wrong

- `scripts/summarize.py:28` keys runs by `(lam, method)` → seed; `figures/plot_regret.py:34` does the same. Problem, g, padding and budget are not in the key. Wave 1 writes 5 problems × the same seeds 0–9 into one directory.
- Demonstrated (`c7_summarize_mix.out`): a directory with 6 RE37 logs and 2 real RE34 `pbo_eubo` logs (seeds 0, 7) is reported as "7 runs"; RE34 seed 0 is silently overwritten by RE37 seed 0 and RE34 seed 7 is averaged **into the RE37 row** ("pbo_eubo | 6 (0–7)"), under RE37's `s` and `u_opt`.
- Also `summarize.py:34/41/44`: columns are hard-coded "@20 / @40 / final @60" while wave 1 has budget 100; line 33 needs `bope` seed 0 to exist.
- Fix: group by `task_key` (+ budget), one table/panel per task, assert one problem per group. No rerun needed.

### 3. Output-scale prior box [0.01, 100] binds at both edges — biases every preference method, differently

- `pmpbo/models.py:64-70`: `SmoothedBoxPrior(1e-2, 1e2)` on the output scale. The latent function is utility / s, whose true variance is 83 (RE37, λ=0), 155 (RE37, λ=1), 32–84 (RE33, RE34, RE41) and **16,673 / 59,439 (RE32)** (`c4_structure.out`).
- Upper edge. Refitting the g-model on the logged BOPE comparisons (seed 0): output scale 99.98–100.00, and the evidence profile rises monotonically to the edge and falls off a cliff behind it (−22.96 at 80, −1.25e7 at 150). In instrumented reruns that reproduce the pilot logs exactly, the share of refits ending within 1 % of 100 is 62 % (`pbo_eubo`) and 93 % (`ours_joint`); the g-model of `ours_two_phase` has median output scale 99.98–100.00 in all four instrumented runs.
- This is the cause of the "not converged" fits, not inexact gradients as notes/04 D4 guesses: autograd and finite differences of the Laplace evidence agree to 4 digits (+3.1788 vs +3.1788; −7.7794 vs −7.7794), the MAP residual is 1e-11, and the objective is repeatable to 2e-8. Runs that never reach the edge have 0 abnormal terminations (RE33 PBO: max output scale 62.8, 0 abnormal); with the box widened to 1e4 four PBO runs had 0 abnormal (pilot: 32 per run).
- Slope ≈ 0.24: **shrinkage, not a sign or scale bug.** Flipping winner/loser gives exactly the negated fit (slope −0.421, corr −0.954). The slope rises with the allowed scale (0.07 at output scale 1, 0.18 at 10, 0.39 at 80, 0.53 at 199) and with informative data (60 clean random pairs 0.41; 300 pairs 0.69, still at the edge). So the cap plus near-deterministic comparisons produce it.
- Lower edge (explains pattern a). In `ours_two_phase`, λ=1, the offset a-model's fitted output scale has median **0.01** in seeds 0, 1, 3 (the three examined runs that end on the BOPE floor, 0.096–0.108) and **100.0** in seed 2 (the one run that escapes, 0.011). At 0.01 the a-model is a ≡ 0 and the method is BOPE.
- Not a drop-in fix: widening the box to 1e4 changed PBO's per-seed results (seed 1: 0.0001 → 0.0249; seed 3: 0.0249 → 0.1330) and seed 4 crashed with the non-finite-MAP error of item 1.
- Fix: replace the box by a prior without cliffs, and choose the latent scale deliberately (e.g. set s from sd(U) so sd(U/s) is a few units, or bound the latent range per task); never let the a-kernel scale fall below a fixed fraction of the g scale. Then rerun all preference methods. RE32 is unusable under the current rule (range(U)/s = 9,470–18,126; random pairs answered wrongly 1.2 % of the time).

### 4. Boundary optima + corner-seeking PBO — biases the PBO comparison (benchmark design)

- Cached optima (`c4_structure.out`): coordinates on a bound — RE37 2/4 and 3/4 (λ=0/1), RE32 3/4 and 1/4, RE33 4/4 and 3/4, RE34 5/5 and 5/5, RE41 6/7 and 5/7. The best cube corner has regret 3.5 s / 3.0 s (RE37), 0.2 / 0.5 s (RE32), 0.0 / 0.5 s (RE33), **0.0 / 0.0 s (RE34)**, 2.5 / 1.5 s (RE41), better than 97.5–100 % of random designs.
- Pilot `pbo_eubo`: 65 % (λ=0) and 77 % (λ=1) of EUBO design points are exact corners; only 145 and 106 of 285 pairs are distinct; 47 % and 68 % of recommendations are exact corners. At λ=1 three of five seeds end exactly on corner (1,1,1,0) (regret 0.0249) and one on (1,1,0,0) (0.0363).
- Wave 1 so far (RE37, budget 100, `c9b_*`): the final PBO recommendation is an exact cube corner in 7 of 10 runs at λ=1 (five on (1,1,1,0) at 2.96 s, two on (1,1,0,0) at 4.31 s) and in 5 of 10 at λ=0 (3.50–4.35 s). The three λ=1 runs that are not on a corner are the three good ones (0.0, 0.01, 0.63 s).
- Single-seed PBO runs on the other problems (budget 60, λ=1): RE32 0.36 s, RE33 0.9 s, RE34 2.2 s.
- So PBO's regret measures how good the nearest corner is. Fix: add a trivial "best corner" reference line, and/or use tasks whose optimum is interior (other g, cropped or shifted boxes); state the boundary share of each optimum in the paper.

### 5. Two wave-1 problems cannot show the λ = 1 effect — benchmark design

- BOPE floor = regret under λ=1 of the λ=0 optimum: RE37 0.0948 (11.3 s), RE32 41.7 s, RE41 6.2 s, **RE33 0.5 s, RE34 0.0 s** (same optimum for both λ). On RE33 and RE34 BOPE is optimal at λ=1 by construction. Fix: screen tasks by this number before running.

### 6. Reproducibility — cosmetic, but record it

- Same seed, same thread count → bitwise identical: six reruns (`pbo_eubo` s0, `ours_two_phase` s0, s1, s2, s3, `ours_joint` s0; all λ=1, 1 thread) equal the pilot logs in every query and checkpoint.
- Different thread count → different trajectory: `pbo_eubo` λ=1 s0 with 2 threads diverges at query 10 (same final regret in that run). Wave 1 currently holds logs with `threads = 4` (10, array job) and `threads = 1` (62, node job) in one directory. Statistically harmless; do not expect cross-thread equality.
- Diagnostics do not feed back: `diagnostics=False` gives the identical log.
- Caches: all wave-1 keys are present in `optima.json`, `task_stats.json`, `outcome_ranges.json`, so array tasks only read them (read from code + key listing). Seeding: human RNG `[seed, 7919]`, torch and global numpy seeded in `run()`; no unseeded source found.

### 7. Smaller points

- Outcome normalization uses percentiles from 65,536 true simulations (`problems.py:117-139`). Every simulator method gets it equally and PBO does not use it; a real method would not have it. Document as an assumption.
- Outcome comparisons are between single posterior draws of ĥ, unclipped: 16–23 % of EUBO outcome vectors have a coordinate outside [0, 1]; mean |y − h(x)| = 0.05, max 0.43; |g(y) − g(h(x))| median 1.2 s, max 26 s. Consistent with the spec ("may be predicted").
- Oracle gets 70 direct evaluations of U (110 in wave 1) and recommends the best evaluated design; README says so, the figure's x-label ("human comparisons") does not.
- Recommendation rule (posterior-mean argmax for all preference methods) is not what separates methods: final regret vs best design the method touched — PBO 0.0222 vs 0.0093, ours_joint 0.0278 vs 0.0182, two-phase 0.0828 vs 0.0438, BOPE 0.1015 vs 0.0568 (λ=1).

## What I tried to break and could not

- **Optima** (`c1_*`): 2^18 Sobol points + 2^d corners + 32 L-BFGS-B starts + differential evolution on all 20 non-CTS1 entries. Largest improvement 2.4e-9 (RE32 λ=1, 1.5e-6 s). CTS1 was not checked (not in wave 1). Minimum regret over all pilot checkpoints 2.4e-6; no negative regret in 72 wave-1 logs.
- **Scoring** is on the true U at the true h (`scoring.py:86-94`, read). **Sign**: bocode's RE37 output 0 equals minus the published f1 polynomial exactly at a test point. **λ scaling, padding, held-back split**: tests are real and pass.
- **Leakage**: `core.py` touches `task` only for `simulate`, the scorer and diagnostics (grep). BOPE's 60 queries and labels are identical at λ=0 and λ=1 in all 5 seeds, so nothing of a reaches the BOPE/h/g path. `pbo_eubo` has N_S = 0 and no simulator call on its code path.
- **Human**: over 4,800 logged comparisons, observed "first chosen" rate vs Bradley–Terry probability recomputed from the logs: z = −0.22, −0.11, −0.25, +1.62 (four type × λ cells); labels agree with the true order 95.5–98.5 %. Orientation `(winner, loser)` is right (corr(ĝ, g) = +0.95; flipped data gives −0.95).
- **Budgets**: N_S / N_O / N_D as documented in every log (40/…/… pilot, 60 wave 1; oracle 70 / 110).
- **Joint kernel and offset model**: implemented as specified (read + the existing structure tests); outcome duels at s = 0, design duels at (ĥ(x), x, 1) with ĥ the posterior mean.

## The suspicious pilot patterns

- **(a) Offset two-phase 0.083 vs joint 0.028 at λ=1.** In 4 of 5 seeds the offset run asks exactly the same 60 queries and gets the same labels at λ=1 as at λ=0, so its design comparisons carried no information about a. In the three such seeds I instrumented, the a-kernel output scale sits at the prior's lower edge 0.01. The fixed-hyperparameter variant (scale 1, no collapse) is no better (0.076), so the shrunk frozen offset and the EUBO pairs also matter; the collapse is the proximate mechanism, not the whole story.
- **(b) PBO flat and equal at 40 and 60; λ=0 ≈ λ=1.** Stuck: at λ=1 four of five seeds have bit-identical regret at 40 and 60 and the fifth moves only beyond the third decimal of x; four of the five recommendations are exact cube corners. In seed 0 the hyperparameters are frozen at the output-scale edge from query 25 on and EUBO cycles through corner-vs-incumbent pairs. The two means agree by coincidence: per-seed values differ (λ=0: 0.0313, 0.0092, 0.0014, 0.0366, 0.0295; λ=1: 0.0249, 0.0001, 0.0249, 0.0249, 0.0363); both are averages of best-corner regrets.
- **(c) BOPE 0.1015 ± 0.0018.** A true floor: the exact λ=0 optimum has regret 0.0948 under λ=1, and BOPE's recommendations are near that point in all seeds (x ≈ (0.32–0.40, 0.86–1.0, 0, 0)), still moving slightly (2–5 distinct recommendations after 40).
- **(d) Identical regret at 20.** By design: `bope`, `ours_two_phase`, `ours_two_phase_fixedhp`, `separate_sum` share the code path and seed and have identical first 30 queries in every seed. `ours_joint`'s 0.0035 at λ=0 is a coincidence of the mean (per-seed values differ; SE 0.0015 vs 0.0022).
- **(e) Interleaved vs two-phase joint.** At 60 comparisons the paired differences are noise: λ=1 −0.0123 ± 0.0157 (3/5), λ=0 +0.0025 ± 0.0015 (2/5 better). The only solid difference is at 20 comparisons at λ=1 (−0.080 ± 0.008, 5/5), which is scheduling: interleaved has 10 design comparisons by then, two-phase has none.

## Tests

48 pass in 113 s. None is tautological in a harmful way; `test_sign_convention_and_normalization` only checks monotonicity of an affine map plus `raw ≤ 0` and would not catch a wrong sign in bocode (I checked that separately). Untested and relevant here: a comparison pair closer than 1e-4 (item 1); a non-finite MAP inside the engine (item 1); latent scales of the size the experiments use (all model tests have latent sd of 1–5, so neither prior edge is reached); `summarize.py` / `plot_regret.py` on a multi-problem directory (item 2); thread-count invariance; label → `(winner, loser)` encoding through `Engine` (correct, but only tested inside `fit_pairwise`); a spy test that `pbo_eubo` never calls `task.simulate`/`task.h`; diagnostics on/off equality.

## What must be rerun

| Method | Wave-1 logs as they stand | After fixes |
| --- | --- | --- |
| oracle | usable | – |
| bope | usable (shrunk ĝ from item 3 affects its quality, not validity) | rerun with item 3 fixed for a like-for-like table |
| pbo_eubo | numbers valid, interpretation needs item 4 | rerun with item 3; add corner reference |
| ours_two_phase, separate_sum | valid runs of a model whose a-scale collapses | rerun with item 3 |
| ours_two_phase_fixedhp | has a crashed seed (item 1) | rerun with items 1, 3 |
| ours_joint, ours_joint_interleaved, sim_design_composite | crashed seeds (item 1) | rerun with items 1, 3 |

Not checked: CTS1 optimum; padded-dimension runs; `sim_noise`, tie and flip options beyond the existing tests; which wave-1 configurations the 5 crashes belong to (the node log had not printed its `FAILED:` lines yet).
