# 13 — Method v2: fixes for the pilot's failure causes, and what they do (2026-11-30)

**Status of the evidence.** One problem (RE37), 2–5 seeds per cell, 60 comparisons, login-node compute only. The confidence width and the action rule were chosen on RE37 at d = 4, λ = 1; every other cell was run afterwards with those choices fixed. Differences below 2 SE are called "not distinguishable". Logs: `results_v2/`; code: `code_v2/`; figure: `figures/v2_re37_dims.png`.

**Summary.**
- The pilot's failure causes are fixed: design-duel pairs are no longer foregone conclusions (35 % against 93–96 %), hyperparameter fits converge (0 failures in 38,040 fits), and the joint method leaves the BOPE floor in padded dimensions (0.004–0.006 at d = 20–50 against 0.093–0.096). At d = 4, λ = 1 regret is 0.0010 ± 0.0006 (pilot method, quieter human: 0.028 ± 0.015).
- This needed β = 1, not the pre-registered β = 2 (which gives 0.054). That choice was made on the development cell.
- The same fixes make preference-only BO just as good: with the same model and query rule, PBO reaches 0.0065 ± 0.0040 at d = 4 and stays flat under padding. Our method is ahead of it by about 0.005 in most native and padded cells, never by 2 SE except in isolated cells.
- On lifted problems (outcomes depend on every variable) all methods degrade with d together, also with an exact outcome model and also on tasks with an interior optimum. The dimension claim of the paper is not supported.
- Outcome comparisons contribute almost nothing: the cost-aware rule asks 1–16 of 60, and ours is not distinguishable from "simulator + design comparisons" in 20 of 22 cells.
- What is solid: beating BOPE whenever ignoring the unmeasured part costs at least 3 noise scales (every seed of every such cell).

## 0. Protocol, written before any v2 result was looked at (about 11:15, before the first v2 run finished)

Everything in this section was fixed before running v2. Later deviations are listed in section 0.1 with the time and the reason.

**Scope.** Development on RE37 only (g = Chebyshev, a = held-back output 3). Budget 60 human comparisons. Recommendation every 5 comparisons; metric = simple regret U(x*) − U(x̂) at 60 comparisons in raw U units; mean ± SE over seeds; paired differences on equal seeds (seeds 0–4; fewer where stated). 4 processes × 1 thread on the login node, total compute cap about 60 minutes wall.

**Noise rule (same for every method).** s such that a Bradley–Terry human errs on 30 % of random pairs among the top-10 % designs ranked by g∘h (pilot: 20 %). Computed on the native design space from g∘h, so s does not depend on λ, padding or lifting (same simulated person in every sweep). The pilot rule (20 %) is the robustness setting.

**Main method `ours_v2`** (all settings fixed a priori, not tuned): joint additive duel model (own Laplace implementation, per-variable lengthscales, dimension-scaled lengthscale prior, LogNormal priors on amplitude and ρ); three-action rule with costs c_S = 0.5, c_O = c_D = 1; pairs by the paper's rule (largest posterior variance of the difference within the plausible-optimal set, β = 2); at most the same number of simulations as the fixed schedule (2(d+1) + 30).

**Baselines.** `pbo_eubo` (BoTorch PairwiseGP + EUBO, unchanged reference = "standard PBO"), `pbo_v2` (same model class, priors and pair rule as ours, on designs only, no simulator), `bope` (BoTorch reference, unchanged), `sim_design_composite_v2` (ours minus outcome duels: same joint model, same rules, actions simulate / design duel). "Ours beats standard PBO" is judged against the better of `pbo_eubo` and `pbo_v2` in each cell.

**Variants to run (all will be reported, whichever way they come out):** `ours_v2_opt` (proposal's optimistic-maximiser-vs-best pairs), `ours_v2_eubo` (EUBO pairs), `ours_v2_twophase`, `ours_v2_interleaved` (fixed schedules), `ours_v2_offset` (offset model), `ours_v2_beta1` (β = 1), `ours_v2_hyp` (hypothetical non-dominated outcome vectors), `ours_v2_hrel` (k_a lengthscale prior centred on the outcome GP's lengthscales; padded problems only), pilot `ours_joint` under the new noise rule ("before"). Variants are run at λ = 1, d = 4 first and at one higher dimension if compute allows.

**Cells, in priority order (run until the compute cap):**
1. λ = 1, native d = 4: all four main methods + `pbo_v2`, 5 seeds.
2. λ = 1, lifted d ∈ {10, 20, 50} (h depends on all variables, a on the first 4; construction in `Task._lift_matrix`) and padded d ∈ {20, 50}: `ours_v2`, `pbo_eubo`, `pbo_v2`, `bope`, `sim_design_composite_v2`; 5 seeds if affordable, otherwise 3 (stated per cell).
3. Pilot `ours_joint` (unchanged code) under the new noise rule at λ = 1, d = 4 and padded d = 20, 50: the "before" column.
4. Variants at λ = 1, d = 4.
5. λ = 0 at d = 4 (and higher d if affordable). BOPE never sees a design comparison, so its run at λ = 0 is the λ = 1 run rescored under the λ = 0 utility (same queries, same recommendation); this is done by rescoring and marked as such.
6. Regime map, coarse: noise level (pilot rule 0.2 vs 0.3, and 0.4 if affordable), then cost ratio c_D/c_O ∈ {1, 2, 4} against `sim_design_composite_v2` with regret reported against cost-weighted human effort, then λ ∈ {0.3, 3}, budget (read off the checkpoints at 20 / 40 / 60), d_a (synthetic a on 1–2 coordinates) last.

**Dimension hypothesis under test (from the manager, not assumed):** padding with inactive variables may not test the paper's dimension claim, because (1) a PBO model with per-variable lengthscales can ignore inactive variables and (2) our advantage needs outcomes that depend on many design variables. Prediction if the hypothesis is right: on padded problems `pbo` degrades little with d and ours has no growing advantage; on lifted problems `pbo` degrades with d while ours degrades less. Either outcome will be reported.

**What counts as support for the paper's claim:** `ours_v2` has lower mean final regret than standard PBO and than `sim_design_composite_v2` with a paired difference of at least 2 SE. Smaller differences are reported as "not distinguishable".

### 0.1 Deviations from the protocol, in the order they happened

1. **Lengthscale prior parametrisation (bug, found on the first debugging run, seed 0, before any batch).** My first version put the LogNormal lengthscale prior in log space, so with little data the MAP sat at the prior median (5.8 for the outcome kernel) instead of the prior mode BoTorch uses (0.29); g was fitted as flat and no outcome duel was ever asked again. Fixed by evaluating the prior in lengthscale space, as BoTorch does. All reported runs are after this fix.
2. **Action rule (changed after the same single debugging run, before any batch).** The literal rule "largest posterior sd per unit cost" asked 58 design duels of 60, because the a-component always has the larger sd. The main rule was changed to the proposal's own summary sentence — the action that most *reduces* the uncertainty about the best design per unit cost (expected one-step variance reduction; section 2B). The literal rule is kept and reported as `ours_v2_maxsd`.
3. **Confidence width β (changed after the first full batch at λ = 1, d = 4, 5 seeds; this is selection on the development cell and is reported as such).** The pre-registered main method (β = 2) gave regret 0.0545 ± 0.0198, worse than every baseline. The pre-registered variant β = 1 gave 0.0010 ± 0.0006. I then ran β ∈ {0.5, 1} for ours, for `pbo_v2` and for `sim_design_composite_v2` (same care for baselines), fixed **β = 1 for all three** on those d = 4, λ = 1 results, and did not touch it again. Every other cell (dimension, λ = 0, noise, costs, hidden a) was run after this choice with β = 1 and is in that sense held out from it; the d = 4, λ = 1 cell is not. `ours_v2` (β = 2) is still reported wherever it was run.
4. **Additions requested while the work was running** (manager messages): lifted problems and the padded-vs-lifted comparison; the regime map; the code-review fixes of notes/12 (applied before the dimension batch; the d = 4, λ = 1 batch of 100 runs was produced before the near-duplicate-pair guard, and I checked on two of its runs that the guarded code reproduces the logged queries exactly; `pbo_eubo` in that batch was produced before the output-scale prior fix, so those 5 logs were moved to `results_v2/prefix_logs/` and rerun); best-corner and BOPE-floor reference numbers; an interior-optimum hidden a (`--a bump`).
6. **Addition at 12:12, requested by the manager after seeing the lifted panel, stated before running:** (a) lifted comparison on tasks with an interior optimum. Selection rule, fixed before any method was run on them: among lifted RE37 tasks with the `bump` unmeasured part, d ∈ {10, 20, 50}, use the d_a (2 or 4) for which BOPE floor ≥ 3 s and best-corner regret ≥ 3 s at all three d; if both qualify, d_a = 4 (same d_a as the held-back task). (b) Oracle-simulator ablation (`*_exacth`: the method reads the true h(x) everywhere) as the upper limit of what more simulations can buy. (c) One simulation-budget point that fits the login node (N_S = 10d + 30 at d = 20); the full N_S sweep including BOPE is specified as a node job in section 8 because it does not fit the compute cap. (d) A second outcome-model test set for lifted tasks (`rmse_h_spread`), because uniform test designs only cover the centre of the outcome space.
7. **Compute actually used:** five batches, 365 + 100 + 1683 + 732 + 569 s wall at 4 processes × 1 thread = 57.5 min, plus about 3 min of single-process debugging/timing runs and 4 min for the test suite: about 65 min, i.e. about 5 min over the cap. 420 runs (5 of them, `pbo_eubo` at d = 4 before the prior fix, superseded and kept in `results_v2/prefix_logs/`), 0 failed, 0 failure records; 39 further BOPE logs were derived by rescoring.
8. **`ours_v2_hrel` was registered with β = 2 by mistake** (it was defined before β was fixed and not updated), so it is comparable with `ours_v2` (β = 2) only, not with the main method.
10. **Pre-registered node job E5, written at 12:42 before any of its runs (task file `results_v2/slurm_tasks/E5_theorem_regime.tasks`; nothing in it has been run).** Question: does the dimension advantage appear inside the theorem's regime (d_a small, budget large enough to learn a)? Design: lifted RE37 with the interior-optimum `bump` a; d ∈ {4 (native), 10, 20, 50}; budget 150 with checkpoints every 10 (60 is read off the same runs); seeds 0–9; methods `ours_v2_beta1`, `sim_design_composite_v2_beta1`, `pbo_v2_beta1`, `pbo_eubo`, `bope`, and the exact-h ablations of the first two; fixed simulation cap 2(d+1) + 75, plus one arm with 10 d initial simulations for `ours_v2_beta1` at d = 20, 50. **Which β:** β = 1. The pre-registered β = 2 failed on the development cell and β = 1 was fixed there for ours and for both rule-sharing baselines (deviation 3); every lifted cell so far was run with β = 1 for that reason, and E5 keeps it so that it tests the method as it now stands. **Task rule (stated before screening the d_a = 1, 2 tasks):** BOPE floor ≥ 3 s and best-corner regret ≥ 3 s when the corner search is exhaustive, ≥ 4 s when it is a search upper bound (d ≥ 20), and 2 ≤ sd(U)/s ≤ 30, at all four d; for each d_a take the first passing entry of: coordinates = the first d_a coordinates, then (d_a = 1 only) coordinate 1, 2, 3; within coordinates λ = 1, 2, 4 in that order. Outcome of the screening (numbers in section 7): d_a = 1 on coordinate 0 fails at λ = 1, 2, 4 (floor 0.0–1.3 s: the maximiser of g∘h already sits near the bump centre in x₁) → **d_a = 1: coordinate 1, λ = 2** (λ = 1 has corner regret 3.1 s as a search bound at d = 20, 50 and fails the 4 s margin); **d_a = 2: coordinates 0–1, λ = 2** (λ = 1 fails on the floor, 1.4–1.9 s); **d_a = 4 ("outside"): coordinates 0–3, λ = 1**, and additionally λ = 2 so that inside and outside can be compared at equal λ. The held-back a **fails the rule at every lifted d** (corner regret 0.0–0.3 s) and is therefore not in the main file; because the manager asked for it side by side, its 300 runs are in a separate file, `E5_optional_heldback_fails_rule.tasks`, to be reported only with that label. **Predictions written before the job:** (P1) if the dimension claim holds in its regime, then for d_a ∈ {1, 2} the regret of `pbo_v2_beta1` and `pbo_eubo` at 60 and at 150 comparisons grows with d while that of `ours_v2_beta1` stays roughly flat (within 2 SE of its d = 4 value), so that ours − PBO v2 ≤ −2 SE at d = 20 and d = 50; (P2) the gap is smaller or absent at d_a = 4 at the same λ; (P3) the exact-h ablation is at least as good as ours. **What counts as the claim failing:** at d_a ∈ {1, 2} and d ∈ {20, 50}, ours − PBO v2 is within 2 SE of zero (or positive) at both 60 and 150 comparisons, with 10 seeds — and in particular if this is also true of the exact-h ablation, because then neither more simulations nor a better outcome model can produce the separation. A separation at 150 but not at 60 would support the claim only in the form "for budgets above about N", and the paper should say so. My expectation, from the cells already run (exact h not better than PBO v2 at d_a = 4; a 3-seed, 1.1-SE gap at d_a = 2, d = 20): P1 is more likely to fail than to hold at 60 comparisons; at 150 I do not know.
9. **Not run, for lack of compute:** the pilot's `ours_joint` under the new noise rule (the "before" column instead uses the pilot's own logs, which are under the pilot noise rule, next to v2 runs under that same rule); BOPE on padded problems has 2 seeds, on lifted problems 3; d = 50 cells have 3 seeds; CTS1 and the GP-sampled h (E5) were not attempted.

