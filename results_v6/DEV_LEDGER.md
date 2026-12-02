# DEV_LEDGER — method v4 development (results_v6; append-only)

Rules: entries are appended, never edited or deleted; corrections are new entries. Every development run or batch gets an
entry BEFORE it starts (what, why, expectation) and a result entry AFTER it ends (also when it crashed or looked bad).
Every log under results_v6/ and /pscratch/sd/i/istewart/prefbo_runs/v6_dev_<round>/ is traceable to an entry.

## Entry 0 — 2026-11-30 19:43:23 — acknowledgement of the binding rules (manager brief, round "v4")
1. This ledger is append-only; before/after entries for every run or batch.
2. Development ONLY on RE37 (chebyshev, bump on 0–2; native d = 4, lifted d = 20, 50). Nothing is run on RE33, RE34, RE35,
   RE41, RE42, RE61 (spent held-out problems of v3) nor on the fresh problems another agent is screening (notes/33).
   Held-out logs of v3 may be READ (already spent); they are not used to select any v4 setting.
3. At most THREE design rounds; expectations and the action per outcome stated at each round's start.
   Development criterion, fixed by the manager now (copied verbatim in substance):
   NOT told S, d = 50, 10 seeds paired: v4 beats (a) pbo_v3 by >= 2 s and (b) the better of residual_two_phase_trueg /
   residual_two_phase_lin (code v2_584c521_baselines3; not told S) by >= 0.5 s, each >= 2 SE; and v4 told S is not worse
   than ours_v3_knownS by more than 0.3 s. T2: at 20 comparisons v4 within 0.5 s of the best proxy baseline, without losing
   at 100.
4. Every free setting tabulated (value, how chosen, runs; "selected on dev" marked); baselines get the same number of tuning
   tries for corresponding knobs.
5. The development result is selected and not evidence; number of variants, runs and spread reported.
6. Code: new copy /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev/ from v5_R3 (v5_R3 and other copies never
   edited); existing methods must reproduce logged queries; results to results_v6/; freeze with hash here and predictions
   in notes/34_method_v4.md.
Compute: login node <= 2 single-thread processes, <= ~60 CPU-min total for tests/smoke/timing; ten-seed batches go to the
manager as task files (node_run.sh), outputs /pscratch/sd/i/istewart/prefbo_runs/v6_dev_<round>/.

## Entry 1 — 2026-11-30 19:45:42 — setup + log-only diagnosis (no method run)
- Code copy: /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev = cp -a v5_R3, plus the ported baseline modules,
  their tests and the data caches of v2_584c521_baselines3 (which is itself v5_R3 + those files; caches: one extra key
  each, all common entries identical). Package hash of v6_dev now **a7c52214b133bf5b** = hash of v2_584c521_baselines3;
  `diff -r` v6_dev vs baselines3 is empty. So pbo_v3 / ours_v3 / *_knownS (v5_R3, e450d3c6…) and the residual baselines
  run from ONE code dir; the v5 methods are untouched (identity is re-checked by a rerun before any batch).
- analysis/d1_saas_logs.py (+ .out): reading the round-3 sparse logs (v5_R3_dev, RE37 only). Done; result in entry 2.
- BEFORE: analysis/d2_refit.py — model rebuild from the logs of ours_v3_sparse, RE37 L50, at comparisons 40 and 100
  (no query to the simulated human, no method run): (i) refit the SAAS-MAP model with 500 iterations from the logged
  theta and from an "S switched on" start; compare penalised evidences; (ii) fit the known-S kernel with the TRUE S and
  with 5 random 3-sets; does the data already rank the true S first? Purpose: decide between "inference failure" and
  "data not informative about S". Expectation: tau collapses to its bound in every refit (MAP degeneracy); the true S has
  the best evidence of the 6 sets in most seeds at 100 but not at 40.

