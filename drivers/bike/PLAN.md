# BIKE (BikeBench frame) — plan, frozen before any method run

Entries are timestamped and append-only; later sections never edit earlier ones.

## [2026-12-02 16:43 PST] Part A — fixed before the box check, screening, or any method run

**Source.** BikeBench repo commit 0198754f1c157778519461eed92f6dbd25f1fb1b. The code has no licence: do not redistribute.
- Evaluators run only on compute nodes, in env `envs/bikebench`.
- Exported module `external/bikebench/export/bike_f.pt`, sha256 `f7b09c999e66aa1fb346a9bfaec5fa9e89b9d13e946d0780ef92260a6bb396ce`.
- Spec in `bike_spec.json`. Export and verification: `export_bike.py`, `check_prefbo_load.py`, `step1.log`.
- Checkpoint-1 review: `review1/review.log`.

**Design variables (d = 48).** The 52 continuous BikeBench parameters minus the 4 count parameters (cogs, chainrings, front/rear spoke counts).
- Order: x0 = Saddle height, x1 = Stack, x2 = CS textfield (the only usability inputs), then the rest in `bike_bench_columns` order.
- Everything else is fixed at the reference bike: categoricals, booleans, counts.
- Which variables reach which outputs (reviewer, checkpoint 1):
  - 12 reach only the geometric checks, not outputs 0–7: Seatpost LENGTH, FORK0R, the 4 wheel/rim diameters, Wheel cut, RGB, both SBLADEW, Saddle length.
  - Saddle height reaches only usability.
  - RGB reaches nothing (inert).
  - All 48 are kept as design variables, by decision.

**Reference bike.** bike_bench train row with index label 1709 (positional 2416). Rule:
1. Filter: pass all 31 geometric checks, validity ≤ −0.25, both SF ≥ 1.5, every variable inside [q01, q99].
2. Pick the bike with the smallest Σ((x − median)/(q99 − q01))².
- The rule was applied before any problem or method number existed. 3 candidates qualified.
- Reference values: SF 2.59 (planar) and 2.05 (eccentric); validity −0.49998; usability score 0.296; mass 3.38 kg.
- 8 of the 48 reference values lie exactly at q01 or q99, so their box is one-sided.

**Safety-factor semantics (coordinator decision 1).** BikeBench code semantics apply everywhere: the KS outcome, screening and reporting.
- Constraint column c = 1 − SF; feasible iff c ≤ 0, i.e. SF ≥ 1.
- These match the paper's quoted failure rates (95 % / 81 %).
- SF ≥ 1.5 was only a selection margin for the reference bike.

**Box.** box_j = [max(q01_j, ref_j − w·(q99_j − q01_j)), min(q99_j, ref_j + w·(q99_j − q01_j))]. x01 ∈ [0,1]^48 maps linearly onto the box.
- q01/q99 are pandas quantiles over the bike_bench train set (3,036 bikes).
- w is the largest value in {0.05, 0.1, 0.15, 0.2, 0.3} for which ≥ 90 % of a scrambled Sobol sample of the box passes all 31 geometric checks and the validity model (≤ 0).
  - Sobol sample: 2^14 points, seed 20261202. Script: `box_check.py`.
  - Safety factors are not part of this rule.
- If no w reaches 90 %: STOP and report. The rule is not changed.

**Measured outcomes h (larger is better, m = 4), raw values:**
- y0 = −mass (kg)
- y1 = −planar compliance score
- y2 = −transverse compliance score
- y3 = −KS50(c_planar, c_eccentric), where KS_ρ(c) = max c + log Σ exp(ρ(c_i − max c)) / ρ and ρ = 50 (as MOPTA08 and the trusses).
  - c = 1 − SF is already O(1) (dataset range about −2 … 1), so it is used unscaled.
  - KS − max c ≤ log 2 / 50 = 0.014.
- The eccentric compliance (test R² 0.55, the weakest output) is not in h, per the brief.

**Held-back output (5th raw output, a):** y4 = −usability score. BikeBench's score is clip(1 − model, 0, 1), and the model is trained on averaged human ratings of usability.
- Sign check (code): BikeBench's scoring minimises every objective, including the usability score (`benchmarking/scoring.py` hypervolume, "normalize for MINIMIZATION"). So larger −score means more usable.
- The paper's label wording ("looks easy to use") has not been checked by me.

**Normalisation.** The package rule, as MOPTA08: 0.5th / 99.5th percentile of each raw output over the fixed 2^16 Sobol range sample (RANGE_SEED), not clipped.

**Precision.** The module is float32 inside. `bike_problem` casts x to float32 inside autograd (`z.float()`) and the outputs back to float64; gradients flow (coordinator decision 2).
- Outputs depend on batch size at the float32 rounding level, ~1e-6 of the across-design sd (checkpoint-1 review).