## 1. The five diagnosed problems, checked before fixing

| # | Claim in the brief | Verdict | Evidence (recomputed here; scripts in the session scratchpad, numbers from `results/pilot_re37`, `results/timing_padded`) |
| --- | --- | --- | --- |
| 1 | 93–99 % of EUBO pairs are foregone conclusions | **Confirmed** | Recomputed from the logged queries with the hidden functions: share of pairs with true gap > 3 s is 0.94–0.98 (outcome pairs), 0.93–0.97 (design pairs), 0.75 for joint-model design pairs at λ = 0; median gap 27–49 s. A PBO run of 40 design duels (80 points) contained only 26 distinct points. |
| 2 | The offset model freezes a shrunk ĝ; joint is better at λ = 1 | **Confirmed in outcome, cause corrected** | The pilot numbers stand (offset − joint = +0.055 ± 0.017). The proximate cause is the one found by the code review (notes/12): the offset a-kernel's output scale collapsed to the prior's lower edge 0.01, which makes the method BOPE. With a smooth prior the offset model is no longer on the BOPE floor (section 4, `ours_v2_offset`), but it is still not better than the joint model. |
| 3 | 2619 "ABNORMAL" fits; guessed cause: inexact gradients | **Stops confirmed, guessed cause refuted** | Autograd and finite differences of the Laplace evidence agree to 5 digits at the start of a fit, and tightening the MAP tolerance to 1e-12 does not remove the stops. The optimiser walks the output scale to exactly 100, the edge of `SmoothedBoxPrior(1e-2, 1e2)`, where the log-prior falls by thousands within 1e-3 (finite difference of the objective at the final iterate: −6176 against an autograd value of +0.03). With consistent, saturated answers the evidence increases in the amplitude without bound, so every fit ends on that cliff and the line search fails. Found independently of, and in agreement with, notes/12 item 3. |
| 4 | The human is nearly noise-free over the whole space | **Confirmed, with a qualification** | s = 0.00843: sd(g∘h)/s = 9.1, sd(U)/s = 12.4 at λ = 1; random pairs are answered wrongly 4.2 % (λ = 0) and 3.1 % (λ = 1) of the time. But near the optimum the pilot human was *not* quiet: pairs among the top 1 % by g∘h are answered wrongly 37 % of the time. The pilot rule was therefore "moderate error near the optimum" already; what made comparisons uninformative was the choice of far-apart pairs (item 1). |
| 5 | Padded runs: joint method on the BOPE floor, PBO better | **Confirmed for the single seeds; all three guessed causes refuted** | (a) *"k_a has no per-variable lengthscales"*: false, `JointKernel.k_a = _rbf(D)` is an ARD kernel with the dimension-scaled prior. (b) *"h-model degradation"*: false, RMSE of ĥ on 512 test designs is 0.002–0.007 at d = 20 and 50 (better than at d = 4, because 2(d+1) initial simulations grow with d). (c) *"duels always against the same incumbent"*: true of EUBO but not the proximate cause. What the logs show: corr(â, a) = 0.05–0.18 (d = 20) and −0.02 (d = 50) with a fitted relative a-variance ρ falling to 0.03–0.04: the hyperparameter fit switched the a-part off, so the recommendation stayed at the λ = 0 optimum (x₁ ≈ 0.4, regret 0.093–0.096 = the BOPE floor 0.0948). PBO's 0.050 at d = 50 was one corner pick at comparison 45 (regret 0.29 until then, corr(Û, U) = 0.23): one seed, a lucky vertex, not learning. |

## 2. What changed in code_v2, and why

**A. Pair selection = the paper's rule on a finite candidate set (`methods/v2.py`).** Each round builds a candidate set (256 fresh Sobol designs, every simulated or compared design, the continuous maximiser x̂ of the posterior mean, 64 local perturbations of x̂), forms the plausible-optimal set M = {x : μ(x) − μ(x̂) + β·sd(x, x̂) ≥ 0} (Alg. 1's elimination rule, with the simulation-induced variance folded into sd) and asks the pair of M with the largest posterior variance of the difference: of the utility for design duels (Alg. 1 line 10), of g at the predicted outcome vectors for outcome duels (line 7). Why: EUBO credits a pair for a large expected maximum, which under a Laplace/logit posterior stays large for a design that has already lost a saturated duel, so it re-asks decided questions; the max-variance rule inside M can only ask about designs that are still plausible, and once M has shrunk these are close pairs whose answers are noisy and therefore carry amplitude information. Variants: `opt` (optimistic maximiser against x̂, the proposal's wording), `eubo` (analytic EUBO over all candidate pairs, ablation), `hyp` (outcome duels may use hypothetical outcome vectors from the bounding box of M's predicted profiles, restricted to mutually non-dominated pairs, since a dominated pair is decided in advance for any monotone g). No information-based (BALD) rule was implemented.