## Entry 2 — 2026-11-30 19:51:53 — AFTER entry 1 (log-only diagnosis; no method run)
d1_saas_logs.out (lengthscale < 5 = "active"; RE37 lifted, round-3 logs):
- d = 50: ours_v3_sparse has all 3 a-coordinates active at the end in 3/10 runs (a part 0.19 s in those, 4.88 s in the
  other 7); sim_design_v3_sparse 8/10, pbo_v3_sparse 8/10. Mean S-coordinates active by checkpoint (ours): 0.0, 0.3, 0.6,
  0.8, 0.9, 1.5, 1.6, 1.9, 1.9, 2.1; spurious active variables 3–4 at every checkpoint after 10. tau at its lower bound
  1e-3 at the end of EVERY run (30/30 at d = 50, 30/30 at d = 20). d = 20: all three found in 10/10 for every sparse arm.
d2_refit.out (model rebuilt from ours_v3_sparse d = 50 logs at comparisons 40 and 100, 10 seeds = 20 rebuilds, ~2 CPU-min):
- Iteration limit is NOT the cause: refitting from the logged hyperparameters with 500 instead of 60 iterations returns
  the identical optimum in 20/20 (nlp unchanged to 0.01).
- The MAP objective is degenerate / prefers overfitting: tau -> lower bound in 20/20 refits; the MAP from an "S switched
  on" start has a WORSE SAAS objective than the logged denser wrong solution in 14/20 (e.g. seed 5 at 100: 45.2 with
  8 active variables vs 55.0 with exactly S), better in 6/20 (a local optimum the optimiser did not leave).
- The data are informative about S: the known-S kernel with the TRUE S beats each of 5 random 3-sets in penalised
  evidence in 20/20 rebuilds (margin to the best random set at 40 comparisons 0.2–6.4 nats, median ~4; at 100: 13–24).
Conclusion of the diagnosis: the failure is the INFERENCE (MAP of a hierarchical shrinkage prior: the global scale
collapses, the per-variable prior becomes flat, 50 free lengthscales are fitted by type-II ML), not the iteration cap and
not the information in the duels. Not the confound in the ordinary sense either: designs differ along the 47-dim null
space of the outcome map, so duels between designs of near-equal ĝ∘ĥ already carry a-information.
d3_early.out (early budget, existing logs, d = 50): ours_v3_knownS 23.9 / 8.05 / 5.57 s at 10 / 20 / 30 comparisons; at 20
its regret is 0.68 (g∘h) + 7.38 (a) with N_O = 9 -> the early gap is the a part (too few design duels early), not g.
residual_two_phase_trueg_knownS (baselines dev logs, 3 seeds): 5.0 / 2.35 / 0.44. sim_design_v3_knownS at 20: 9.51 =
3.15 + 6.36 (design duels without unconfounded g are slow too).

## Entry 3 — 2026-11-30 19:52:08 — BEFORE: offline check of the selection procedure on logged duels (no method run)
New code in v6_dev (not yet used by any method): methods/select_S.py (stepwise forward/backward selection of S by penalised
Laplace evidence of the round-3 known-S kernel, BIC charge kappa = 0.5 log n_D per coordinate, a priori) and a guard in
laplace.Kern for |S| = 0. analysis/d4_select_offline.py applies select_S to the duel data rebuilt from existing logs
(ours_v3_sparse and ours_v3, lifted RE37 d = 50, 10 seeds each) at comparisons 20, 30, 40, 60, 100, carrying S forward from
one comparison count to the next (as a method would). Measures: exact recovery of {0,1,2}, false/missed coordinates, time.
Expectation: exact recovery in >= 7/10 by 40 comparisons and >= 9/10 by 60, <= 1 false coordinate; ~5–20 s per call at d = 50.
Outcome rules (fixed now): if recovery by 40 is >= 7/10, round 1 uses this procedure as is with the ordinary v3 pair rule;
if it is < 5/10, round 1 adds dedicated screening duels (outcome-matched pairs) before relying on it.