**Task.** `--problem BIKE --g chebyshev --a held_back --held-back -1 --a-coords 0 1 2 --target-err 0.3`.
- a_raw = the normalised held-back output (`hidden.a_held_back`).
- a_coords is used only by `*_knownS` methods (S = {0, 1, 2}) and is part of the task key.

**λ and screening (as test problems / MOPTA08).** `screen_v5.screen_one("BIKE", "chebyshev", "held_back", (0, 1, 2), None, None, n=2**14)`, unchanged code, cwd = the work copy, default TaskConfig (held_back = −1).
- λ is found by bisection so that ignoring a costs 10 noise scales, r3-rounded.
- Pass rule (notes/47 §3): λ matched, and fails ⊆ {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}.
- The MOPTA08 amendment (cached-optimum check reported, not used) is NOT applied. If only that check fails, I report it and stop.
- No fallback cell exists (a_coords is forced by the usability inputs). If screening fails: STOP and report; no tuning.

**Code.** New work copies, made by `cp -a`:
- `workcopies/v8_mopta08` → `workcopies/v11_bike`
- `workcopies/v8_mopta08_btr` → `workcopies/v11_bike_btr`
- The only additions in each: `pmpbo/bike_problem.py` and a lazy `ENG["BIKE"]` in `pmpbo/eng_problems.py`. Verified by `diff -r`.

**Runs (after Part B is appended).**
- Smoke: ours_v3_knownS and pbo_v3, seed 0, budget 10, debug node. Never analysed.
- Full run: seeds 0–9, budget 100, checkpoint-every 10, `--threads 1`, via `drivers/node_run.sh` (NPAR ≈ 120), 1–2 regular nodes.
- Methods:
  - v11_bike: ours_v3_knownS, ours_v3, sim_design_composite_v3_knownS, sim_design_composite_v3, pbo_v3_knownS, pbo_v3.
  - v11_bike_btr: bope, bope_then_refine_knownS, bope_then_refine, residual_two_phase_lin_knownS, residual_two_phase_lin, residual_two_phase_trueg_knownS, residual_two_phase_trueg.
- Report: final regret / noise_scale_s, mean ± SE over 10 seeds, plus the g∘h and a split.
  - Paired differences: MOCHI-Joint (ours_v3_knownS) vs PBO (pbo_v3_knownS), and vs MOCHI-Staged (bope_then_refine_knownS); also without S.

## [2026-12-02 16:46 PST] Part B: box result (method-free; box_check.py, box_check.log, box_check.json sha256 e510af23…)

Share of the Sobol sample (2^14) passing all 31 geometric checks and the validity model, for each w:

| w | pass rate |
|---|---|
| 0.05 | 0.994 |
| 0.1 | 0.847 |
| 0.15 | 0.602 |
| 0.2 | 0.428 |
| 0.3 | 0.251 |

**Chosen w = 0.05.**

- At w = 0.05, every sampled design has SF ≥ 1 on both constraints. Only 0.6 % fail a geometric check ("Foot Collides With Front Wheel").
- 8 coordinates are one-sided at w = 0.05 (the reference value sits at q01 or q99).

**Code.**

- bike_problem.py: BOX_W = 0.05, sha256 080677b01a9ff6b590ef81399262aa9e91e8bed998079e58621a928d6822da7b. The file is identical in both copies.
- `diff -r` of v8_mopta08 against v11_bike, and of v8_mopta08_btr against v11_bike_btr, shows only:
  - the new file pmpbo/bike_problem.py;
  - 9 appended lines in pmpbo/eng_problems.py (the lazy ENG["BIKE"]).
- Screening driver: screen_bike.py.

## [2026-12-02 16:48 PST] Part C: screening result. BIKE FAILS, so the work STOPS here (no smoke run, no full run)

**Screening run.** screen_bike.py was run in work copy v11_bike.

- Job 62461497, debug queue. Code version 1477c71b51894454.
- Output: step2.log and screen_rows.json; the optima are in screen_rows_optima.json.

**Screening row**

| Item | Value |
|---|---|
| λ | 2.53 (matched) |
| cost_s (regret of ignoring a) | 10.62 s |
| best corner (bound) | **1.11 s**, below the 4 s threshold, so this check FAILS |
| sd(U)/s | 5.40 |
| centre | 26.1 s |
| uopt_check_s | −0.044 (cached optimum not beaten) |
| near-maximiser cost | 0.09 to 16.3 s (fails; this check is allowed to fail) |
| noise scale s | 0.02117 |
| c_a | 0.188 |
| optimum coordinates on the boundary | 27 of 48 |

- fails = ["min cost over near-maximisers >= 3 s", "best corner (bound) >= 4 s"].
- prereg_pass = false. It is also false under the MOPTA08 amendment.

