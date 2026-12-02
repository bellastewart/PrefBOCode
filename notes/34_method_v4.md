# 34 — Method v4: discovering S, and the early budget (2026-11-30)

Status: **NEGATIVE on the development criterion; development stopped after 2 of 3 rounds; NOT frozen for a held-out evaluation.**
Sections 0–2 were written before the first v4 batch; sections 3–6 after.
Ledger: `results_v6/DEV_LEDGER.md` (append-only). Code: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev/`
(copy of `v5_R3` + the ported baselines of `v2_584c521_baselines3`; initial hash a7c52214b133bf5b = baselines3's).
Development problem only: RE37 (chebyshev, bump on 0–2), native d = 4 and lifted d = 20, 50. Everything here is
DEVELOPMENT: selected, not evidence.

## 0. Criterion (fixed by the manager before any v4 run)
NOT told S, d = 50, 10 seeds paired: v4 beats (a) pbo_v3 by >= 2 s and (b) the better of `residual_two_phase_trueg` /
`residual_two_phase_lin` (not told S) by >= 0.5 s, each >= 2 SE; v4 told S not worse than ours_v3_knownS by > 0.3 s.
T2: at 20 comparisons v4 within 0.5 s of the best proxy baseline, without losing at 100. At most three design rounds.

## 1. Diagnosis: why the SAAS variant failed (log reading + model rebuilds; no method run)
Scripts/outputs: `results_v6/analysis/d1_saas_logs.*`, `d2_refit.*`, `d3_early.*`, `d5_kappa_offline.*`.

| Suspect (brief) | Verdict | Number |
| --- | --- | --- |
| 60-iteration optimiser limit | **refuted** | refit with 500 iterations from the logged hyperparameters returns the identical optimum in 20/20 rebuilds (ours_v3_sparse, d = 50, comparisons 40 and 100) |
| MAP vs full posterior | **confirmed — the cause** | global shrinkage tau at its lower bound 1e-3 in every fit (60/60 runs at d = 20 and 50); there the HalfCauchy prior on tau/l^2 is flat in every lengthscale, so the "sparse" fit is unpenalised type-II ML over 50 lengthscales: 3–4 spurious active variables at every checkpoint; the SAAS-MAP objective is LOWER (better) at a denser wrong solution than at exactly S in 14/20 rebuilds, and the optimiser misses a better optimum in the other 6 |
| a-kernel switches everything off before design duels speak | partly | ours_v3_sparse has 0.0–0.8 of the 3 a-coordinates active through comparison 40; all three active at the end in 3/10 runs (a part 0.19 s) vs 7/10 not (a part 4.9 s); pbo/sim_design sparse arms 8/10 |
| confound of a with g∘h | **refuted as the limit** | the duel data ARE informative: the known-S kernel with the true S beats every one of 5 random 3-sets in penalised evidence in 20/20 rebuilds (margin 0.2–6.4 nats at 40 comparisons, 13–24 at 100). At d = 50 designs of equal ĝ∘ĥ differ along a 47-dim null space of the outcome map, so duels between them carry a-information |
| how much evidence, how early | **limits any selection rule** | evidence of the whole a-part (no a -> true S), seed 4: 0.0 / 4.2 / 12.0 nats at 20 / 40 / 60 comparisons; a stepwise evidence selection on the logged duels recovers S exactly in 0–2/10 by 40, <= 3/10 by 60, 4–8/10 by 100 |
| early budget (T2) | the a part | ours_v3_knownS at 20 comparisons: 8.05 s = 0.68 (g∘h) + 7.38 (a) with 9 outcome duels and 11 design duels; residual_trueg_knownS (3 seeds) 2.35 s |

## 2. Design of v4 (round 1)
T1, two families (both run in round 1):
- **A ('diffuse')**: design part of the kernel = focused component on an evidence-selected S_hat (dim-scaled prior for |S_hat|)
  + the v3 diffuse ARD component on the remaining coordinates; with S_hat empty it IS the v3 kernel (unit-tested). Every 5
  comparisons, the 5 coordinates with the shortest diffuse lengthscale are tried as additions and every member of S_hat as a
  removal; a move is made if it lowers -(log evidence + log prior) + kappa·|S_hat|.
- **B ('switch')**: v3 kernel while S_hat is empty; focused-only kernel on S_hat afterwards; scored within the focused-only
  family over all coordinates (the procedure checked offline).
- **Screening duels** (both): the first 10 design duels compare the round's maximiser x̂ with a copy whose random half G of
  coordinates is refitted so that the outcome model predicts the SAME outcomes: the answer is about a and about G only,
  whatever g is. Uses the simulator (outcome model); unavailable to preference-only BO.
T2 ('e'): prior of the measured part g(y) = c·p(y) + GP, p = equal-weight mean of the normalised outcomes (residual_lin's
proxy), c ~ N(c0, c0²) marginalised, c0 = 2/sd(p on [0,1]^m); and stage 1 interleaves design duels (every second comparison).
Fairness: sim_design_v4* get the same selection, screening and proxy; pbo_v4* the same selection (screening and proxy need a
simulator).

## 3. Free settings
| Setting | Value | How chosen | Runs | Applies to |
| --- | --- | --- | --- | --- |
| kappa (charge per selected coordinate) | 1 (AIC) | **selected on dev**: 2 candidates (BIC 0.5 log n_D vs AIC), offline on rebuilt duels of 20 logged runs, rule fixed before (ledger 4–5) | offline only | all v4 arms incl. pbo_v4*, sim_design_v4* |
| sel_every / sel_moves / sel_maxiter | 5 / 3 / 20 | a priori (cost) | — | all v4 arms |
| sel_cand (family A) | 5 | a priori | — | A arms |
| n_screen, \|G\| | 10, D/2 | a priori (10 % of the budget; half-split group test) | — | simulator arms (pbo: inactive) |
| proxy, c0, var(c) | equal-weight linear, 2/sd(p on [0,1]^m), c0² | a priori; c0 rule CHANGED once after a smoke run showed the simulation-based rule was degenerate at d = 50 (ledger 7) | — | e-arms |
| interleave | every second comparison of stage 1 | a priori | — | ours e-arms |
| everything else | = v3 (beta 1, tau_O 1, cap 0.5, search, simulations) | inherited | — | all |
Baselines' corresponding knobs: residual_* have no selection, screening or interleave knob; their proxy-scale prior is their
own (unchanged). pbo_v4*/sim_design_v4* share every v4 knob value (one try each, as ours).

| screening placement (round 2) | comparisons 1–10, centred at fresh Sobol designs | design change of round 2, chosen from the round-1 mechanism (degenerate screening at a boundary x̂) | round 2 | ours/sim_design v4s arms |

## 4. Development results (lifted RE37, d = 50, budget 100, seeds 0–9; regret in s = g∘h + a; DEVELOPMENT, NOT EVIDENCE)
Tables: `results_v6/analysis/r1_table.out`, `r2_table.out`. Existing v3 arms reused after identity reruns (ledger 7).

| Arm (round) | R100 | R20 | S ⊆ final S_hat | pbo_v3 − arm | residual_trueg − arm |
| --- | --- | --- | --- | --- | --- |
| ours_v4 (1, A) | 4.11 ± 1.20 = 0.71 + 3.40 | 10.70 | 4/10 | −0.27 ± 1.22 | −3.05 ± 1.22 |
| ours_v4B (1, B) | 3.71 ± 1.05 | 13.41 | 5/10 | +0.13 ± 1.12 | −2.65 ± 1.04 |
| ours_v4e (1, A+T2) | 3.72 ± 0.90 | 11.29 | 2/10 | +0.12 ± 1.00 | −2.66 ± 0.81 |
| ours_v4Be (1, B+T2) | 3.82 ± 1.10 | 21.96 | 4/10 | +0.02 ± 1.23 | −2.76 ± 1.18 |
| sim_design_v4 (1, A) | 0.81 ± 0.14 | 10.55 | 10/10 | +3.03 ± 0.44 | +0.25 ± 0.35 |
| sim_design_v4B / v4e (1) | 4.02 ± 1.23 / 4.28 ± 1.84 | 13.8 / 15.3 | 6/10 / – | | |
| pbo_v4 / pbo_v4B (1) | 3.81 ± 0.38 / 3.94 ± 0.39 | 10.5 / 10.9 | 10/10 / 10/10 | +0.02 / −0.10 | |
| ours_v4s (2, A) | 3.02 ± 1.22 = 0.60 + 2.42 | 11.65 | 7/10 | +0.82 ± 1.35 | −1.95 ± 1.23 |
| ours_v4Bs (2, B) | 4.40 ± 1.47 | 13.37 | 4/10 | −0.57 ± 1.66 | −3.34 ± 1.52 |
| **sim_design_v4s (2, A) = best** | **0.65 ± 0.13 = 0.56 + 0.08** | 11.35 | 10/10 | **+3.19 ± 0.49 (10/10, 6.5 SE)** | **+0.42 ± 0.31 (7/10, 1.4 SE)** |
| sim_design_v4Bs (2, B) | 2.44 ± 0.95 | 12.83 | 6/10 | +1.40 ± 1.25 | −1.37 ± 1.00 |
| ours_v4e_knownS (1, told S) | 0.21 ± 0.04 | 7.26 | – | | |
| references | ours_v3 3.44 ± 0.60; pbo_v3 3.84 ± 0.41; ours_v3_knownS 0.30 ± 0.07; residual_trueg 1.06 ± 0.30 (R20 7.47); residual_lin 2.12 ± 0.20 (R20 17.76) | | | | |

**Criterion verdicts.** T1 (a) met only by the sim_design arms (no outcome duels); (b) met by none (best +0.42 ± 0.31 s, 1.4 SE);
told-S condition met (ours_v4e_knownS −0.09 ± 0.09 vs ours_v3_knownS; sim_design_v3_knownS 0.16). T2 not met by any arm
(3.1–14.5 s behind residual_trueg at 20 comparisons; the proxy + interleave package made 20-comparison regret worse).

## 5. What was learned
1. MAP-SAAS fails because the MAP of a hierarchical shrinkage prior is degenerate (tau at its bound in 100 % of fits), not
   because of the iteration cap or uninformative data. Evidence-based selection of S works when design duels vary x_S:
   pbo_v4 recovers S exactly in 10/10, sim_design_v4(s) contains S in 10/10 by comparison 30–90.
2. In the outcome-duels-first method, discovery fails (S contained in 2–7/10): after stage 1 the plausible set concentrates at
   a boundary x̂ (round-1 screening duels there were degenerate: |Δa| 0.07 s), and moving screening to the start (round 2) helped
   only partly (4/10 -> 7/10). The method that learns g ONLY from design duels on the simulator-informed model is the one that
   discovers S — the third consecutive development result in which outcome comparisons do not help.
3. The best not-told-S arm is limited by its g∘h part (0.56 s vs 0.08 s told S); recommending under the selected model alone does
   not fix it (offline check, ledger 12), so no round-3 change was indicated.
4. A given true trade-off (residual_trueg) remains as good as our best arm at 100 and 3.9 s better at 20 comparisons.

## 6. Freeze / held-out
Not proposed (criterion not met). Code state at the end: `v6_dev` hash 1745f2b5589118b9 (= frozen `v6_dev_r2`; round 1 `v6_dev_r1`
7b62b23d37b52eb2). If the manager nevertheless wants a held-out look, the only arm worth it is `sim_design_composite_v4s` with
predictions taken from development: it beats pbo_v3 by >= 2 s pooled at d = 50 (refuted if pooled mean < 2 s or exact one-sided
Wilcoxon p > 0.05), it does NOT beat residual_two_phase_trueg by 0.5 s (a pass would contradict development), and it is behind
residual_trueg at 20 comparisons; it must be described as "simulator + design duels + evidence-selected S, no outcome duels".