## Entry 4 — 2026-11-30 19:54:44 — partial result of entry 3 + BEFORE: offline choice of the inclusion charge (selection on dev)
Partial result (seed 4 of ours_v3_sparse only, 5 calls, ~1 CPU-min): with kappa = BIC the greedy path is {6} @20,
{6,17} @30, {1} @40, {0,2} @60, {0,1,2} @100 — exact only at 100. Full fits of fixed sets on the same data (seed 4): penalised
evidence of the whole a-part (empty -> true S) is only 0.0 / 4.2 / 12.0 nats at 20 / 40 / 60 comparisons, so with a BIC
charge (3 x 1.7 at 40) the empty set is preferred at 40 and the third coordinate (gain 1.35 < 1.96) is refused at 60.
The charge kappa is therefore a consequential free setting. Two values, both standard information criteria, are compared
offline (no method run): BIC (0.5 log n_D; the a-priori choice) and AIC (1 per coordinate). Data: rebuilt duels of
ours_v3 (dense v3 kernel) and ours_v3_sparse, d = 50, seeds 0–9, comparisons 40, 60, 100 (S carried forward), max_moves 5.
Decision rule (fixed now): the value with more exact recoveries of {0,1,2} summed over both arms and the three comparison
counts is used; ties -> BIC. The same value is used by every v4 arm (pbo_v4, sim_design_v4 included). Marked "selected on
dev, 2 candidates" in the settings table. Expectation: AIC wins at 40/60; both near-equal at 100.

## Entry 5 — 2026-11-30 20:08:32 — AFTER entries 3/4 (offline selection checks; no method run; ~25 CPU-min on 2 processes)
analysis/d5_kappa_offline.out (S-only family, greedy, S carried forward; exact recoveries of {0,1,2} out of 10):
  ours_v3 data:        BIC 1 / 2 / 5 at 40 / 60 / 100;  AIC 2 / 3 / 8
  ours_v3_sparse data: BIC 0 / 1 / 4;                   AIC 0 / 3 / 4
  totals BIC 13, AIC 20 -> by the rule of entry 4: **kappa = 1 (AIC), selected on dev, 2 candidates.** (Entry 3's single-seed
  look is part of this.) Missed coordinates dominate (missed 17–23 at 40 vs false 4–6).