**Refutation attempt** (refute_corner.py, job 62461588, refute_corner.json). The failure is confirmed, not an artefact.

- An independent random-vertex search with greedy flips found vertices with regret 1.11 s (seed 1) and 0.94 s (seed 2).
- Re-evaluating those vertices at batch size 1 gives identical numbers.
- Rounding the optimum to the nearest vertex gives 1.73 s.
- The best vertices pass every geometric check and have SF of about 3.

**Method-free observations** (reported only; they decide nothing):

- Over the range sample, KS − max c ≤ 0.013.
- In the w = 0.05 box, all designs have SF ≥ 1.
- The FD and autograd directional derivatives agree to about 1 %. The FD step of 1e-3 sits on ReLU kinks.
- The λ = 0 optimum passes every check.
- The λ* optimum fails 1 geometric check. The task's U does not see the geometric checks.

**Likely reason (not tested).** With w = 0.05 the box is small, so the outputs are nearly monotone in many variables. The optimum then sits on the boundary, and cube vertices come close to it.

Per the plan, no rule is changed and nothing is tuned. Waiting for the coordinator.

## [2026-12-02 16:55 PST] Part D: Amendment (decided 2026-12-02 after the Part C screening failed; no method has run)

The coordinator decided this amendment and the user approved it. It is the only amendment. Nothing below has been computed yet. It is applied mechanically.

1. **Box.** w = 0.10, fixed, with no search. The construction is unchanged: ref ± 0.10·(q99 − q01), clipped to [q01, q99].
   - The Part B rule (90 % of designs must pass) no longer applies.
   - At w = 0.10, 84.7 % of the Part B Sobol sample passed geometry plus validity.
2. **Measured outcomes h, m = 5** (larger is better), in this order:
   - −mass;
   - −planar compliance;
   - −transverse compliance;
   - −KS50(c_planar, c_eccentric), with c = 1 − SF as before;
   - NEW: −geometric violation = −Σ_i τ·softplus(c̃_i/τ), with τ = 0.05, over the 31 geometric checks.
   - The held-back usability output stays as the 6th raw output (m_total = 6, held_back = −1).
   - Details of the geometric-violation term:
     - **Sign convention (read from BikeBench code):** each check returns a continuous margin. c_i > 0 means violated. A design is feasible iff c_i ≤ 0 (scoring.py: feasible iff all constraints ≤ 0).
     - Examples: SaddleHeightTooSmall = 100 − saddle height. TubeWallThicknessExceedsRadius = Σ clamp_min(thk − dia/2, 0), which is ≥ 0 and equals 0 when valid.
     - **Scaling:** c̃_i = c_i / sd_i. sd_i is the sd of c_i over the package's fixed Sobol range sample (2^16 points, RANGE_SEED) in the new box. sd_i is stored with the outcome ranges.
     - **Implementation detail (decided here, before computation):** a check with sd_i = 0 over the range sample is constant in the box. It cannot change any comparison, so it is left out of the sum. The record lists those checks and confirms each constant is ≤ 0.
   - The validity-model output is not included.
   - All five outcomes are normalised by the 0.5 / 99.5 percentile rule.
3. **Unchanged:** a (−usability score, held back), a_coords 0 1 2, g = chebyshev, target-err 0.3, and λ by the same bisection.
4. **Screening:** the same rule and code. Original rule (notes/47 §3) decides; the MOPTA08-amended verdict is also reported. One try only: if BIKE fails again, record "BIKE dropped", STOP, and do not amend further.
5. **Also report (method-free):**
   - the share of the box passing all 31 geometric checks;
   - whether the U optimum passes all 31 checks and has SF ≥ 1;
   - the best-corner regret;
   - corr(usability, each of the 5 outcomes).
- **Code:** only bike_problem.py changes, identical in both work copies. The diff against v8 must still show only bike_problem.py plus the ENG registration.
- **Caches:** the old Part C BIKE entries (box 0.05, m = 4) are stale. They are moved out of v11_bike/pmpbo/data/{outcome_ranges,task_stats,optima,refs}.json into drivers/bike/partC_caches_archive.json before any new computation. The range entry carries box_w and "amendment": "D"; bike_problem refuses a cached range entry without these.

### [2026-12-02 16:56 PST] Part D addendum: an extra pass condition, part of the same amendment

This was added by the coordinator before any Part D number existed.

**Extra pass condition.** BIKE also FAILS if the U optimum does not pass all 31 geometric checks AND both SF ≥ 1.
- The U optimum here is the package's cached optimum (get_optimum) at the matched λ.
- If BIKE fails on this condition, it is dropped with no further amendment.
- Rationale: the geometric outcome is only a soft penalty, and a broken bike must not be optimal.