**B. Three-action rule.** Per round the method computes, for the query each action would ask, the expected one-step reduction of Var[U(x) − U(x̂)] averaged over x ∈ M (Gaussian look-ahead; a duel's precision is the logistic curvature p(1 − p) at the predicted answer, so a duel the model considers decided is credited with almost nothing; a simulation removes the simulation-induced variance at the simulated design) and does the action with the largest reduction per unit cost (c_S = 0.5, c_O = c_D = 1; `--c-S/--c-O/--c-D`). Simulations are capped at the fixed schedule's number. Fixed schedules (`_twophase`, `_interleaved`) and the literal largest-sd rule (`_maxsd`) are ablations. The action split is logged per run (`action_split`, `rounds`).

**C. Model and fitting (`laplace.py`).** The joint additive model is the main model; the offset model is the ablation `ours_v2_offset`. The model is the same Laplace/logit GP as BoTorch's PairwiseGP (posterior mean and covariance agree at equal hyperparameters; tested), but solved in duel space: the k duels' difference features have Gram matrix B K Bᵀ, the MAP is an exact damped Newton iteration in k ≤ 60 unknowns, and the evidence gradient is exact. Hyperparameters: per-variable (ARD) lengthscales with the dimension-scaled LogNormal prior for both k_y and k_a (unchanged from the pilot, where k_a already was ARD); LogNormal priors without cliffs on the amplitude (mode 4, log-sd 1.5) and on ρ (median 1); two-start L-BFGS-B (warm start and prior default). Result: 0 non-converged fits in every v2 run (pilot: 17–46 per run). Documented optional mechanism for inactive variables: `ka_prior='h_relevance'` centres the prior of each k_a lengthscale on the outcome GP's fitted lengthscale for that variable — an assumption (variables no measured outcome depends on are unlikely to drive a), off by default, reported as `ours_v2_hrel`.

**D. Noise rule.** s is set so that random pairs among the top-10 % designs (by g∘h) are answered wrongly 30 % of the time (pilot: 20 %): s = 0.01644 instead of 0.00843. Consequences on RE37: sd(g∘h)/s = 4.7, sd(U)/s = 6.6 at λ = 1; random pairs wrong 8.0 % (λ = 0) / 6.0 % (λ = 1); pairs among the top 10 % of U at λ = 1 wrong 15.5 %. It is computed from g∘h on the native space, so the simulated person is identical for every method, λ, padding and lift. Chosen together with the latent scale, as notes/12 asks: the amplitude prior's 95 % range for the latent sd is 0.45–9 per component, which contains RE37's 4.7 (g∘h) and 4.7 (a at λ = 1). The pilot rule is `--target-err 0.2`. This rule does **not** bound the latent scale on other problems (notes/12: RE32 has range(U)/s near 10⁴ under the pilot rule); section 7 states a screening rule for held-out tasks.

**E. Baselines.** `pbo_eubo` and `bope` stay BoTorch reference implementations and received the review fixes only (smooth output-scale prior with the same mode and width as ours; crash guards; near-duplicate pairs separated). `pbo_v2_beta1` is PBO with exactly our model class, priors, candidate sets, plausible set and pair rule, on designs only. `sim_design_composite_v2_beta1` is our engine with outcome duels switched off. β was swept for all three v2 methods, not only ours. The table of what differs is in `code_v2/pmpbo/README.md`.

**Lifted problems (`--lift-d d`).** x ∈ [0,1]^d, h(x) = h0(A x), A a 4 × d matrix whose rows have disjoint supports (variable j < 4 in group j, the others dealt to the four groups in seeded random order), weights U(0.5, 1.5) normalised to sum to one. Rows lie on the simplex, so A x ∈ [0,1]⁴ without clipping; the map is onto; every variable moves the outcomes; A = I for d = 4. **In every lifted task the unmeasured part depends on a fixed small set of design coordinates, not on all d**: held-back a and `bump` with `a_coords = [0, 1, 2, 3]` depend on x₁..x₄ only (d_a = 4), `bump_da2_lift20` on x₁, x₂ (`a_coords = [0, 1]`, d_a = 2); only h depends on all d variables (`Task._h_a`; tested in `test_lift_matrix_and_lifted_task`). So the lifted cells are inside the theorem's structural condition on a; what they may lack is budget (see 0.1.10). The optimum is recomputed per lift (L-BFGS-B over all d variables from embedded native optima and Sobol starts) and bracketed: at λ = 0 it equals the native optimum to 1e-6 (the lift is onto); at λ = 1 it lies between the native optimum 0.1348 and the bound max g∘h + max a = 0.2875: 0.2213 (d = 10), 0.2587 (d = 20), 0.2747 (d = 50). It rises with d because the four a-variables can be set for a while the rest of their groups restores the outcomes; **so the lifted tasks are different tasks at each d, with a larger BOPE floor (0.18–0.23) and, unintentionally, an optimum that is (almost) a cube vertex: best-corner regret 0.0055, 0.0002, 0.0000.** Section 5 reads the lifted results with that in mind.

**Review fixes (notes/12), all applied in code_v2:** (1) smooth output-scale prior (models.py) and the new model without a box; (2) `fit_pairwise` catches the non-finite MAP and the merged-pair RuntimeError (retry from defaults, else keep the previous model, counted in `fit_status`), pairs closer than 1e-3 are separated before asking, `run.py` writes a `*.failed` record, summaries print missing seeds and failure records, `scripts/check_runs.py` gives the per-run status of a task file; (3) `summarize.py`, `summarize_v2.py`, `plot_regret.py` group by task (and budget) and refuse to merge; (4) every log carries `refs.best_corner_regret` and `refs.bope_floor`, shown in tables and figures; an interior-optimum a (`--a bump`) was added; (5) task table in section 7; (6) every run uses one thread (`make_tasks.py` default changed to 1).

## 3. Results at the development cell (RE37, native d = 4, λ = 1, noise target 0.3): every variant

Best cube corner: regret 0.0249. BOPE floor: 0.0948. All 21 methods, 5 seeds each. "foregone" = share of asked pairs whose true gap exceeds 3 s. Slopes are regression slopes of the estimate on the truth on the latent scale (1 = correct amplitude). Full table with all columns: `results_v2/summary_native.md`.

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | D | slope ĝĥ | slope â | corr â | corr Û | wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.0898 ± 0.0030 | 0.0923 ± 0.0032 | 0.0960 ± 0.0022 | 0.0949 | 0.82 | – | – | 0.30 | – | – | 0.53 | 134 |
| ours_v2 | 5 (0,1,2,3,4) | 12 / 4.4 / 55.6 | 0.1125 ± 0.0080 | 0.0815 ± 0.0101 | 0.0545 ± 0.0198 | 0.0411 | 0.91 | 0.90 | 15.7 | 0.32 | 0.30 | 0.91 | 0.93 | 13 |
| ours_v2_beta05 | 5 (0,1,2,3,4) | 20 / 1.4 / 58.6 | 0.0019 ± 0.0008 | 0.0001 ± 0.0000 | 0.0004 ± 0.0002 | 0.0002 | 0.86 | 0.17 | 0.2 | 0.17 | 0.22 | 0.81 | 0.83 | 15 |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 19 / 2.2 / 57.8 | 0.0338 ± 0.0108 | 0.0016 ± 0.0007 | 0.0010 ± 0.0006 | 0.0008 | 0.91 | 0.35 | 1.2 | 0.36 | 0.39 | 0.83 | 0.88 | 15 |
| ours_v2_eubo | 5 (0,1,2,3,4) | 15 / 14.0 / 46.0 | 0.0169 ± 0.0071 | 0.0146 ± 0.0070 | 0.0110 ± 0.0058 | 0.0084 | 0.77 | 0.87 | 16.6 | 0.31 | 0.25 | 0.76 | 0.83 | 13 |
| ours_v2_hyp | 5 (0,1,2,3,4) | 12 / 2.8 / 57.2 | 0.1264 ± 0.0215 | 0.0726 ± 0.0101 | 0.0402 ± 0.0177 | 0.0374 | 0.79 | 0.91 | 15.0 | 0.27 | 0.34 | 0.91 | 0.94 | 14 |
| ours_v2_interleaved | 5 (0,1,2,3,4) | 40 / 30.0 / 30.0 | 0.2362 ± 0.0356 | 0.1119 ± 0.0335 | 0.1010 ± 0.0311 | 0.1244 | 0.93 | 0.92 | 19.0 | 0.32 | 0.23 | 0.77 | 0.89 | 25 |
| ours_v2_maxsd | 5 (0,1,2,3,4) | 11 / 1.2 / 58.8 | 0.0923 ± 0.0158 | 0.0399 ± 0.0204 | 0.0248 ± 0.0094 | 0.0253 | 0.67 | 0.89 | 16.8 | 0.23 | 0.33 | 0.86 | 0.94 | 13 |
| ours_v2_offset | 5 (0,1,2,3,4) | 40 / 30.0 / 30.0 | 0.1776 ± 0.0321 | 0.1067 ± 0.0212 | 0.0485 ± 0.0254 | 0.0146 | 0.84 | 0.87 | 13.1 | 0.35 | 0.33 | 0.90 | 0.93 | 23 |
| ours_v2_opt | 5 (0,1,2,3,4) | 14 / 8.4 / 51.6 | 0.0369 ± 0.0096 | 0.0140 ± 0.0060 | 0.0144 ± 0.0056 | 0.0101 | 0.79 | 0.93 | 16.6 | 0.25 | 0.27 | 0.75 | 0.80 | 13 |
| ours_v2_twophase | 5 (0,1,2,3,4) | 40 / 30.0 / 30.0 | 0.1445 ± 0.0248 | 0.1337 ± 0.0095 | 0.1029 ± 0.0380 | 0.1284 | 0.89 | 0.89 | 18.7 | 0.31 | 0.29 | 0.75 | 0.84 | 26 |
| pbo_eubo | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0235 ± 0.0058 | 0.0224 ± 0.0058 | 0.0154 ± 0.0061 | 0.0249 | – | 0.78 | 19.1 | – | – | – | 0.68 | 16 |
| pbo_v2 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0609 ± 0.0249 | 0.0494 ± 0.0235 | 0.0237 ± 0.0043 | 0.0249 | – | 0.92 | 14.7 | – | – | – | 0.84 | 5 |
| pbo_v2_beta05 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0244 ± 0.0117 | 0.0216 ± 0.0124 | 0.0218 ± 0.0129 | 0.0055 | – | 0.19 | 0.3 | – | – | – | 0.61 | 5 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0340 ± 0.0100 | 0.0100 ± 0.0053 | 0.0065 ± 0.0040 | 0.0031 | – | 0.34 | 1.4 | – | – | – | 0.64 | 5 |
| pbo_v2_eubo | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0187 ± 0.0075 | 0.0138 ± 0.0062 | 0.0138 ± 0.0062 | 0.0129 | – | 0.84 | 19.8 | – | – | – | 0.40 | 5 |
| pbo_v2_opt | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0268 ± 0.0064 | 0.0261 ± 0.0066 | 0.0263 ± 0.0072 | 0.0264 | – | 0.83 | 18.8 | – | – | – | 0.55 | 4 |
| sim_design_composite_v2 | 5 (0,1,2,3,4) | 12 / 0.0 / 60.0 | 0.0779 ± 0.0163 | 0.0466 ± 0.0182 | 0.0302 ± 0.0124 | 0.0429 | – | 0.89 | 15.7 | 0.29 | 0.36 | 0.87 | 0.92 | 13 |
| sim_design_composite_v2_beta05 | 5 (0,1,2,3,4) | 20 / 0.0 / 60.0 | 0.0027 ± 0.0018 | 0.0011 ± 0.0006 | 0.0008 ± 0.0002 | 0.0008 | – | 0.18 | 0.2 | 0.15 | 0.31 | 0.69 | 0.80 | 16 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 21 / 0.0 / 60.0 | 0.0253 ± 0.0120 | 0.0004 ± 0.0002 | 0.0004 ± 0.0002 | 0.0002 | – | 0.33 | 0.8 | 0.27 | 0.47 | 0.76 | 0.83 | 16 |
| sim_design_composite_v2_opt | 5 (0,1,2,3,4) | 12 / 0.0 / 60.0 | 0.0357 ± 0.0092 | 0.0246 ± 0.0056 | 0.0150 ± 0.0067 | 0.0080 | – | 0.91 | 18.2 | 0.15 | 0.22 | 0.74 | 0.75 | 11 |

Reading:
- **The confidence width is what matters.** With β = 2 the plausible set stays almost the full candidate set for the whole run, the max-variance rule keeps asking far-apart pairs (90 % foregone, median gap 16 s) and the method is worse than every baseline (0.0545). With β = 1 the set shrinks to about 5 % of the candidates by the end, 35 % of design pairs are foregone (median gap 1.2 s) and regret falls to 0.0010 ± 0.0006 (paired difference to β = 2: −0.0535 ± 0.0198, 4/5 seeds). β = 0.5 is not distinguishable from β = 1 for ours and worse for PBO. The same holds for the two baselines that share the rule (`pbo_v2`: 0.0237 → 0.0065; `sim_design_composite_v2`: 0.0302 → 0.0004).
- **Diagnosis 1 is fixed for design duels, not for outcome duels**: outcome pairs are still 80–90 % foregone, but the main method asks only 2 of them.
- **Amplitudes are less shrunk but still shrunk**: slope of ĝĥ 0.36 and of â 0.39 (pilot: 0.24), corr(â, a) 0.83 (pilot joint model: 0.72).
- **Fitting is clean**: 0 non-converged fits in all 317 v2-engine runs (38,040 hyperparameter fits), and for `pbo_eubo` after the prior fix 0 per run at d = 4 and 0.7–2.0 per run at d ≥ 20 (pilot: 33 per run).
- **What did not help** (all worse than the β = 1 main method, most by more than 2 SE): fixed two-phase and interleaved 30/30 schedules (0.10, on the BOPE floor in the median), the offset model (0.0485; median 0.0146), the literal largest-sd action rule (0.0248), EUBO pairs on the v2 model (0.0110), optimistic-maximiser-vs-best pairs (0.0144), hypothetical outcome vectors (0.0402, run at β = 2). The variants other than `_beta1/_beta05` were run at β = 2 for the plausible set (EUBO does not use the set), so their comparison with the β = 1 main method mixes two changes; like-for-like against `ours_v2` (β = 2, 0.0545), paired: EUBO pairs −0.0435 ± 0.0154 (5/5), `opt` pairs −0.0401 ± 0.0234 (4/5), literal largest-sd action rule −0.0297 ± 0.0141 (4/5), hypothetical outcome vectors −0.0143 ± 0.0275 (2/5), offset model −0.0059 ± 0.0305 (2/5), two-phase schedule +0.0484 ± 0.0466 (2/5). So at β = 2 the max-variance pair rule is the worst pair rule, and **the variance-reduction action rule I substituted for the literal one (deviation 2) is not shown to be better — at β = 2 it was worse by 2.1 SE.** None of these variants was rerun at β = 1, so whether EUBO/`opt` pairs or the literal action rule would beat the main method at β = 1 is open; it is one cheap batch (about 2 minutes) and should be run before the method is frozen.
- **The three-action rule asks almost no outcome duels** (2.2 of 60) and uses 9 of the 30 allowed adaptive simulations. Consequently `ours_v2_beta1` and `sim_design_composite_v2_beta1` are the same method to within noise here (+0.0006 ± 0.0005).
- **PBO**: `pbo_eubo` ends on the best corner in the median (0.0249 exactly); `pbo_v2_beta1` does not (0.0065 ± 0.0040, median 0.0031). Ours − `pbo_v2_beta1` = −0.0055 ± 0.0039 (4/5): 1.4 SE, not distinguishable by the pre-stated criterion. Ours − `pbo_eubo` = −0.0143 ± 0.0064 (4/5): 2.2 SE.

## 4. All cells

### Final regret at 60 comparisons, mean ± SE (seeds); references in raw U units

| a | λ | noise target | dimension | setting | ours v2 | sim+design v2 | PBO v2 | PBO-EUBO | BOPE | best corner | BOPE floor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bump d_a=1 | 1 | 0.3 | native d=4 | – | 0.0025 ± 0.0013 (3) | 0.0030 ± 0.0010 (3) | 0.0102 ± 0.0005 (3) | – | 0.0066 ± 0.0012 (5) † | 0.0865 | 0.0049 |
| bump d_a=2 | 1 | 0.3 | lifted d=20 | – | 0.0288 ± 0.0066 (3) | 0.0304 ± 0.0039 (3) | 0.0467 ± 0.0147 (3) | – | 0.0452 ± 0.0178 (3) † | 0.0711 | 0.0321 |
| bump d_a=2 | 1 | 0.3 | native d=4 | – | 0.0049 ± 0.0033 (3) | 0.0017 ± 0.0006 (3) | 0.0027 ± 0.0014 (3) | – | 0.0200 ± 0.0039 (5) † | 0.1007 | 0.0237 |
| bump d_a=4 | 1 | 0.3 | lifted d=10 | – | 0.0332 ± 0.0185 (3) | 0.0102 ± 0.0042 (3) | 0.0202 ± 0.0037 (3) | 0.0317 ± 0.0085 (3) | 0.2127 ± 0.0424 (3) † | 0.0870 | 0.1616 |
| bump d_a=4 | 1 | 0.3 | lifted d=20 | – | 0.0308 ± 0.0098 (3) | 0.0467 ± 0.0060 (3) | 0.0511 ± 0.0192 (3) | 0.0768 ± 0.0097 (3) | 0.1854 ± 0.0131 (3) † | 0.0928 | 0.1751 |
| bump d_a=4 | 1 | 0.3 | lifted d=20 | N_S init=200 | 0.0388 ± 0.0084 (3) | 0.0430 ± 0.0147 (3) | – | – | – | 0.0928 | 0.1751 |
| bump d_a=4 | 1 | 0.3 | lifted d=50 | – | 0.0783 ± 0.0276 (2) | 0.0942 ± 0.0120 (2) | 0.0780 ± 0.0093 (2) | – | 0.2100 ± 0.0534 (3) † | 0.0969 | 0.1789 |
| bump d_a=4 | 1 | 0.3 | native d=4 | – | 0.0024 ± 0.0015 (3) | 0.0007 ± 0.0001 (3) | 0.0036 ± 0.0019 (3) | – | 0.1463 ± 0.0026 (5) † | 0.1406 | 0.1486 |
| held-back | 0 | 0.2 | native d=4 | – | 0.0014 ± 0.0004 (5) | 0.0012 ± 0.0004 (5) | 0.0025 ± 0.0016 (5) | – | – | 0.0295 | 0.0000 |
| held-back | 1 | 0.2 | native d=4 | – | 0.0001 ± 0.0001 (5) | 0.0001 ± 0.0001 (5) | 0.0004 ± 0.0002 (5) | 0.0151 ± 0.0061 (5) | – | 0.0249 | 0.0948 |
| held-back | 1 | 0.2 | padded d=20 | – | 0.0009 ± 0.0002 (3) | – | – | – | – | 0.0249 | 0.0948 |
| held-back | 1 | 0.2 | padded d=50 | – | 0.0373 ± 0.0205 (3) | – | – | – | – | 0.0249 | 0.0948 |
| held-back | 0 | 0.3 | native d=4 | – | 0.0031 ± 0.0016 (5) | 0.0049 ± 0.0015 (5) | 0.0118 ± 0.0049 (5) | 0.0112 ± 0.0052 (5) | 0.0013 ± 0.0006 (5) † | 0.0295 | 0.0000 |
| held-back | 0.3 | 0.3 | native d=4 | – | 0.0009 ± 0.0004 (3) | 0.0011 ± 0.0010 (3) | 0.0067 ± 0.0033 (3) | – | 0.0069 ± 0.0010 (5) † | 0.0100 | 0.0057 |
| held-back | 1 | 0.3 | lifted d=10 | – | 0.0177 ± 0.0073 (5) | 0.0201 ± 0.0029 (5) | 0.0084 ± 0.0023 (5) | 0.0426 ± 0.0194 (5) | 0.1785 ± 0.0432 (3) | 0.0055 | 0.1813 |
| held-back | 1 | 0.3 | lifted d=20 | – | 0.0565 ± 0.0308 (5) | 0.0425 ± 0.0119 (5) | 0.0452 ± 0.0143 (5) | 0.0408 ± 0.0085 (5) | 0.2337 ± 0.0309 (3) | 0.0002 | 0.2291 |
| held-back | 1 | 0.3 | lifted d=50 | – | 0.1201 ± 0.0298 (3) | 0.0961 ± 0.0043 (3) | 0.1169 ± 0.0366 (3) | 0.1257 ± 0.0247 (3) | 0.2262 ± 0.0391 (3) | 0.0000 | 0.2348 |
| held-back | 1 | 0.3 | native d=4 | – | 0.0010 ± 0.0006 (5) | 0.0004 ± 0.0002 (5) | 0.0065 ± 0.0040 (5) | 0.0154 ± 0.0061 (5) | 0.0960 ± 0.0022 (5) | 0.0249 | 0.0948 |
| held-back | 1 | 0.3 | native d=4 | c_D=2 | 0.0023 ± 0.0010 (5) | 0.0062 ± 0.0032 (5) | – | – | – | 0.0249 | 0.0948 |
| held-back | 1 | 0.3 | native d=4 | c_D=4 | 0.0015 ± 0.0011 (5) | 0.0016 ± 0.0008 (5) | – | – | – | 0.0249 | 0.0948 |
| held-back | 1 | 0.3 | padded d=20 | – | 0.0063 ± 0.0034 (5) | 0.0033 ± 0.0021 (5) | 0.0101 ± 0.0050 (5) | 0.0398 ± 0.0271 (5) | 0.1019 ± 0.0037 (2) | 0.0249 | 0.0948 |
| held-back | 1 | 0.3 | padded d=50 | – | 0.0036 ± 0.0033 (3) | 0.0549 ± 0.0185 (3) | 0.0100 ± 0.0071 (3) | 0.0190 ± 0.0134 (3) | 0.1148 ± 0.0090 (2) | 0.0249 | 0.0948 |
| held-back | 3 | 0.3 | native d=4 | – | 0.0000 ± 0.0000 (3) | 0.0000 ± 0.0000 (3) | 0.0000 ± 0.0000 (3) | – | 0.5660 ± 0.0059 (5) † | 0.0000 | 0.5651 |
| held-back | 1 | 0.4 | native d=4 | – | 0.0047 ± 0.0026 (5) | 0.0049 ± 0.0020 (5) | 0.0030 ± 0.0009 (5) | – | – | 0.0249 | 0.0948 |

† BOPE log derived by rescoring (same queries and recommendations; BOPE never sees a design comparison).


### Paired differences in final regret (negative = first better), mean ± SE, [seeds where first is better / seeds]

| a | λ | noise | dimension | setting | ours v2 − PBO v2 | ours v2 − PBO-EUBO | ours v2 − sim+design v2 | ours v2 − BOPE | sim+design v2 − PBO v2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bump d_a=1 | 1 | 0.3 | native d=4 | – | -0.0077 ± 0.0017 [3/3] | – | -0.0005 ± 0.0008 [1/3] | -0.0052 ± 0.0017 [3/3] | -0.0072 ± 0.0012 [3/3] |
| bump d_a=2 | 1 | 0.3 | lifted d=20 | – | -0.0179 ± 0.0157 [2/3] | – | -0.0016 ± 0.0060 [1/3] | -0.0164 ± 0.0123 [2/3] | -0.0164 ± 0.0112 [2/3] |
| bump d_a=2 | 1 | 0.3 | native d=4 | – | 0.0022 ± 0.0039 [1/3] | – | 0.0032 ± 0.0028 [0/3] | -0.0128 ± 0.0068 [3/3] | -0.0010 ± 0.0018 [1/3] |
| bump d_a=4 | 1 | 0.3 | lifted d=10 | – | 0.0131 ± 0.0196 [1/3] | 0.0016 ± 0.0122 [2/3] | 0.0231 ± 0.0145 [0/3] | -0.1795 ± 0.0239 [3/3] | -0.0100 ± 0.0054 [3/3] |
| bump d_a=4 | 1 | 0.3 | lifted d=20 | – | -0.0203 ± 0.0284 [2/3] | -0.0461 ± 0.0026 [3/3] | -0.0159 ± 0.0069 [3/3] | -0.1546 ± 0.0178 [3/3] | -0.0043 ± 0.0220 [1/3] |
| bump d_a=4 | 1 | 0.3 | lifted d=20 | N_S init=200 | – | – | -0.0041 ± 0.0230 [2/3] | – | – |
| bump d_a=4 | 1 | 0.3 | lifted d=50 | – | 0.0003 ± 0.0370 [1/2] | – | -0.0160 ± 0.0396 [1/2] | -0.1472 ± 0.1162 [2/2] | 0.0162 ± 0.0026 [0/2] |
| bump d_a=4 | 1 | 0.3 | native d=4 | – | -0.0012 ± 0.0032 [2/3] | – | 0.0017 ± 0.0014 [0/3] | -0.1424 ± 0.0040 [3/3] | -0.0029 ± 0.0020 [2/3] |
| held-back | 0 | 0.2 | native d=4 | – | -0.0012 ± 0.0019 [2/5] | – | 0.0002 ± 0.0005 [3/5] | – | -0.0014 ± 0.0018 [3/5] |
| held-back | 1 | 0.2 | native d=4 | – | -0.0003 ± 0.0003 [3/5] | -0.0149 ± 0.0060 [5/5] | 0.0001 ± 0.0001 [2/5] | – | -0.0003 ± 0.0002 [5/5] |
| held-back | 0 | 0.3 | native d=4 | – | -0.0087 ± 0.0052 [5/5] | -0.0081 ± 0.0060 [3/5] | -0.0018 ± 0.0017 [3/5] | 0.0018 ± 0.0018 [3/5] | -0.0069 ± 0.0058 [4/5] |
| held-back | 0.3 | 0.3 | native d=4 | – | -0.0058 ± 0.0029 [2/3] | – | -0.0003 ± 0.0009 [1/3] | -0.0064 ± 0.0017 [3/3] | -0.0055 ± 0.0029 [2/3] |
| held-back | 1 | 0.3 | lifted d=10 | – | 0.0093 ± 0.0063 [1/5] | -0.0249 ± 0.0224 [3/5] | -0.0023 ± 0.0093 [4/5] | -0.1557 ± 0.0393 [3/3] | 0.0116 ± 0.0031 [0/5] |
| held-back | 1 | 0.3 | lifted d=20 | – | 0.0113 ± 0.0380 [2/5] | 0.0157 ± 0.0342 [3/5] | 0.0140 ± 0.0193 [3/5] | -0.2029 ± 0.0275 [3/3] | -0.0027 ± 0.0220 [2/5] |
| held-back | 1 | 0.3 | lifted d=50 | – | 0.0031 ± 0.0226 [1/3] | -0.0057 ± 0.0500 [2/3] | 0.0240 ± 0.0335 [1/3] | -0.1062 ± 0.0258 [3/3] | -0.0208 ± 0.0382 [2/3] |
| held-back | 1 | 0.3 | native d=4 | – | -0.0055 ± 0.0039 [4/5] | -0.0143 ± 0.0064 [4/5] | 0.0006 ± 0.0005 [2/5] | -0.0950 ± 0.0025 [5/5] | -0.0061 ± 0.0038 [5/5] |
| held-back | 1 | 0.3 | native d=4 | c_D=2 | – | – | -0.0039 ± 0.0031 [3/5] | – | – |
| held-back | 1 | 0.3 | native d=4 | c_D=4 | – | – | -0.0000 ± 0.0012 [2/5] | – | – |
| held-back | 1 | 0.3 | padded d=20 | – | -0.0038 ± 0.0053 [4/5] | -0.0335 ± 0.0265 [4/5] | 0.0029 ± 0.0049 [3/5] | -0.0952 ± 0.0006 [2/2] | -0.0067 ± 0.0062 [4/5] |
| held-back | 1 | 0.3 | padded d=50 | – | -0.0065 ± 0.0086 [2/3] | -0.0155 ± 0.0149 [3/3] | -0.0514 ± 0.0154 [3/3] | -0.1146 ± 0.0092 [2/2] | 0.0449 ± 0.0202 [0/3] |
| held-back | 3 | 0.3 | native d=4 | – | 0.0000 ± 0.0000 [0/3] | – | 0.0000 ± 0.0000 [0/3] | -0.5641 ± 0.0103 [3/3] | 0.0000 ± 0.0000 [0/3] |
| held-back | 1 | 0.4 | native d=4 | – | 0.0017 ± 0.0031 [3/5] | – | -0.0002 ± 0.0035 [3/5] | – | 0.0020 ± 0.0018 [2/5] |


Diagnostics per cell (action split, regret at 20 and 40 comparisons, slopes, corr(â, a), outcome-model RMSE, wall time): third table of `results_v2/compact.md`; full per-cell tables with foregone-pair shares: `results_v2/summary_dims.md`, `summary_regime.md`, `summary_lifted_interior.md`. Regret curves at d = 4: `figures/v2_re37_native_curves.png`.

### Before / after (pilot method against v2), same simulated human

The pilot ran under the pilot noise rule (target 0.2), so v2 was also run under that rule. Pilot numbers are from `results/pilot_re37` and `results/timing_padded` (pilot code, i.e. before the output-scale prior fix); v2 numbers from `results_v2/noise020`.

| cell (noise target 0.2) | pilot `ours_joint` (two-phase, EUBO) | best pilot variant of ours | v2 `ours_v2_beta1` | pilot `pbo_eubo` | v2-code `pbo_eubo` | `pbo_v2_beta1` | BOPE (pilot) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| λ = 0, d = 4 | 0.0022 ± 0.0006 (5) | 0.0021 ± 0.0010 (offset, 5) | 0.0014 ± 0.0004 (5) | 0.0216 ± 0.0069 (5) | not run | 0.0025 ± 0.0016 (5) | 0.0016 ± 0.0010 (5) |
| λ = 1, d = 4 | 0.0278 ± 0.0149 (5) | 0.0155 ± 0.0062 (interleaved, 5) | 0.0001 ± 0.0001 (5) | 0.0222 ± 0.0060 (5) | 0.0151 ± 0.0061 (5) | 0.0004 ± 0.0002 (5) | 0.1015 ± 0.0018 (5) |
| λ = 1, padded d = 20 | 0.0932 (1 seed) | – | 0.0009 ± 0.0002 (3) | not run | not run | not run | not run |
| λ = 1, padded d = 50 | 0.0964 (1 seed) | – | 0.0373 ± 0.0205 (3) | 0.0497 (1 seed) | not run | not run | not run |

Under the v2 noise rule (target 0.3) the pilot method was not rerun; the v2 numbers are in the table above (λ = 1: 0.0010 at d = 4, 0.0063 padded d = 20, 0.0036 padded d = 50; λ = 0, d = 4: 0.0031 ± 0.0016 against BOPE 0.0013 ± 0.0006, paired +0.0018 ± 0.0018, i.e. the "ours ≈ BOPE at λ = 0" pattern holds but ours is not better). λ = 0 at padded/lifted d was not run.

Wall time per run (one thread, 4 runs in parallel): `ours_v2_beta1` 15–17 s at d = 4, 24–26 s at d = 20, 35–37 s at d = 50 (pilot `ours_joint`: 110, 126, 187 s); `pbo_v2_beta1` 5–7 s; `pbo_eubo` 16–33 s; `bope` 134 s (d = 4), 210–230 s (d = 20), 356–360 s (d = 50).

## 5. Dimension: padded against lifted (figure `figures/v2_re37_dims.png`)

**Padded (extra variables inactive).** The joint method is no longer on the BOPE floor: 0.0010, 0.0063, 0.0036 at d = 4, 20, 50 (floor 0.0948). Why it was on the floor in the pilot: the hyperparameter fit switched the a-part off (ρ → 0.03) because EUBO's 30 design duels against the incumbent carried no usable information about a; in v2 ρ stays at 1.4 and corr(â, a) is 0.83–0.88 at d = 20–50. The a-kernel had per-variable lengthscales all along; in v2 they separate active from inactive variables only mildly (median 1.0 against 2.6).
But **the manager's hypothesis (1) is confirmed: padding does not separate our method from PBO.** `pbo_v2_beta1` is also flat in d (0.0065, 0.0101, 0.0100), and ours − PBO v2 is −0.0038 ± 0.0053 (d = 20, 4/5) and −0.0065 ± 0.0086 (d = 50, 2/3): same sign in all three dimensions, never 2 SE. Against `pbo_eubo` the differences are larger (−0.034 ± 0.027, −0.016 ± 0.015) but equally unresolved. Against `sim_design_composite_v2_beta1` ours is tied at d = 4 and 20 and better at d = 50 (−0.0514 ± 0.0154, 3/3 seeds, the one resolved difference; 16 outcome duels were asked there).

**Lifted, held-back a (outcomes depend on all variables).** Every method degrades with d and they converge: at d = 50 ours 0.120, sim+design 0.096, PBO v2 0.117, PBO-EUBO 0.126, BOPE 0.226. Ours is *not* better than PBO at any lifted dimension, and at d = 10 PBO v2 is better (0.0084 against 0.0177; +0.0093 ± 0.0063). **Hypothesis (2) — that our advantage appears once the outcomes depend on many variables — is not supported.** These tasks are, however, poor discriminators: the best cube vertex has regret 0.0055, 0.0002, 0.0000 at d = 10, 20, 50 (the table above), i.e. the optimum is a corner, and the task itself changes with d (u_opt and the BOPE floor grow).

**Lifted, interior optimum** (added at 12:12; `bump` a on 4 coordinates, selected by the rule in 0.1.6: BOPE floor 9.8–10.9 s, best corner 5.3–5.9 s; the d_a = 2 variant fails the rule on the floor, 1.8–1.9 s). 3 seeds (2 at d = 50). `*_exacth` = oracle simulator (true h everywhere, no outcome GP). BOPE by rescoring.

**lifted_interior: λ = 1, lifted d=10** (-0.21167 = u_opt)


| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | slope ĝĥ | slope â | corr â | corr Û |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 52 / 60.0 / 0.0 | 0.1700 ± 0.0671 | 0.1570 ± 0.0451 | 0.2127 ± 0.0424 | 0.1721 | – | – | – | – |
| ours_v2_beta1 | 3 (0,1,2) | 30 / 6.7 / 53.3 | 0.0346 ± 0.0077 | 0.0407 ± 0.0111 | 0.0332 ± 0.0185 | 0.0169 | 0.39 | 0.16 | 0.50 | 0.67 |
| ours_v2_beta1_exacth | 3 (0,1,2) | 0 / 4.0 / 56.0 | 0.0518 ± 0.0121 | 0.0222 ± 0.0066 | 0.0160 ± 0.0014 | 0.0146 | 0.28 | 0.23 | 0.52 | 0.66 |
| pbo_eubo | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0949 ± 0.0259 | 0.0424 ± 0.0048 | 0.0317 ± 0.0085 | 0.0334 | – | – | – | 0.42 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0767 ± 0.0128 | 0.0312 ± 0.0085 | 0.0202 ± 0.0037 | 0.0192 | – | – | – | 0.81 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 26 / 0.0 / 60.0 | 0.0655 ± 0.0107 | 0.0299 ± 0.0039 | 0.0102 ± 0.0042 | 0.0076 | 0.32 | 0.37 | 0.78 | 0.83 |
| sim_design_composite_v2_beta1_exacth | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0540 ± 0.0164 | 0.0364 ± 0.0105 | 0.0438 ± 0.0134 | 0.0517 | 0.29 | 0.36 | 0.75 | 0.81 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0131 ± 0.0196 | 1/3 |
| ours_v2_beta1 − pbo_eubo | 0.0016 ± 0.0122 | 2/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0231 ± 0.0145 | 0/3 |
| ours_v2_beta1 − bope | -0.1795 ± 0.0239 | 3/3 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | -0.0042 ± 0.0025 | 2/3 |
| ours_v2_beta1_exacth − ours_v2_beta1 | -0.0173 ± 0.0194 | 2/3 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | -0.0279 ± 0.0148 | 2/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0100 ± 0.0054 | 3/3 |
**lifted_interior: λ = 1, lifted d=20** (-0.19928 = u_opt)


| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | slope ĝĥ | slope â | corr â | corr Û |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 72 / 60.0 / 0.0 | 0.0983 ± 0.0325 | 0.1433 ± 0.0252 | 0.1854 ± 0.0131 | 0.1947 | – | – | – | – |
| ours_v2_beta1 | 3 (0,1,2) | 45 / 8.0 / 52.0 | 0.0509 ± 0.0033 | 0.0568 ± 0.0078 | 0.0308 ± 0.0098 | 0.0375 | 0.47 | 0.14 | 0.44 | 0.61 |
| ours_v2_beta1_exacth | 3 (0,1,2) | 0 / 5.3 / 54.7 | 0.0564 ± 0.0055 | 0.0497 ± 0.0043 | 0.0450 ± 0.0091 | 0.0422 | 0.44 | 0.24 | 0.65 | 0.73 |
| pbo_eubo | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0857 ± 0.0237 | 0.0610 ± 0.0079 | 0.0768 ± 0.0097 | 0.0783 | – | – | – | 0.24 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.1057 ± 0.0007 | 0.0769 ± 0.0099 | 0.0511 ± 0.0192 | 0.0556 | – | – | – | 0.53 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 44 / 0.0 / 60.0 | 0.1065 ± 0.0258 | 0.0442 ± 0.0060 | 0.0467 ± 0.0060 | 0.0460 | 0.43 | 0.10 | 0.41 | 0.57 |
| sim_design_composite_v2_beta1_exacth | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.1076 ± 0.0059 | 0.0912 ± 0.0123 | 0.0596 ± 0.0056 | 0.0594 | 0.35 | 0.17 | 0.56 | 0.63 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0203 ± 0.0284 | 2/3 |
| ours_v2_beta1 − pbo_eubo | -0.0461 ± 0.0026 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0159 ± 0.0069 | 3/3 |
| ours_v2_beta1 − bope | -0.1546 ± 0.0178 | 3/3 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | -0.0061 ± 0.0108 | 2/3 |
| ours_v2_beta1_exacth − ours_v2_beta1 | 0.0142 ± 0.0188 | 1/3 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | -0.0146 ± 0.0133 | 2/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0043 ± 0.0220 | 1/3 |
**lifted_interior: λ = 1, lifted d=50** (-0.19441 = u_opt)


| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | slope ĝĥ | slope â | corr â | corr Û |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 132 / 60.0 / 0.0 | 0.1222 ± 0.0342 | 0.1864 ± 0.0343 | 0.2100 ± 0.0534 | 0.1790 | – | – | – | – |
| ours_v2_beta1 | 2 (0,1) | 103 / 11.0 / 49.0 | 0.0861 ± 0.0141 | 0.0781 ± 0.0121 | 0.0783 ± 0.0276 | 0.0783 | 0.46 | 0.06 | 0.23 | 0.42 |
| ours_v2_beta1_exacth | 2 (0,1) | 0 / 10.5 / 49.5 | 0.1540 ± 0.0488 | 0.0950 ± 0.0075 | 0.0903 ± 0.0251 | 0.0903 | 0.29 | 0.16 | 0.39 | 0.45 |
| pbo_v2_beta1 | 2 (0,1) | 0 / 0.0 / 60.0 | 0.1001 ± 0.0081 | 0.0913 ± 0.0120 | 0.0780 ± 0.0093 | 0.0780 | – | – | – | 0.61 |
| sim_design_composite_v2_beta1 | 2 (0,1) | 102 / 0.0 / 60.0 | 0.1044 ± 0.0057 | 0.0815 ± 0.0023 | 0.0942 ± 0.0120 | 0.0942 | 0.26 | 0.10 | 0.31 | 0.39 |
| sim_design_composite_v2_beta1_exacth | 2 (0,1) | 0 / 0.0 / 60.0 | 0.0896 ± 0.0230 | 0.0891 ± 0.0065 | 0.0857 ± 0.0009 | 0.0857 | 0.36 | 0.14 | 0.60 | 0.63 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0003 ± 0.0370 | 1/2 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0160 ± 0.0396 | 1/2 |
| ours_v2_beta1 − bope | -0.1472 ± 0.1162 | 2/2 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 0.0122 ± 0.0158 | 1/2 |
| ours_v2_beta1_exacth − ours_v2_beta1 | 0.0120 ± 0.0528 | 1/2 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 0.0046 ± 0.0242 | 1/2 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | 0.0162 ± 0.0026 | 0/2 |
**lifted_interior_NS10d: λ = 1, lifted d=20** (-0.19928 = u_opt)


| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | slope ĝĥ | slope â | corr â | corr Û |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3 (0,1,2) | 200 / 9.7 / 50.3 | 0.0541 ± 0.0093 | 0.0484 ± 0.0051 | 0.0388 ± 0.0084 | 0.0355 | 0.38 | 0.09 | 0.44 | 0.60 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 200 / 0.0 / 60.0 | 0.0551 ± 0.0154 | 0.0734 ± 0.0150 | 0.0430 ± 0.0147 | 0.0410 | 0.50 | 0.14 | 0.55 | 0.66 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0041 ± 0.0230 | 2/3 |

Reading of the interior-optimum lifted runs:
- Ours beats BOPE everywhere (by 0.15–0.18) and beats `pbo_eubo` at d = 20 (−0.046 ± 0.003, 3/3). Against the like-for-like `pbo_v2_beta1` it does not separate: +0.013 ± 0.020 (d = 10), −0.020 ± 0.028 (d = 20), +0.000 ± 0.037 (d = 50).
- **An exact outcome model does not help.** With the true h, ours ends at 0.016, 0.045, 0.090 (d = 10, 20, 50) against 0.033, 0.031, 0.078 with the learned ĥ; paired differences −0.017 ± 0.019, +0.014 ± 0.019, +0.012 ± 0.053. So more simulations cannot buy a separation on these tasks. Consistently, raising the initial simulations at d = 20 from 42 to 200 (N_S = 10 d) cut the outcome-model RMSE on the spread test set from 0.038 to 0.010 (sd of h there: 0.227) and left regret unchanged (0.0388 ± 0.0084 against 0.0308 ± 0.0098); wall time 25 → 65 s per run. N_S = 30 d and BOPE at larger N_S were not run (section 8, E2).
- **Can the outcome GP exploit the lift?** Not structurally: an axis-aligned ARD-RBF kernel cannot represent that h = h0(A x) has intrinsic dimension 4, since every variable is active and none can be switched off. Empirically it still learns the map with few simulations (RMSE 0.038–0.048 on the spread set with 26–103 simulations, 17–21 % of the sd) because RE37's outcomes are smooth low-order polynomials; that would not carry over to a rougher h0. A kernel with a learned linear embedding would be the structural fix; not tried.
- **Where the limit is.** corr(â, a) falls from 0.8 at d = 4 to 0.44–0.50 (d = 10, 20) and 0.23 (d = 50), with exact h as well (0.52, 0.65, 0.39). The unmeasured part depends on 4 coordinates, but the method does not know which, so it has to learn a d-dimensional function from about 50 design duels — the same problem PBO has for U. The simulator removes g∘h from that problem; on these tasks that is worth a head start (regret at 20 comparisons 0.035–0.086 against PBO v2's 0.077–0.106) but not a different final regret at 60.

**The `h_relevance` prior variant** (`ours_v2_hrel`, padded d = 20, run at β = 2 by mistake, see 0.1.8): 0.0280 ± 0.0109 (5 seeds); against `ours_v2` at the same β: −0.146 ± 0.029 (3/3 seeds). It separates the lengthscales much more (active 0.7–1.3, inactive median 5–6) and raises corr(â, a) to 0.85–0.93. It is still worse than the β = 1 main method without it (0.0063), and it was not run at β = 1. It relies on padding being inactive for outcomes and a alike, which this benchmark guarantees by construction, so it should not be used for a headline number.

## 6. Regime map (RE37 only; coarse; seeds in the tables of section 4)

| axis | settings probed | ours vs standard PBO (`pbo_v2_beta1`; `pbo_eubo` where run) | ours vs BOPE | ours vs simulator + design comparisons | what is doing the work |
| --- | --- | --- | --- | --- | --- |
| dimension, padded | d = 4, 20, 50; λ = 1 | PBO v2: −0.0055 ± 0.0039 (4/5), −0.0038 ± 0.0053 (4/5), −0.0065 ± 0.0086 (2/3): consistent sign, none resolved. PBO-EUBO: −0.014 ± 0.006, −0.034 ± 0.027, −0.016 ± 0.015 | −0.095 to −0.115, every seed | tie at d = 4, 20; ours better at d = 50 (−0.051 ± 0.015, 3/3) | design duels + the plausible-set rule; PBO with ARD ignores padding just as well |
| dimension, lifted (corner optimum) | d = 10, 20, 50; λ = 1 | no: +0.009 ± 0.006, +0.011 ± 0.038, +0.003 ± 0.023 | −0.11 to −0.20, every seed | tie | nothing separates; all methods are limited by learning a d-dimensional function from 60 duels |
| dimension, lifted (interior optimum) | d = 10, 20, 50; 2–3 seeds | no: +0.013 ± 0.020, −0.020 ± 0.028, +0.000 ± 0.037 (PBO-EUBO at d = 20: −0.046 ± 0.003, 3/3) | −0.15 to −0.18 | mixed: +0.023 ± 0.015, −0.016 ± 0.007 (3/3), −0.016 ± 0.040 | as above; exact h does not change it |
| weight λ | 0, 0.3, 1, 3 at d = 4 | λ = 0: −0.0087 ± 0.0052 (5/5); 0.3: −0.0058 ± 0.0029 (2/3); 1: −0.0055 ± 0.0039 (4/5); 3: all methods at 0 (the optimum is a cube corner, best-corner regret 0.0000: uninformative) | λ = 0: +0.0018 ± 0.0018 (tie; BOPE's home turf); 0.3: −0.0064 ± 0.0017 (3/3); 1: −0.095; 3: −0.564 | tie everywhere | the simulator: the gain over PBO is largest where a is small, i.e. where knowing g∘h is most of the problem |
| coordinates of a (d_a) | bump a, d_a = 1, 2, 4 at d = 4 (interior optimum), 3 seeds | d_a = 1: −0.0077 ± 0.0017 (3/3); 2: +0.0022 ± 0.0039; 4: −0.0012 ± 0.0032 | −0.005, −0.013, −0.142 (grows with the floor) | tie | no trend with d_a that 3 seeds can show |
| noise level s | target 0.2, 0.3, 0.4 (s = 0.0084, 0.0164, 0.0374) at d = 4, λ = 1 | 0.2: −0.0003 ± 0.0003 (both ≈ 0); 0.3: −0.0055 ± 0.0039; 0.4: +0.0017 ± 0.0031 | not run at 0.2 / 0.4 under v2 code (pilot BOPE at 0.2: 0.1015) | tie at all three | PBO v2 is as good as ours when the human is quiet (0.0004) and when the human is very noisy (0.0030 vs 0.0047); the pilot's PBO-EUBO strength (0.022) was the corner, not the quiet human: with the v2 rule PBO needs no corner |
| comparison budget | 20 / 40 / 60 at d = 4, λ = 1 | at 20: 0.034 vs 0.034; at 40: 0.0016 vs 0.0100 (−0.0084); at 60: 0.0010 vs 0.0065 | at 20 ours is still far better (0.034 vs 0.090) | tie | the simulator gives the advantage in the middle of the budget; at λ = 0 it is visible from 20 on (0.010 vs 0.023) |
| cost ratio c_D / c_O | 1, 2, 4 at d = 4, λ = 1; regret at equal cost-weighted effort (table below) | – | – | no consistent gain: ours asks more outcome duels as c_D rises (2 → 8 → 15) but is resolvably better only at c_D = 2, E = 80 (−0.0029 ± 0.0009, 4/5), resolvably worse at c_D = 2, E = 40 (+0.046 ± 0.010, 0/5), and tied elsewhere | outcome duels are cheap but teach little that design duels plus the simulator do not already give on this task |

Cost-weighted comparison with simulator + design comparisons (E = N_O + c_D·N_D; regret of the last recommendation made within effort E; `scripts/cost_table.py`):

| c_D / c_O | effort E | ours: regret at E | ours N_O / N_D at 60 comparisons | sim+design: regret at E | paired diff (ours − sim+design) | ours better in |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 20 | 0.0338 ± 0.0108 | 2.2 / 57.8 | 0.0253 ± 0.0120 | 0.0085 ± 0.0143 | 2/5 (seeds 0,1,2,3,4) |
| 1 | 40 | 0.0016 ± 0.0007 | 2.2 / 57.8 | 0.0004 ± 0.0002 | 0.0012 ± 0.0007 | 0/5 (seeds 0,1,2,3,4) |
| 1 | 60 | 0.0010 ± 0.0006 | 2.2 / 57.8 | 0.0004 ± 0.0002 | 0.0006 ± 0.0005 | 2/5 (seeds 0,1,2,3,4) |
| 2 | 40 | 0.0749 ± 0.0101 | 7.8 / 52.2 | 0.0287 ± 0.0100 | 0.0462 ± 0.0103 | 0/5 (seeds 0,1,2,3,4) |
| 2 | 80 | 0.0027 ± 0.0021 | 7.8 / 52.2 | 0.0056 ± 0.0027 | -0.0029 ± 0.0009 | 4/5 (seeds 0,1,2,3,4) |
| 2 | 120 | 0.0023 ± 0.0010 | 7.8 / 52.2 | 0.0062 ± 0.0032 | -0.0039 ± 0.0031 | 3/5 (seeds 0,1,2,3,4) |
| 4 | 80 | 0.0304 ± 0.0089 | 14.8 / 45.2 | 0.0317 ± 0.0091 | -0.0013 ± 0.0066 | 2/5 (seeds 0,1,2,3,4) |
| 4 | 160 | 0.0061 ± 0.0048 | 14.8 / 45.2 | 0.0006 ± 0.0004 | 0.0056 ± 0.0050 | 2/5 (seeds 0,1,2,3,4) |
| 4 | 240 | 0.0015 ± 0.0011 | 14.8 / 45.2 | 0.0016 ± 0.0008 | -0.0000 ± 0.0012 | 2/5 (seeds 0,1,2,3,4) |

**(1) Strongest claim the evidence supports.** On RE37 with 60 comparisons, a joint simulator-plus-preference model queried by a plausible-set/max-variance rule recovers from ignoring the unmeasured part (it beats BOPE in every seed of every cell whose BOPE floor is at least 3 s, by roughly the size of that floor) and is never resolvably worse than preference-only BO with the same model and query rule, with a consistent but mostly unresolved advantage of about 0.005 regret (0.3 s) at d = 4 and under padding.

**(2) Proposal claims the evidence contradicts or cannot support yet.**
- *"Human effort stays flat as design dimension grows, while PBO's grows"*: contradicted as a statement about padding (PBO with per-variable lengthscales is equally flat) and not supported on lifted problems (ours degrades as fast as PBO; exact h does not change that).
- *"Outcome comparisons are what make the method efficient"* (advantage over simulator + design comparisons): not supported. The cost-aware rule asks 1–16 outcome duels of 60 and against the no-outcome-duel baseline the paired difference reaches 2 SE in 2 of 22 cells (padded d = 50 and interior-optimum lifted d = 20, both in favour of ours) and is a tie elsewhere; fixed 30/30 schedules are much worse than asking almost none.
- *"Ours beats standard PBO"*: supported against PBO-EUBO at d = 4 (2.2 SE) but that baseline largely sits on the best cube corner; against PBO with the same model and rule the difference is 1.4 SE at best. Not yet a claim.
- *"Ours wins or ties across the whole range between BOPE's and PBO's home turf"*: "ties or wins" holds on RE37 native and padded; "wins" is not established anywhere except against BOPE.
- The offset (two-phase) construction of the fallback theorem is not a competitive practical method here; the joint model is.
- The pre-registered width β = 2 fails; the method needs β = 1, chosen on the development cell.

**(3) Caveats that limit all of the above.** One problem; 2–5 seeds; β and the action rule were chosen on RE37 at d = 4, λ = 1; RE37 with the held-back a fails the task-screening rule of section 7 (best corner 1.5 s), so the d = 4 held-back cells flatter corner-seeking methods; the interior-optimum cells have 2–3 seeds.

## 7. Task screening table (review items 4 and 5), noise target 0.3

Rule, stated before running any method on these tasks: keep a task iff BOPE floor ≥ 3 s, best-corner regret ≥ 3 s and 2 ≤ sd(U)/s ≤ 30 (`scripts/task_table.py`).

| task | d | s | sd(U)/s | err random | BOPE floor / s | best corner / s | on boundary | keep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37, chebyshev, a=held_back, λ=1 | 4 | 0.01644 | 6.4 | 0.061 | 5.8 | 1.5 | 3/4 | no |
| RE32, chebyshev, a=held_back, λ=1 | 4 | 0.003001 | 121.3 | 0.022 | 21.7 | 0.3 | 1/4 | no |
| RE33, chebyshev, a=held_back, λ=1 | 4 | 0.02696 | 159.8 | 0.116 | 0.3 | 0.3 | 3/4 | no |
| RE34, chebyshev, a=held_back, λ=1 | 5 | 0.03279 | 3.7 | 0.098 | 0.0 | 0.0 | 5/5 | no |
| RE41, chebyshev, a=held_back, λ=1 | 7 | 0.01254 | 4.5 | 0.091 | 3.1 | 0.8 | 5/7 | no |
| RE37, chebyshev, a=bump[0, 1, 2, 3], λ=1 | 4 | 0.01644 | 8.2 | 0.048 | 9.0 | 8.5 | 1/4 | yes |
| RE32, chebyshev, a=bump[0, 1, 2, 3], λ=1 | 4 | 0.003001 | 94.7 | 0.005 | 239.6 | 192.8 | 0/4 | no |
| RE33, chebyshev, a=bump[0, 1, 2, 3], λ=1 | 4 | 0.02696 | 3.8 | 0.105 | 11.9 | 11.9 | 0/4 | yes |
| RE34, chebyshev, a=bump[0, 1, 2, 3], λ=1 | 5 | 0.03279 | 4.0 | 0.092 | 1.7 | 1.7 | 1/5 | no |
| RE41, chebyshev, a=bump[0, 1, 2, 3], λ=1 | 7 | 0.01254 | 4.9 | 0.078 | 0.8 | 3.0 | 3/7 | no |

None of the five wave-1 tasks with a held-back objective passes (RE37 and RE41 fail on the corner, RE33 and RE34 have no BOPE floor, RE32 and RE33 have latent scales above 100 under this noise rule). With the interior `bump` a on four coordinates RE37 and RE33 pass. Lifted RE37 tasks: held-back a fails at every d (corner regret 0.0–0.3 s); `bump` d_a = 4 passes at d = 10, 20, 50 (floor 9.8–10.9 s, corner 5.3–5.9 s); `bump` d_a = 2 fails (floor 1.8–1.9 s). CTS1 was not validated (constraints are still ignored and its optimum was flagged in notes/04); it cannot be used yet. The GP-sampled h (E5) was not built.

Screening for E5 (0.1.10), all candidates in the order of the rule (`results_v2/task_table_E5.md`):

| task | d | s | sd(U)/s | err random | BOPE floor / s | best corner / s | on boundary | keep (3 s rule; E5 needs 4 s where the corner value is a bound "(≤)") |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37, chebyshev, a=bump[1], λ=1 | 4 | 0.01644 | 5.9 | 0.069 | 12.7 | 11.7 | 2/4 | yes |
| RE37, chebyshev, a=bump[1], λ=1, lifted | 10 | 0.01644 | 4.9 | 0.086 | 14.7 | 3.2 | 6/10 | yes |
| RE37, chebyshev, a=bump[1], λ=1, lifted | 20 | 0.01644 | 4.7 | 0.095 | 15.8 | 3.1 (≤) | 14/20 | yes |
| RE37, chebyshev, a=bump[1], λ=1, lifted | 50 | 0.01644 | 4.6 | 0.108 | 14.8 | 3.1 (≤) | 36/50 | yes |
| RE37, chebyshev, a=bump[1], λ=2 | 4 | 0.01644 | 9.6 | 0.052 | 27.0 | 14.3 | 2/4 | yes |
| RE37, chebyshev, a=bump[1], λ=2, lifted | 10 | 0.01644 | 9.1 | 0.059 | 29.5 | 6.3 | 6/10 | yes |
| RE37, chebyshev, a=bump[1], λ=2, lifted | 20 | 0.01644 | 9.1 | 0.065 | 31.6 | 6.2 (≤) | 14/20 | yes |
| RE37, chebyshev, a=bump[1], λ=2, lifted | 50 | 0.01644 | 9.2 | 0.071 | 29.7 | 6.1 (≤) | 36/50 | yes |
| RE37, chebyshev, a=bump[0], λ=1 | 4 | 0.01644 | 6.8 | 0.058 | 0.3 | 5.3 | 2/4 | no |
| RE37, chebyshev, a=bump[0], λ=1, lifted | 10 | 0.01644 | 5.5 | 0.078 | 0.3 | 3.1 | 4/10 | no |
| RE37, chebyshev, a=bump[0], λ=1, lifted | 20 | 0.01644 | 5.2 | 0.091 | 0.0 | 3.1 (≤) | 10/20 | no |
| RE37, chebyshev, a=bump[0], λ=1, lifted | 50 | 0.01644 | 4.8 | 0.103 | 0.3 | 3.1 (≤) | 24/50 | no |
| RE37, chebyshev, a=bump[0], λ=2 | 4 | 0.01644 | 10.7 | 0.043 | 0.6 | 8.3 | 2/4 | no |
| RE37, chebyshev, a=bump[0], λ=2, lifted | 10 | 0.01644 | 9.8 | 0.055 | 0.6 | 6.1 | 4/10 | no |
| RE37, chebyshev, a=bump[0], λ=2, lifted | 20 | 0.01644 | 9.6 | 0.062 | 0.1 | 6.1 (≤) | 11/20 | no |
| RE37, chebyshev, a=bump[0], λ=2, lifted | 50 | 0.01644 | 9.4 | 0.067 | 0.6 | 6.1 (≤) | 24/50 | no |
| RE37, chebyshev, a=bump[0], λ=4 | 4 | 0.01644 | 19.6 | 0.028 | 1.2 | 14.4 | 2/4 | no |
| RE37, chebyshev, a=bump[0], λ=4, lifted | 10 | 0.01644 | 18.9 | 0.037 | 1.3 | 12.2 | 4/10 | no |
| RE37, chebyshev, a=bump[0], λ=4, lifted | 20 | 0.01644 | 18.8 | 0.039 | 0.1 | 12.2 (≤) | 11/20 | no |
| RE37, chebyshev, a=bump[0], λ=4, lifted | 50 | 0.01644 | 18.7 | 0.042 | 1.3 | 12.2 (≤) | 24/50 | no |
| RE37, chebyshev, a=bump[0, 1], λ=1 | 4 | 0.01644 | 8.1 | 0.050 | 1.4 | 6.1 | 1/4 | no |
| RE37, chebyshev, a=bump[0, 1], λ=1, lifted | 10 | 0.01644 | 6.0 | 0.065 | 1.8 | 4.3 | 6/10 | no |
| RE37, chebyshev, a=bump[0, 1], λ=1, lifted | 20 | 0.01644 | 5.5 | 0.076 | 1.9 | 4.3 (≤) | 14/20 | no |
| RE37, chebyshev, a=bump[0, 1], λ=1, lifted | 50 | 0.01644 | 5.0 | 0.084 | 1.9 | 4.3 (≤) | 26/50 | no |
| RE37, chebyshev, a=bump[0, 1], λ=2 | 4 | 0.01644 | 12.3 | 0.035 | 3.2 | 10.3 | 1/4 | yes |
| RE37, chebyshev, a=bump[0, 1], λ=2, lifted | 10 | 0.01644 | 10.4 | 0.040 | 3.7 | 8.6 | 6/10 | yes |
| RE37, chebyshev, a=bump[0, 1], λ=2, lifted | 20 | 0.01644 | 10.0 | 0.045 | 3.9 | 8.6 (≤) | 14/20 | yes |
| RE37, chebyshev, a=bump[0, 1], λ=2, lifted | 50 | 0.01644 | 9.6 | 0.048 | 3.7 | 8.6 (≤) | 32/50 | yes |
| RE37, chebyshev, a=bump[0, 1, 2, 3], λ=2 | 4 | 0.01644 | 12.5 | 0.033 | 19.3 | 13.8 | 0/4 | yes |
| RE37, chebyshev, a=bump[0, 1, 2, 3], λ=2, lifted | 10 | 0.01644 | 10.5 | 0.038 | 20.8 | 11.2 | 3/10 | yes |
| RE37, chebyshev, a=bump[0, 1, 2, 3], λ=2, lifted | 20 | 0.01644 | 10.0 | 0.041 | 21.8 | 11.7 (≤) | 8/20 | yes |
| RE37, chebyshev, a=bump[0, 1, 2, 3], λ=2, lifted | 50 | 0.01644 | 9.6 | 0.041 | 22.0 | 12.0 (≤) | 22/50 | yes |
| RE37, chebyshev, a=held_back, λ=1, lifted | 10 | 0.01644 | 5.3 | 0.075 | 11.0 | 0.3 | 8/10 | no |
| RE37, chebyshev, a=held_back, λ=1, lifted | 20 | 0.01644 | 5.0 | 0.081 | 13.9 | 0.0 (≤) | 12/20 | no |
| RE37, chebyshev, a=held_back, λ=1, lifted | 50 | 0.01644 | 4.8 | 0.081 | 14.3 | 0.0 (≤) | 26/50 | no |

## 8. Slurm experiments that would confirm or kill the main claim (task files written, nothing submitted)

Task files are in `results_v2/slurm_tasks/` (one `pmpbo.run` line per run, one thread each, outputs under `/pscratch/sd/i/istewart/prefbo_runs/<experiment>`), for `scripts/slurm_node.sh` with `CODE_DIR=/global/u2/i/istewart/prefBO/code_v2` and `NPAR=126`; `python scripts/check_runs.py <file>` prints done / failed / missing per method with the recorded errors and can write the missing lines to a rerun file. Estimates are from `make_tasks.py --dry-run` with the per-run times measured here (single thread on a loaded login node); the N_S > 2(d+1) lines are **extrapolated, not measured**, except d = 20, N_S = 200 (65 s for ours).

| # | question | task file | content | runs | estimate |
| --- | --- | --- | --- | --- | --- |
| E1 | Does "beats BOPE, ties-or-beats PBO v2" hold on screened tasks with 20 seeds? | `E1_confirm.tasks` | RE37 and RE33 with `bump` a on coordinates 0–3 (the two tasks that pass the rule; add further RE problems only after running `task_table.py` on them), λ ∈ {0, 1}, native d, budget 60, six methods (ours v2, sim+design v2, PBO v2, PBO-EUBO, BOPE, oracle), seeds 0–19 | 480 | 4.5 core-hours; a few node-minutes at 126 parallel; the longest single run (BOPE) takes about 3 min |
| E2 | Is the lifted-dimension null result a simulation-budget artefact? | `E2_dim_NS.tasks` | same two tasks lifted to d ∈ {10, 20, 50}, λ = 1, seeds 0–9; default N_S for seven methods (incl. the two exact-h ablations and both PBOs); N_S init ∈ {10d, 30d} at d = 10, 20 and 10d at d = 50 for ours v2, sim+design v2, BOPE | 720 | default-N_S part 5.6 core-hours; large-N_S part extrapolated at 20–40 core-hours, dominated by BOPE refitting a GP on 500–600 simulations 30 times (allow 2 h wall for the node) |
| E3 | Noise level × budget: where does the simulator's advantage over PBO v2 appear and vanish? | `E3_noise_budget.tasks` | same two tasks, native d, λ = 1, target error ∈ {0.2, 0.3, 0.4}, budget 120, five methods, seeds 0–19 | 600 | 24 core-hours (budget-120 runs scaled quadratically); under 30 node-minutes |
| E5 | Pre-registered (0.1.10): does the dimension advantage appear when d_a is small and the budget is larger? | `E5_theorem_regime.tasks` (+ `E5_optional_heldback_fails_rule.tasks`, 300 runs, fails the task rule) | lifted RE37, `bump` a: d_a = 1 (coordinate 1, λ = 2), d_a = 2 (coordinates 0–1, λ = 2), d_a = 4 (λ = 1 and λ = 2); d ∈ {4, 10, 20, 50}; budget 150, checkpoints every 10; seven methods; seeds 0–9; plus N_S init = 10 d for ours at d = 20, 50 | 1200 (1500 with the optional file) | `make_tasks --dry-run`: 21 core-hours per a-setting (budget-150 runs scaled quadratically from budget 60), about 85 core-hours for the four settings, plus the 80 large-N_S runs (extrapolated, 10–25 core-hours): roughly 100–110 core-hours ≈ 50–55 node-minutes of work at 126 parallel; the slowest single run (BOPE, d = 50, budget 150) is extrapolated at 25–40 min. Request 2 h. All caches (ranges, statistics, optima, reference numbers) for these tasks are already in `code_v2/pmpbo/data/`, so the 126 processes only read them |
| E4 | Is there any cost ratio at which outcome duels pay? | `E4_cost.tasks` | same two tasks, native d, λ = 1, c_D ∈ {1, 2, 4, 8}, ours v2 and sim+design v2, seeds 0–19 | 320 | 1.3 core-hours |

Decision rules to fix before submitting: the main claim survives if, on both E1 tasks, ours − PBO v2 < 0 with |mean| ≥ 2 SE at λ = 0 or λ = 1 and ours − BOPE < 0 at λ = 1; the dimension claim survives only if in E2 ours − PBO v2 becomes negative by ≥ 2 SE at some (d, N_S) *and* the exact-h ablation is better than PBO v2 — if exact h is not better, no simulation budget can help and the claim should be dropped.

## 9. Diff summary for promoting code_v2 to the main code

New files: `pmpbo/laplace.py`; `pmpbo/methods/v2.py`; `pmpbo/tests/test_v2.py`; `scripts/summarize_v2.py`, `compact_tables.py`, `cost_table.py`, `task_table.py`, `rescore_bope.py`, `run_batch.py`, `check_runs.py`; `pmpbo/data/refs.json` (derived cache).
Log fields added for the audit harness (every engine, before the E5 task file was generated): `code_version` (SHA-256 prefix over `pmpbo/**/*.py` without tests), `outcome_ranges` (lo/hi of the normalisation), `x_opt` (cached optimiser), `refs`, `engine`, and per checkpoint `hyper` (output scale, ρ, every lengthscale of the preference model(s), duel count, and the outcome GP's lengthscales) — written whether or not diagnostics are on (`pmpbo/util.py::code_version, audit_fields`; `_hyper` in both engines). Logs produced before this addition (all of `results_v2/`) do not have `code_version`, `outcome_ranges`, `x_opt` and `hyper`; v2-engine logs have the fitted amplitude, ρ and design lengthscales under `diag` instead.
Changed: `pmpbo/task.py` (default `target_err` 0.3; `lift_d`, `lift_seed`, `_lift_matrix`; `a='bump'`), `pmpbo/hidden.py` (`a_bump`), `pmpbo/scoring.py` (lifted optimum; `find_refs`/`get_refs`; `Scorer.refs`), `pmpbo/models.py` (LogNormal output-scale prior; `fit_pairwise` crash guards), `pmpbo/methods/core.py` (v2 fields in `MethodConfig`; `_separate` for near-duplicate pairs; `refs`, `engine` in logs), `pmpbo/methods/__init__.py` (v2 registry), `pmpbo/run.py` (`--target-err`, `--lift-d`, `--c-S/--c-O/--c-D`, `--a bump`, `*.failed` records), `pmpbo/launch.py` (passes the new task options), `scripts/summarize.py` (grouping by task and budget, missing seeds, failure records, reference numbers), `scripts/make_tasks.py` (v2 methods and timings, `--lift-ds`, `--target-errs`, `--a-coords`, threads default 1), `pmpbo/tests/test_methods.py` and `test_human.py` (pilot-engine parametrisation; both noise rules), `pmpbo/README.md`. Outside `code/`: `figures/style.py` (v2 method entries, reference-line styles), `figures/plot_regret.py` (one task per figure, best-corner line), new `figures/plot_v2_dims.py`.
Consequences of promoting: (i) **the default noise rule changes** (`target_err` 0.3), so task keys, cache entries and output file names differ from the pilot's; pass `--target-err 0.2` to reproduce pilot tasks; (ii) `bope`, `pbo_eubo` and the pilot methods change behaviour through the output-scale prior (pilot logs are not reproducible with code_v2 by design); (iii) `data/optima.json` and `task_stats.json` in code_v2 contain the new keys and should be copied with the code. Tests: 75 pass on the final code (`test_v2.py` 26 passed in 32 s; the other five files 49 passed in 141 s; run after the last edit). An earlier full-suite run had 1 failure — the old noise-rule test asserting 0.2 for the default task — which is now parametrised over both rules. Code hash of the final state (`pmpbo.util.code_version()`): `584c521550c7dbea`; E5 logs must carry this value.