Against entry 3's expectation (>= 7/10 by 40): FAILED — 0–2/10 by 40, at most 3/10 by 60. Selection from ordinary duels is slow
because the duel data carry little evidence about S before ~60 comparisons (entry 4: 4 nats at 40 for seed 4).
-> By the rule fixed in entry 3 (recovery by 40 < 5/10), round 1 ADDS DEDICATED SCREENING DUELS (simulator-matched pairs).
Design decision recorded before any v4 run (amendment to entry 3's plan, stated now): the model family is not the S-only
family of select_S.py but "focused component on S_hat + diffuse v3 component on the remaining coordinates" (methods/v4.py),
because with S_hat empty the S-only family ignores a, which is the worst early behaviour in the existing logs (ours_v3_sparse
16.5 s vs ours_v3 10.9 s at 20 comparisons, d = 50); with S_hat empty the new family IS the v3 kernel. Candidates per revision:
the 5 coordinates with the shortest lengthscale in the diffuse component (its ARD ranking). select_S.py is kept only as the
tool of the offline analysis.

## Entry 6 — 2026-11-30 20:10:17 — code for round 1 written; BEFORE: tests, identity reruns, smoke/timing (login node)
v6_dev package hash now **bc21adf912999b37**. Added: methods/v4.py (V4Engine, Kern4), methods/select_S.py (offline tool), MethodConfig
fields (ka_select, sel_every 5, sel_cand 5, sel_moves 3, sel_maxiter 20, sel_kappa 1.0, n_screen, g_proxy, interleave; all
defaults reproduce v3), two backward-compatible hooks in laplace.py (prior mean may also belong to the 'y' component; kernels may
bring their own row-wise cross term), registry entries ours_v4, sim_design_composite_v4, pbo_v4, ours_v4e,
sim_design_composite_v4e, ours_v4e_knownS, ours_v4_nosel (test only), tests/test_v4.py.
Screening duels (n_screen = 10, a priori; |G| = D/2; outcome-matching L-BFGS 100 iterations): the first 10 design duels compare the
round's maximiser x_hat with a copy whose random half G of coordinates is refitted so that the outcome model predicts the same
outcomes -> the answer is about a and about coordinates in G only, whatever g is. Needs a simulator and D/2 > m (inactive at
native d = 4 and for pbo).
test_v4.py: 14 passed (46 s): Kern4 with empty S equals the v3 joint kernel / the plain pbo kernel (values, diag, cross, prior);
told-S layout equals v3 known-S; ours_v4 without selection reproduces ours_v3 query for query (native, budget 8); pbo_v4
without selection reproduces pbo_v3 (budget 10); all six arms run; stage-1 interleaving alternates; no read of a_coords
outside the told-S branch.
Now (<= 2 processes): (A) pytest test_v2.py + test_v3.py + test_baselines3.py; identity reruns from v6_dev of logged runs:
pbo_v3 L50 s0 (results_v5/dev_r1), ours_v3_knownS L20 s0 (v5_R3_dev), residual_two_phase_lin native s0 (suite_baselines, same
dev task) -> results_v6/identity/. (B) smoke+timing of ours_v4 and ours_v4e at d = 50 seed 0, budget 100, with /usr/bin/time
-> results_v6/timing/ (seed 0 of the round-1 batch; the batch reruns it; NOT a result). Nothing is selected from these.

## Entry 7 — 2026-11-30 20:26:51 — AFTER entry 6 (tests, identity, smoke/timing) + fixes found in the smoke runs
- pytest test_v2 + test_v3 + test_baselines3: 58 passed (167 s; identity/pytest.log). test_v4: 14 -> 19 passed after the additions below.
- Identity (results_v6/identity/): pbo_v3 L50 s0 (vs dev_r1, hash 0bd6…), ours_v3_knownS L20 s0 (vs v5_R3_dev, e450…) and
  residual_two_phase_lin native s0 (vs suite_baselines, 86f9…) rerun from v6_dev (bc21adf9…): every query, label, schedule and
  checkpoint regret IDENTICAL in all three.
- Timing/smoke d = 50 seed 0 budget 100 (NOT results; the batch reruns them): ours_v4 355 s wall, 0.92 GB; regret 7.01 s
  (= 1.36 + 5.65), S_hat at the end {0,2,7,34}: coordinate 1 never among the 5 ranked candidates except twice; revisions
  flip-flop with gains of 0.1–1.5 nats (spurious 17, 20, 34, 43 enter and leave). ours_v4e 247 s, 0.89 GB: BUG in the
  proxy scale rule — c0 = 2/sd(p over the initial simulations) = 83 because at d = 50 random designs have outcomes near the
  centre (sd 0.024); the marginalised proxy variance then kept u_O ~ 26 > tau_O for the whole run (stage 1 never ended,
  N_O = cap 50, regret 18.1 s). FIX (before any batch): sd of p over the normalised outcome cube [0,1]^m (public ranges) ->
  c0 = 9.8 at m = 2. Re-smoke (budget 40, results_v6/debug/): stage 1 ends after 7 outcome duels; regret 8.8 / 9.7 s at 10 / 20;
  S_hat carries 6–8 coordinates (mostly spurious) under family A.
- Because family A's revisions look noisy in this one run, a second T1 variant is added to round 1 (both stated now, before
  any batch): **family B ('switch')** = the v3 kernel while S_hat is empty and the focused-only kernel on S_hat afterwards,
  scored within the focused-only family over ALL coordinates (exactly the procedure checked offline in entry 5).
  ours_v4B smoke at d = 20, budget 30: runs (68 s, 0.6 GB); not a result.
- v6_dev package hash **7b62b23d37b52eb2**; frozen copy for round 1: code_snapshots/v6_dev_r1 (same hash; write-protected).