**Also reported (method-free):** the best U among designs that pass every check, against the best U among designs that fail at least one check, both in noise scales relative to u_opt.
- "Pass every check" means all 31 geometric checks plus SF ≥ 1.
- The designs are the package optimiser's multi-start endpoints (re-run from the same starts with the same settings) plus the fixed Sobol range sample (2^16).
- This replaces nothing; the item 5 reports still apply.

**Verdict.** pass = (original notes/47 §3 rule) AND (U optimum passes all 31 checks and SF ≥ 1).

## [2026-12-02 17:01 PST] Part E: Part D screening result. BIKE PASSES (verdict = original rule AND the addendum condition)

**Code.** bike_problem.py sha256 71b419dff5ef17ee9602efd4cba556704b74f8315bd16bb82ecd00714f5ff2b6, identical in both copies.
- Code versions: v11_bike **633a6ef5ae67f135**, v11_bike_btr **c16b800cfe151950**.
- `diff -r --exclude=data --exclude=__pycache__` against v8_mopta08 / v8_mopta08_btr shows only bike_problem.py and the ENG registration.
- The stale Part C caches are archived in partC_caches_archive.json.

**Run.** Job 62461938, debug queue. Script screen_bike_D.py; logs and results in step2D.log, screen_rows_D.json and screen_rows_D_optima.json.

**Problem checks**
- The reference bike run through the problem matches bike_spec to 4.8e-7. That gap is the known batch-size effect.
- Gradients are finite at 64 Sobol points.
- Autograd and FD directional derivatives agree within 1 % for outputs 0–4 and within 9 % for usability (FD step on ReLU kinks).
- KS − max c ≤ 0.014.
- Geometric sd_i is stored with the ranges.
  - Two checks have sd = 0 and are excluded: index 18, "Rear Wheel Cutout Severs Seat Tube", and index 23, "Tube Wall Thickness Exceeds Radius".
  - The code verified they are ≤ 0 throughout the sample.
  - Index j means output column 8 + j, i.e. output_names[8 + j] in bike_spec.
- The normalised geometric outcome sits near its maximum for most designs: 86 % of the box is above 0.95. That is expected, because satisfied checks give ≈ 0 penalty.

**Screening row** (original rule: PASS)

| Quantity | Value |
|---|---|
| λ | **2.25** (matched) |
| cost_s | 10.30 |
| best corner (bound) | 7.89 s |
| sd(U)/s | 7.69 |
| centre | 21.9 s |
| uopt_check_s | −0.263 |
| near-maximiser cost | 2.33 to 32.4 s |
| s | 0.011336594464013292 |
| c_a | 0.155 |
| optimum coordinates on the boundary | 26 of 48 |

- fails = ["min cost over near-maximisers >= 3 s"], which is allowed.
- prereg_pass = true. The MOPTA08-amended rule also passes.

**Addendum condition: PASS.** The λ = 2.25 cached optimum passes all 31 geometric checks, has SF 3.37 (planar) and 3.40 (eccentric), validity −0.5 and usability score 0.161.
- 24 of 24 optimiser endpoints pass every check.
- Best passing design: regret 0.000 s (an optimiser endpoint).
- Best failing design: regret 5.10 s (from the optimiser's Sobol sample).

**Item-5 reports**
- 84.8 % of the box passes all 31 geometric checks (range sample, 2^16).
- 88.9 % of the box has both SF ≥ 1.
- 75.5 % of the box passes everything.
- corr(usability score, outcome), Pearson / Spearman:

| Outcome | Pearson | Spearman |
|---|---|---|
| −mass | −0.10 | −0.09 |
| −planar | −0.03 | −0.05 |
| −transverse | −0.10 | −0.09 |
| −KS | −0.01 | −0.02 |
| −geometric violation | +0.22 | +0.31 |

- Correlation of the normalised outcomes −planar and −KS is 0.94, so they overlap.

**Refutation of the corner number** (refute_corner_D.py, job 62462113, refute_corner_D.json). It holds.
- Independent vertex searches, seeds 1–4: best vertex regret 7.49, 7.49, 7.52, 7.62 s. Re-evaluation at batch size 1 gives the same numbers.
- Their g∘h part is only 0.10–0.23 s; their a part is 7.38 s.
- Rounding the optimum to the nearest vertex gives 20.4 s.

**Cross-copy check**
- v11_bike_btr computed its own ranges, which were identical.
- Its noise scale s differed in the 16th digit (0.011336594464013298 vs …292). The cause is thread count in a float reduction: the screen ran with 1 thread, the check with the default.
- To make both copies use bit-identical task numbers, v11_bike's BIKE entries (ranges, stats, optima at λ = 0 and 2.25, refs) were copied into v11_bike_btr/pmpbo/data. They are verified identical.

**Task line for all runs:** `--problem BIKE --g chebyshev --a held_back --held-back -1 --a-coords 0 1 2 --lam 2.25 --target-err 0.3`