## Entry 8 — 2026-11-30 20:26:51 — BEFORE: DESIGN ROUND 1 (node batch, development problem only)
Code: /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev_r1, hash 7b62b23d37b52eb2. Task file results_v6/tasks/r1_dev.tasks,
130 runs: lifted RE37 d = 50 (lambda 3.12), budget 100, checkpoints every 10, seeds 0–9, arms:
  T1 family A: ours_v4, sim_design_composite_v4, pbo_v4 | family B: ours_v4B, sim_design_composite_v4B, pbo_v4B
  T1+T2 ('e' = proxy prior of g + interleaved stage 1; sim_design gets the proxy only): ours_v4e, ours_v4Be, sim_design_composite_v4e,
  sim_design_composite_v4Be | told S + T2: ours_v4e_knownS | criterion baselines, not told S: residual_two_phase_trueg, residual_two_phase_lin.
  Existing logs reused (identity shown in entry 7): ours_v3, pbo_v3, sim_design_composite_v3, ours_v3_knownS (seeds 0–9, d = 50).
Settings of every v4 arm: sel_every 5, sel_cand 5 (A only; B: all), sel_moves 3, sel_maxiter 20, kappa 1.0 (selected on dev,
entry 5), n_screen 10, |G| = D/2, proxy c0 = 2 / sd(p on [0,1]^m) with c ~ N(c0, c0^2); everything else = v3.
Outputs: /pscratch/sd/i/istewart/prefbo_runs/v6_dev_r1/. Estimate: per run 1–6 min (pbo ~1.5, ours/sim_design/residual 4–7), ~10 core-h,
< 1 GB per run; node wall ~15 min incl. warm-up at 126 parallel.
Four candidate v4 variants (multiplicity disclosed): ours_v4, ours_v4B, ours_v4e, ours_v4Be.
Expectations: family B recovers a superset of S by 100 in >= 7/10 with <= 1 false coordinate per run; family A contains S in
>= 6/10 but with 2–4 false coordinates; ours_v4B regret at d = 50 ~1–1.5 s; pbo_v3 − ours_v4B ~ +2.5 s; best residual baseline
~2 s, so criterion (b) (>= 0.5 s, 2 SE) is uncertain (~40 %); pbo_v4(B) not better than pbo_v3; e-variants lower than their
base at 20 comparisons by 1–3 s and within 0.3 s at 100; ours_v4e_knownS within 0.3 s of ours_v3_knownS at 100.
Decision rules (fixed now):
 1. T1 family = the one whose ours-arm (non-e) has the lower mean regret at 100.
 2. If that arm meets (a) and (b): T1 is done; round 2 (if any) changes only the T2 part.
    If (a) holds but (b) does not, or S is contained in < 7/10 final S_hat: round 2 makes ONE change to discovery, chosen from
    the round-1 logs (stated before running).
    If it does not beat ours_v3 by >= 1 s: round 2 also changes discovery, and family A/B is re-decided there.
 3. T2: the e-version replaces its base iff its mean regret at 20 is lower AND at 100 it is not higher by more than one paired SE.
    T2 criterion as given: at 20 within 0.5 s of the best proxy baseline, without losing at 100 (to the v4 base and to the baseline).
 4. Told-S: the chosen v4's told-S version must not be worse than ours_v3_knownS by > 0.3 s (base v4 told S = ours_v3_knownS by
    construction: the v4 engine with S given and no proxy is the v3 path; the e-version is checked with ours_v4e_knownS).

## Entry 9 — 2026-11-30 20:41:00 — AFTER entry 8 (DESIGN ROUND 1); manager: job 62336635, 130/130 logs, no failures
Table: analysis/r1_table.out (development, lifted RE37 d = 50, seeds 0–9, regret at 100 = g∘h + a; paired diffs B − A, positive = A better):
  ours_v4 4.11 ± 1.20 (0.71 + 3.40) | ours_v4B 3.71 ± 1.05 (0.10 + 3.62) | ours_v4e 3.72 ± 0.90 | ours_v4Be 3.82 ± 1.10
  sim_design_composite_v4 **0.81 ± 0.14** (0.50 + 0.31) | sim_design_composite_v4B 4.02 ± 1.23 | sim_design_composite_v4e 4.28 ± 1.84 |
  pbo_v4 3.81 ± 0.38 | pbo_v4B 3.94 ± 0.39 | ours_v4e_knownS 0.21 ± 0.04 | residual_two_phase_trueg **1.06 ± 0.30** | residual_two_phase_lin 2.12 ± 0.20
  existing: ours_v3 3.44 ± 0.60, pbo_v3 3.84 ± 0.41, sim_design_v3 3.12 ± 0.46, ours_v3_knownS 0.30 ± 0.07.
  At 20 comparisons: residual_trueg 7.47 (best proxy), residual_lin 17.76; ours_v4 10.70, ours_v4e 11.29, ours_v4B 13.41, ours_v4Be 21.96,
  sim_design_v4 10.55, ours_v3_knownS 8.05, ours_v4e_knownS 7.26.
Criteria: ours_v4 (a) −0.27 ± 1.22, (b) −3.05 ± 1.22 vs trueg -> NOT MET; ours_v4B (a) +0.13 ± 1.12, (b) −2.65 -> NOT MET; ours_v4e,
  ours_v4Be NOT MET. sim_design_composite_v4 (fairness arm, not one of the four pre-declared candidates): (a) +3.03 ± 0.44 (10/10, 6.9 SE),
  (b) +0.25 ± 0.35 vs trueg (0.7 SE) -> (a) met, (b) not. Told S: ours_v4e_knownS − ours_v3_knownS = −0.09 ± 0.09 (ok).
  T2 at 20: every v4 candidate is 3.2–14.5 s behind residual_trueg -> NOT MET.
S recovery (final S_hat contains {0,1,2}): ours_v4 4/10 (28 false coordinates in total), ours_v4B 5/10, ours_v4e 2/10, ours_v4Be 4/10,
  sim_design_v4 10/10 (first complete at 25–90), sim_design_v4B 6/10, pbo_v4 10/10 exact, pbo_v4B 10/10.
Against expectations (entry 8): B >= 7/10 — no (5/10); ours_v4B ~1–1.5 s — no (3.7); pbo_v4 not better than pbo_v3 — yes; e-variants better at
  20 — no (worse); told-S e within 0.3 — yes. Expectations largely wrong for the ours arms.
Mechanism (analysis/d6_r1_selection.out, d7_pairs.out, log reading):
  - The SCREENING DUELS OF THE OURS ARMS WERE DEGENERATE: they are asked right after stage 1, at x_hat = the maximiser of the
    resolved measured part, which sits at the cube boundary in many coordinates; matching its (extreme) outcome profile pins the
    refitted coordinates back to the boundary: |dx_S| 0.03, |Δa| 0.07 s, |Δg∘h| 0.04 s (99 of 100 screening duels) — no information.
    In sim_design (no stage 1) they are asked at an interior x_hat: |dx_S| 0.13, |Δa| 4.1 s.
  - After stage 1 the ordinary design duels of ours vary x_S less (|Δa| median 5.5 s at 21–50 vs 7.3 for sim_design) and the true
    coordinates are among the 5 ranked candidates in only 42–58 % of revisions (sim_design 70–74 %).
Decision rules of entry 8: rule 1 -> family B (ours_v4B 3.71 < ours_v4 4.11); rule 2 -> no ours arm beats ours_v3 by >= 1 s -> round 2
  changes discovery and re-decides the family; rule 3 -> neither e-variant replaces its base (worse at 20) -> the T2 package of round 1
  is dropped.

## Entry 10 — 2026-11-30 20:46:41 — BEFORE: DESIGN ROUND 2 (one change: discovery = where/when screening duels are asked)
Code: code_snapshots/v6_dev_r2, hash **1745f2b5589118b9** (round-1 arms unchanged: the 'xhat' screening path asks the same pair as before; the
new path is a switch). test_v4: 23 passed. Smoke (d = 50, budget 20, seed 0; results_v6/debug/; not results): the first 10
comparisons are screening duels; outcome-matching residual ~0; mean |dx_S| of the pairs 0–0.30.
The change (from the mechanism in entry 9): screening_at = 'first_sobol' — comparisons 1–10 ARE the screening duels (before any
outcome duel), each centred at a fresh interior Sobol design x (seeded), against the copy of x whose random half G of
coordinates is refitted to the same predicted outcomes. Everything else as round 1 (kappa 1, sel settings, n_screen 10; no proxy,
no interleave). pbo cannot screen (no simulator): pbo_v4 / pbo_v4B of round 1 remain its matched arms.
Task file results_v6/tasks/r2_dev.tasks: 40 runs, d = 50, seeds 0–9: ours_v4s, ours_v4Bs (family A, B), sim_design_composite_v4s,
sim_design_composite_v4Bs -> /pscratch/sd/i/istewart/prefbo_runs/v6_dev_r2/. Estimate 5–8 min per run, ~4 core-h, < 1 GB.
Candidates (multiplicity disclosed: 4 arms this round, 4 in round 1): v4 := the round-2 arm with the lowest mean regret at 100.
If that is a sim_design arm, v4 is "simulator + design duels + selected S" without outcome duels, and is reported as such; its
told-S version is sim_design_composite_v3_knownS (0.16 ± 0.03 existing logs, i.e. better than ours_v3_knownS).
Expectations: S contained in the final S_hat in >= 8/10 for the family-A arms, first complete by ~40; ours_v4s 0.6–1.2 s;
sim_design_composite_v4s 0.5–0.8 s; (a) met for the winner; (b) vs residual_trueg (1.06 ± 0.30): margin 0.3–0.6 s — likely
NOT >= 2 SE (I put (b) at ~30 %).
Decision rules (fixed now): if the winner meets (a) and (b) -> round 3 = T2 only (one change, stated then). If (a) but not (b)
-> round 3 = one change aimed at whatever the round-2 logs show limits the winner (stated then), or stop if nothing is indicated.
If even (a) fails -> stop; negative result.

## Entry 11 — 2026-11-30 20:56:12 — AFTER entry 10 (DESIGN ROUND 2); job 62337490, 40/40 logs, empty error file (driver log "done")
analysis/r2_table.out (development, d = 50, seeds 0–9):
  ours_v4s 3.02 ± 1.22 (0.60 + 2.42; S contained 7/10) | ours_v4Bs 4.40 ± 1.47 (4/10) | **sim_design_composite_v4s 0.65 ± 0.13 (0.56 + 0.08;
  S contained 10/10, first complete at 30–75; 3.7 false coordinates per run)** | sim_design_composite_v4Bs 2.44 ± 0.95 (6/10).
Winner by the rule of entry 10: sim_design_composite_v4s (simulator + design duels + selected S; NO outcome duels).
  (a) pbo_v3 − winner = +3.19 ± 0.49 (10/10, 6.5 SE) -> MET.  (b) residual_trueg − winner = +0.42 ± 0.31 (7/10, 1.4 SE) -> NOT MET
  (needs >= 0.5 and >= 2 SE); residual_lin − winner = +1.47 ± 0.24 (10/10). ours_v3 − winner = +2.79 ± 0.58.
  Told S: the winner's told-S version is sim_design_composite_v3_knownS, 0.16 ± 0.03 vs ours_v3_knownS 0.30 -> within 0.3 (better).
  T2 at 20: winner 11.35 vs residual_trueg 7.47 (−3.88 ± 1.34) -> NOT MET.
Expectations of entry 10: ">= 8/10 for family A" — sim_design yes (10/10), ours no (7/10); "ours_v4s 0.6–1.2" — no (3.0);
  "sim_design_v4s 0.5–0.8" — yes; "(b) ~30 %" — not met.
Rule of entry 10 -> (a) but not (b): round 3 = one change aimed at what limits the winner, or stop.
What limits it (analysis/d8_r2_winner.out): the g∘h part (0.56 of 0.65 s; told S the same arm has 0.08). Not explained by the number
  of false coordinates (corr −0.45) or by the diffuse amplitude alone (corr −0.59). Candidate mechanism (notes/26 4.3 in small): the
  recommendation maximises a posterior mean whose diffuse component (prior sd ~1.2–2.7 latent units on 47 coordinates) and false
  focused coordinates make moving x away from the asked designs look costly in a. BEFORE round 3: a log-only check of this
  (analysis/d9_rec_offline.py: rebuild the final duels of the 10 winner runs; recommend from (i) the engine's model and (ii) the model
  on S_hat alone without the diffuse part; score both). Expectation: (ii) lowers the g∘h part to <= 0.25 s in >= 7/10 seeds.
  If it does, round 3 = "recommend under the selected model" (queries unchanged); if not, stop with the result above.

## Entry 12 — 2026-11-30 20:57:20 — AFTER entry 11's offline check; STOP (no round 3); final state
analysis/d9_rec_offline.out (rebuild of the 10 winner runs; the engine's own model reproduces the logged final regret to <= 0.03 s in
10/10): recommending under the focused model on S_hat alone gives mean regret 0.68 s vs 0.65 s (engine); g∘h part <= 0.25 s in 3/10
(expected >= 7/10) -> the mechanism is REFUTED; "recommend under the selected model" would not help. By the rule of entry 11 nothing
is indicated for round 3 -> development STOPS after two of three allowed rounds. Round 3 was not used (and is not used for T2: the
rule of entry 10 gave round 3 to T2 only if (a) and (b) were both met).
FINAL DEVELOPMENT VERDICT (development, selected, not evidence):
  T1 criterion NOT MET. Best not-told-S arm: sim_design_composite_v4s 0.65 ± 0.13 s at d = 50: (a) +3.19 ± 0.49 vs pbo_v3 met;
  (b) +0.42 ± 0.31 (1.4 SE) vs residual_two_phase_trueg not met. The arm with outcome duels (ours_v4s) 3.02 ± 1.22: neither.
  Told-S condition: met for both families (sim_design_v3_knownS 0.16; ours_v4e_knownS 0.21 vs ours_v3_knownS 0.30).
  T2 NOT MET: best v4 arm at 20 comparisons is 3.1–14.5 s behind residual_trueg (7.47 s); the proxy+interleave package made it worse.
Totals: 2 design rounds; v4 arms run on the node: 13 (round 1, incl. 4 pre-declared candidates, 6 fairness arms, 1 told-S arm,
  2 criterion baselines) + 4 (round 2) = 17 arms, 170 node runs (10 seeds each, d = 50 only); login node: 3 identity reruns, 2 timing runs,
  4 smoke runs, ~5.5 min of unit tests, ~30 CPU-min of log-only diagnoses/model rebuilds. One setting selected on dev (kappa, 2
  candidates, offline); one rule fixed after a smoke run (proxy scale, a bug). Spread at d = 50 over the 8 ours-type candidates 3.02–4.40 s;
  over the sim_design arms 0.65–4.28 s.
Code: v6_dev final hash 1745f2b5589118b9 (= frozen copy v6_dev_r2; round-1 copy v6_dev_r1 7b62b23d37b52eb2). NOT proposed for a held-out
  evaluation (criterion not met); notes/34 records what a held-out run would have to show if the manager wants one anyway.
Log traceability: identity/ <- entry 6/7; timing/ <- entry 6/7; debug/ <- entries 7, 10; analysis/* <- entries 1–5, 9, 11, 12;
  v6_dev_r1/ <- entry 8; v6_dev_r2/ <- entry 10; tasks/ <- entries 8, 10.
