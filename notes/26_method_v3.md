# 26 — Method v3: making the method use the simulator for the measured part (2026-11-30)

**Status line (updated at the end; everything in sections 0–3 was written before any v3 run).**
**Outcome: negative on the development task at d = 50 (stop rule not met after 2 of 3 allowed rounds); code frozen at hash 0bd649727a0cbe74; held-out job written, not run. See section 4.**
Sections 0–3 = protocol, diagnosis, design, written at 15:40 before the first method run of this work (ledger entry 2).
Sections 4 onwards = development results and freeze, appended afterwards. The append-only run ledger is
`results_v5/DEV_LEDGER.md`; code is `code_v5/` (copy of snapshot `v2_584c521`).

---

## 0. Protocol (fixed before any evaluation)

### 0.1 Binding rules (coordinator, 15:30)
Append-only ledger with an entry before and after every run; development on RE37 only; no method on any held-out task,
not even for timing; at most three design rounds with expectations stated first; every free setting tabulated; equal
selection freedom for baselines; the development result is selected and is not evidence; freeze with code hash; the
held-out evaluation is run once by the manager.

### 0.2 Development task (the only task any method is run on here)
RE37, g = Chebyshev, a = bump on coordinates 0–2, noise target 0.3, λ matched so that ignoring a costs 10 s:
native d = 4 (λ = 3.93), lifted d = 20 (λ = 3.14) — both from `suite/frozen_sweeps.json` — and lifted d = 50
(λ = 3.12; matched here with the same screening code, `results_v5/screening/rows_dev_RE37_L50.json`; cost 10.0 s, best
corner 16.3 s, cube centre 13.1 s, sd(U)/s 14.8; its "min cost over near-maximisers of g∘h" is 1.7 s, below the suite's
3-s side rule — recorded; the task was prescribed). Budget 100 comparisons, checkpoints every 10, seeds 0–4.
Metric: simple regret at 100 comparisons in units of the noise scale s, and its exact split into the measured part
g∘h(x*) − g∘h(x̂) and the unmeasured part a(x*) − a(x̂) (x* = optimum of U).

Existing logs reused for the development table (no new compute; same task keys, code `v2_584c521`): `suite_lift` for
`ours_v2_beta1`, `pbo_v2_beta1`, `sim_design_composite_v2_beta1`, `bope` at d = 4 and 20 (seeds 0–9; the table uses the
seeds that the v3 arms have). At d = 50: the v2 arms are run here; BOPE is the E5 run (`v2_E5_da1`, RE37 lifted d = 50,
budget 150, checkpoints every 10) **rescored** under the development utility at its 100-comparison checkpoint — BOPE asks
outcome duels only, so its queries do not depend on a or λ (notes/12, notes/22 C8); note it then has had the simulation
schedule of a 150-budget run only up to comparison 100, which is identical to a 100-budget run's (one per 2 comparisons).

### 0.3 Design rounds (at most three) and the stopping rule
- **Round 1** = the design of section 3 exactly as written, d = 20 (3 seeds) and d = 50 (2 seeds), arms `ours_v3`,
  `sim_design_composite_v3`, `pbo_v3`. Before it, functional debugging runs (budget ≤ 20, native RE37) — ledgered.
  *Expectation:* ours_v3's g∘h part ≤ 1 s at both d; N_O between 10 and 50; ours_v3 below pbo_v3 at d = 50.
  *If it holds:* no change; go to the final batch (add seeds and d = 4) — that is then the same variant, not a new round.
  *If N_O hits the cap with u_O still above the target, or the g∘h part is > 1 s:* round 2 changes the outcome-duel rule
  only (stated in the ledger before running). *If the a part is the problem (> 2 s):* round 2 changes the stage-2 rule only.
- **Round 2 / 3**: at most one change each, stated with its expectation in the ledger first. Any knob tried for ours_v3
  that also exists for pbo_v3 / sim_design_v3 is tried for them in the same batch.
- **Stop rule (pre-stated margin):** after the last round, "ours_v3 beats pbo_v3 at d = 50 on the development task" means
  paired mean difference (pbo_v3 − ours_v3) ≥ 1 s **and** ≥ 2 SE over 5 seeds. If this is not met after round three,
  I stop and report the negative result. No fourth round.
- Compute cap: ≤ 3 single-thread processes, ≈ 75 minutes wall of development runs in total.

### 0.4 Held-out tasks (no method run by me; selection rule written before computing any property)
Problems: RE33, RE41, RE34, RE35, RE42, RE61. For each problem: g = the first of (chebyshev, target_then_min, priority)
for which the native task with a = bump on coordinates 0–2 is in `suite/frozen_breadth.json` (so the native task and its
matched λ are the already-frozen breadth task); cells d ∈ {native, 10, 20, 50}, lifted with lift seed 0, λ re-matched per
cell to a cost of ignoring a of 10 s (same code as the suite; `code_v5/scripts/screen_v5.py`, 3 significant digits).
A cell is **included** iff (i) the cost of ignoring a (BOPE floor) at the matched λ is ≥ 3 s, (ii) best-corner regret ≥ 3 s,
(iii) 2 ≤ sd(U)/s ≤ 30, (iv) the cached optimum is not beaten by the independent check (> 0.01 s). The cube-centre regret
is computed and reported for every cell as a reference level, and the primary analysis is repeated as a pre-declared
sensitivity analysis on the cells with centre regret ≥ 3 s. A problem enters the dimension tests if at least three of its
cells are included, one of them d = 50. The 24 native breadth tasks of `frozen_breadth.json` are the no-regression set.
(Disclosure: v2 methods have been run before on some of these tasks by the manager — E2 on lifted RE33, the suite on
lifted RE41 and on all native breadth tasks. I read the RE33 E2 logs for the diagnosis the brief asked me to verify, and
no others. No v3 design choice below uses them: every number cited in section 1 as a reason is from RE37.)

### 0.5 Held-out evaluation, primary test, predictions, refutation
Budget 100, checkpoints every 10, seeds 0–9, methods: `ours_v3`, `pbo_v3`, `sim_design_composite_v3` (main);
`ours_v2_beta1`, `pbo_v2_beta1` (before); `bope` (reference), `bope_then_pick` (simple alternative); ablations
`ours_v3_pool`, `ours_v3_costaware`, `ours_v3_nosim`, `ours_v3_O30` on the lifted cells. Regret at 100 comparisons in s.

**Primary quantity:** D(p, d, seed) = regret(pbo_v3) − regret(ours_v3) (positive = ours better), equal seeds.
- **T1 (advantage at high d):** per problem, exact one-sided Wilcoxon signed-rank test of D(p, 50, ·) > 0 over the 10
  seeds, Holm over problems; and the pooled test: per seed, mean of D(p, 50, seed) over problems, exact one-sided
  Wilcoxon over the 10 seeds (this single pooled test is THE primary test).
- **T2 (widening with d):** per problem and seed, least-squares slope of D on log d over the included cells; exact
  one-sided Wilcoxon of slope > 0 over seeds per problem (Holm), and pooled over problems per seed as in T1.
- Secondary, same machinery: ours_v3 − sim_design_composite_v3 (do outcome duels matter), ours_v3 − bope_then_pick,
  ours_v3 − ours_v2_beta1 (before/after), each ablation − ours_v3; g∘h part of ours_v3 minus g∘h part of BOPE per cell.
- No-regression on the 24 native breadth tasks: ours_v3 − ours_v2_beta1 and ours_v3 − pbo_v3 per task (mean ± SE,
  Wilcoxon), reported for all 24; v2 arms from the existing `suite_breadth` logs (seeds 0–9).

**Predictions (written now):**
- P1: the g∘h part of ours_v3's regret is within 1 s of BOPE's g∘h part in every included cell (means).
- P2: pooled D at d = 50 is ≥ 1 s and positive on every problem; D increases with log d (T2 slope > 0 pooled).
- P3: ours_v3 is better than sim_design_composite_v3 at d ≥ 20 (pooled), i.e. outcome duels now matter.
- P4: ours_v3 is at least as good as bope_then_pick in every cell with d ≥ 20 (pooled difference ≤ 0).
- P5 (honest expectation, not a claim): on native tasks ours_v3 is NOT better than pbo_v3 and may be worse by up to
  ~0.5 s, because stage 1 spends comparisons that preference-only BO does not need at d ≤ 7; and its regret curve stays at
  the BOPE floor (≈ 10 s) until stage 1 ends, so at 20–40 comparisons it will be worse than pbo_v3 at every d.

**What refutes them:** P2/T1 is refuted if the pooled test has p > 0.05, or pooled mean D(50) < 1 s, or fewer than two
thirds of the problems have positive mean D(50). "Widening" is refuted if the pooled T2 p > 0.05 (then at most "an
advantage at d = 50" may be claimed, not growth). P1 is refuted if the gap exceeds 1 s in more than a quarter of the
cells. P3 is refuted if the pooled difference at d ≥ 20 is not below zero (one-sided p > 0.05): then the gain, if any,
is from the simulator and the continuous search, not from outcome duels, and the paper must say so. P4 refuted in the
same way means the simple two-phase alternative is enough. If more than a quarter of the native breadth tasks show
ours_v3 worse than ours_v2_beta1 by ≥ 2 SE and ≥ 0.5 s, v3 is a regression at native dimension and is reported as one.

---

## 1. Verification of the diagnosis (logs and method-free computations only; RE37 unless stated)

Scripts and outputs: `analysis_v5/d1_decomp.py`, `d2_model.py`, `d3_pool.py` (+ `.out`).

**1.1 The regret split reproduces.** E2 lifted d = 50, λ = 1, 60 comparisons, 10 seeds (regret = g∘h part + a part, s):

| | ours v2 | sim+design v2 | PBO v2 | BOPE |
| --- | --- | --- | --- | --- |
| RE37 d = 50 | 4.64 = 2.66 + 1.98 | 5.08 = 4.02 + 1.07 | 5.44 = 4.42 + 1.02 | 13.22 = 0.04 + 13.19 |
| RE33 d = 50 (log reading only) | 5.85 = 5.05 + 0.81 | 6.60 = 5.76 + 0.85 | 7.38 = 6.35 + 1.04 | 20.52 = −0.39 + 20.91 |
| RE37 d = 50, d_a = 1, λ = 2, 150 comp. | 3.15 = 3.07 + 0.08 | 3.53 = 3.51 + 0.03 | 4.02 = 3.96 + 0.05 | 27.65 = 0.29 + 27.36 |

On the development task itself (bump on 0–2, matched λ, 100 comparisons, 10 seeds, existing suite logs):

| d | ours v2 | sim+design v2 | PBO v2 | BOPE | N_O of ours |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.39 = 0.18 + 0.21 | 0.22 = 0.05 + 0.16 | 0.10 = 0.04 + 0.06 | 9.33 = −2.51 + 11.83 | 3.0 |
| 10 | 0.90 = 0.70 + 0.19 | 0.81 = 0.66 + 0.16 | 0.79 = 0.59 + 0.19 | 15.12 = −1.10 + 16.22 | 4.4 |
| 20 | 1.63 = 1.41 + 0.22 | 1.90 = 1.69 + 0.21 | 2.07 = 1.81 + 0.26 | 13.70 = −0.39 + 14.08 | 5.3 |

So the statement "the regret that grows with d is in the measured part, the a part stays near 0.2 s" holds on the
development task too (87 % at d = 20), and at d = 4 ours v2 is *worse* than PBO v2 (0.39 vs 0.10 s).

**1.2 What limits ours — checked item by item.**

| Suspect | Verdict | Evidence |
| --- | --- | --- |
| Candidate pool coverage | **Confirmed as a limit on what is asked, not on what is recommended** | Best of 256 Sobol designs for g∘h: −1.9 s at d = 4 (better than x*), **+2.4 s at d = 20, +3.6 s at d = 50** (20 pools; `d3_pool.out`). The designs actually shown in design duels: median g∘h deficit 2.7 s (d = 20), 4.1 s (d = 50); the best design ever shown is 0.9 s / 2.2 s short. |
| Recommendation by pool argmax instead of continuous optimisation | **Refuted** | v2 already recommends by multi-start L-BFGS on the posterior mean (1,024 Sobol + all asked designs → 6 starts × 60 iterations). Rebuilding the final model from the log and re-optimising with 24 starts × 400 iterations, also started from x* and from BOPE's recommendation, returns the *same* point in 10 of 10 runs. The model itself prefers its recommendation to x*: μ(x̂) − μ(x*) = +12.3 latent units at d = 20 and +6.4 at d = 50 (posterior sd at either point 9.6 and 4.0). The optimiser is not the limit; the model is. |
| The outcome model ĥ | **Mostly refuted (RE37)** | Maximising the TRUE g of ĥ(x) with ours' final outcome model gives a design within −0.23 s (d = 20) and +0.23 s (d = 50) of x* on g∘h — as good as BOPE's (−0.35, −0.09) — from the initial Sobol simulations alone. Consistent with the exact-h ablation. But |ĥ − h| at x* is 0.02–0.08 in normalised outcome units (up to ≈ 1–2 s if aligned with the gradient of g), because ours never simulates there: |
| Simulations: how many and where | **Confirmed** | Ours uses 13 adaptive simulations at d = 4, 4.4 at d = 20 and 0.3–3 at d = 50 (BOPE: 30–75, all of them). Ours' best simulated design is 1.3 s (d = 20) to 1.9–2.4 s (d = 50) short on g∘h (RE33 d = 50: 4.8 s); BOPE's adaptive simulations have a *median* deficit of −0.4 to +0.3 s. |
| g learned from ≈ 5 outcome duels + design duels vs BOPE's 60–100 outcome duels | **Confirmed — the largest single item** | Maximiser of ours' ĝ∘ĥ alone (a-part switched off): 0.70 s short at d = 20, 1.31 s at d = 50 (with exact h: 0.53, 0.82), against BOPE's −0.35, −0.09. Runs with ≤ 4 outcome duels: 2.2–4.1 s short; runs with ≥ 13: 0.2–1.2 s. Amplitude of ĝ∘ĥ on the test set: slope 0.15–0.58 (d = 20), 0.10–0.19 at d = 4 with correlation 0.43–0.66. Mechanism: a design duel observes g(h(x)) − g(h(x′)) **plus** a(x) − a(x′), with a three times larger than g∘h in sd on this task; g is then identified only through a confounded signal, and the 2-dimensional outcome kernel absorbs part of a. An outcome duel is the only unconfounded observation of g, and v2 asks 3–5 of them. |
| The remaining g∘h deficit (ours 1.41 s at d = 20 vs 0.70 s for its own ĝ∘ĥ maximiser; 2.30 vs 1.31 at d = 50) | joint maximiser trades true g∘h for believed â | follows from the same confound; not separately fixable. |
| Why v2's cost-aware rule asks so few outcome duels | explained | The rule credits a query with the reduction of Var[U(x) − U(x̂)] over the plausible set. A design duel reduces g- and a-variance together, an outcome duel only the g-part, and the a-part dominates the variance in every round (u_D 1.5–4.5 against u_O 0.2–1.9 latent units), so the design duel always wins under the model. The rule is myopically right *under the model* and blind to the confound. |

**1.3 What the diagnosis does NOT support.** (a) "Replace pool argmax by continuous optimisation for the
recommendation" — already there, not the limit. (b) A better outcome model / many more simulations as the main lever on
RE37. (c) A sparsity prior on the a-kernel: on the development task the fitted a-lengthscales already single out the
three a-coordinates (0.3–0.6 against 2.7–3.4), and the a part is 0.2 s. None of these is built.

**1.4 The hypothesis to test.** If g is learned from unconfounded outcome duels on the profiles of designs found by
continuous optimisation (as BOPE does), and the simulator is used at those designs, the g∘h part should fall to BOPE's
level (≤ 0.5 s) while design duels keep the a part near 0.2 s on this task: about 1 s at d = 20–50 against ≈ 2 s (d = 20)
for PBO v2. That is a hypothesis; section 4 reports what happened.

---

## 2. Design of v3 (three changes, each with a switch; fixed before running)

**Change 1 — continuous search for the candidate set (`cont`; all three v3 methods).** Each round: (a) x̂ = maximiser of
the posterior-mean utility by multi-start L-BFGS over x (256 Sobol starts scored + all asked/simulated designs + the
previous round's optimised points → 8 starts × 100 iterations; v2: 8 scored, 3 starts × 40); (b) 16 *optimistic
challengers* = local maximisers over continuous x of ucb(x) = μ(x) − μ(x̂) + β·sd(f(x) − f(x̂)), started from the 8 pool /
earlier points and the 8 local perturbations with the largest ucb (60 L-BFGS iterations, gradients through ĥ and the
duel model). ucb ≥ 0 is the definition of the plausible-optimal set, so its local maximisers are plausible-optimal
designs found by gradient search instead of by luck of the pool. The v2 pool (256 Sobol + asked designs + 64 local
perturbations of x̂) stays in the candidate set, so the change is purely additive and the pair rule (largest posterior
variance of the difference inside the plausible set, β = 1) is unchanged. *Why:* 1.2 row 1 — at d ≥ 20 no pool design is
within 2–4 s of the optimum on g∘h, so neither the profiles asked in outcome duels nor the simulated designs reach the
region where the optimum is. *Ablation:* `ours_v3_pool` (v2 candidate set). The recommendation rule is NOT changed
(1.2 row 2); as in v2 it is also started from the last round's x̂.

**Change 2 — outcome duels first, design duels once g∘h is resolved (`act3 = staged`; ours_v3 only).** The theory's
round structure. Stage 1: search and plausible set are built on the *measured part* g(ĥ(x)) alone; ask the outcome duel
between the two predicted profiles with the largest posterior variance of the g-difference inside that set; stop when
that largest sd is ≤ τ_O = 1 latent unit — one Bradley–Terry noise scale, the natural resolution of a comparison and the
only scale-free threshold available before any design duel — or when N_O reaches half the budget. Stage 2: design duels
by the paper's rule on the whole utility; before a pair is shown, if the measured part of that comparison is less
certain than both its unmeasured part and τ_O (sd_g > max(τ_O, sd_a): "g∘h not resolved to within the size of a for this
pair"), the two predicted profiles are asked as an outcome duel instead. *Why:* 1.2 rows 5–7 — g must be identified from
the unconfounded query type, and the model-based value-of-information rule cannot see that. *Ablations:*
`ours_v3_costaware` (v2's cost-aware rule on the v3 candidates), `ours_v3_O30` (fixed 30 outcome duels, then design
duels), `sim_design_composite_v3` (no outcome duels at all).

**Change 3 — simulations on BOPE's schedule at plausible-optimal designs (`sim3 = paced`; ours_v3 and
sim_design_composite_v3).** One simulation per two comparisons (the same count as BOPE and the same cap as v2:
2(d+1) + budget/2), each at the plausible-optimal candidate whose modelled utility has the largest variance induced by
the outcome model. With change 1 the plausible set contains the optimised incumbent and challengers, so the simulator is
queried where the optimum is believed to be — what an acquisition on the modelled utility does — at no acquisition cost.
(A qLogNEI step on the joint posterior was considered and not built: BOPE's acquisition steps cost 550–2,300 s per run,
and 1.2 row 3 says the outcome model is not the main limit.) *Why:* 1.2 row 4. *Ablation:* `ours_v3_nosim`.

**Baselines get the same improvements where they apply.** `pbo_v3` = `pbo_v2_beta1` + change 1 with identical optimiser
settings (it has no simulator and no outcome duels). `sim_design_composite_v3` = ours_v3 without outcome duels (changes
1 and 3). `bope` unchanged (BoTorch reference). `bope_then_pick`: BOPE unchanged for half the budget, then design duels
among its 16 top candidates (its recommendation + the simulated designs with the highest ĝ), v2 duel model on those 16
designs with prior mean ĝ(ĥ(x)), same pair rule, recommendation = best candidate. `ours_v2_beta1`, `pbo_v2_beta1`:
unchanged code paths (checked bit-identical against the existing logs, section 4.0).

## 3. Free settings (all fixed before round 1; the last column is updated if a round changes anything)

| Setting | Value | How chosen | Applies to | Status |
| --- | --- | --- | --- | --- |
| β (plausible-set width) | 1 | inherited from v2 (selected on RE37 d = 4 in notes/13) | all v2/v3 | inherited, not re-tuned |
| pool: Sobol / local candidates | 256 / 64 | inherited from v2 | all | inherited |
| x̂ search: scored starts / restarts / iterations | 256 / 8 / 100 | a priori (more than v2's 8 / 3 / 40; not tuned) | ours_v3, sim_design_v3, pbo_v3 | a priori |
| challengers: number / iterations | 16 / 60 | a priori | ours_v3, sim_design_v3, pbo_v3 | a priori |
| recommendation search | 1,024 / 6 / 60 | inherited from v2 | all | inherited |
| τ_O (stage-1 target, confound check) | 1 latent unit | a priori (= noise scale) | ours_v3 | a priori |
| cap on outcome duels | 0.5 × budget | a priori (BOPE-style half) | ours_v3 | a priori |
| simulation schedule | 1 per 2 comparisons, cap 2(d+1) + budget/2 | inherited (BOPE's and v2's cap) | ours_v3, sim_design_v3 | inherited |
| bope_then_pick: share / K | 0.5 / 16 | a priori, never run before freezing | control | a priori |
| ours_v3_O30: N_O | 30 | a priori | ablation | a priori |
| priors, kernels, fitting, noise rule, costs | unchanged from v2 | — | all | inherited |

---

# Results (appended after the runs; sections 0–3 above were not changed except the one sentence on the recommendation rule, corrected before the first run)

## 4. Development results on lifted RE37 — SELECTED, NOT EVIDENCE

**Headline.** The pre-stated stop rule is not met: at d = 50, pbo_v3 − ours_v3 = +0.52 ± 1.46 s over 5 seeds (needed:
≥ 1 s and ≥ 2 SE). Development stopped after two design rounds with a negative result at d = 50. No comparison of any
simulator method with matched preference-only BO reaches 2 SE at any d on the development task.

### 4.0 Checks
`pbo_v2_beta1` and `ours_v2_beta1` run from code_v5 reproduce the existing suite logs checkpoint by checkpoint (native RE37,
seed 0); `pbo_v3_pool` equals `pbo_v2_beta1` exactly. Tests: 90 passed (`results_v5/pytest.log`), 14 of them new
(`pmpbo/tests/test_v3.py`: challengers are local maxima of the plausibility bound and at least as optimistic as any pool
point; ucb ≥ 0 ⇔ membership of the finite plausible set; the continuous maximiser is never worse than the pool argmax;
gradients through the measured-part bound; schema, budget, cap and stage order of all v3 variants; regret parts sum to
the regret).

### 4.1 Table (budget 100, seeds 0–4 unless stated; regret in s = g∘h part + a part; mean ± SE)

| d | ours_v3 | sim_design_v3 | pbo_v3 | ours_v2_beta1 | pbo_v2_beta1 | BOPE | N_O of ours_v3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0.18 ± 0.04 = 0.12 + 0.07 | 0.18 ± 0.04 = 0.17 + 0.01 | 0.21 ± 0.06 = −0.20 + 0.41 | 0.55 ± 0.26 = 0.12 + 0.44 | 0.11 ± 0.03 = 0.08 + 0.03 | 9.19 ± 0.82 = −2.47 + 11.66 | 12.0 |
| 20 | 0.87 ± 0.16 = 0.69 + 0.17 | 1.10 ± 0.27 = 0.77 + 0.32 | 1.80 ± 0.42 = 1.65 + 0.15 | 1.51 ± 0.54 = 1.41 + 0.11 | 2.32 ± 0.49 = 1.96 + 0.36 | 14.50 ± 2.38 = −0.35 + 14.85 | 11.0 |
| 50 | 3.69 ± 1.08 = 2.14 + 1.55 | 2.68 ± 0.55 = 2.52 + 0.16 | 4.21 ± 0.67 = 3.93 + 0.28 | 3.81 ± 0.37 = 3.57 + 0.24 | 4.25 ± 0.33 = 4.06 + 0.19 | 23.16 ± 4.77 = −0.03 + 23.19 (rescored E5 run) | 9.2 |

Other arms: `ours_v3_O30` d = 50: 3.90 ± 0.94 = 2.99 + 0.91 (5 seeds); d = 20: 7.23 ± 4.53 = 1.21 + 6.02 (seeds 0–2).
`bope_then_pick` d = 50, seed 0 only: 5.58 = −0.14 + 5.72. v2 arms and BOPE at d = 4, 20: existing suite logs, same seeds.

Paired differences (positive = second better), s:

| d | pbo_v3 − ours_v3 | pbo_v3 − sim_design_v3 | sim_design_v3 − ours_v3 | ours_v2 − ours_v3 | pbo_v2 − pbo_v3 |
| --- | --- | --- | --- | --- | --- |
| 4 | +0.02 ± 0.08 (3/5) | +0.03 ± 0.08 (2/5) | −0.01 ± 0.03 (2/5) | +0.37 ± 0.27 (3/5) | −0.10 ± 0.08 (2/5) |
| 20 | +0.93 ± 0.49 (3/5) | +0.70 ± 0.45 (3/5) | +0.23 ± 0.17 (3/5) | +0.65 ± 0.51 (4/5) | +0.52 ± 0.81 (3/5) |
| 50 | +0.52 ± 1.46 (4/5) | +1.53 ± 1.01 (4/5) | −1.01 ± 1.18 (2/5) | +0.12 ± 0.98 (3/5) | +0.04 ± 0.47 (3/5) |

Earlier in the run ours_v3 is not ahead: at 20 comparisons 8.3 / 8.5 / 9.0 s (d = 4 / 20 / 50) against pbo_v3's
6.2 / 8.0 / 8.9; at 60 comparisons 0.26 / 2.13 / 5.26 against 0.27 / 2.72 / 6.20 (`analysis_v5/dev_curves.out`).

### 4.2 Against the predictions made for development
- "g∘h part ≤ 1 s": holds at d = 4, 20 (0.12, 0.69); **fails at d = 50 (2.14 s; BOPE −0.03)**.
- "ours_v3 below pbo_v3 at d = 50 by ≥ 1 s and ≥ 2 SE": **fails** (+0.52 ± 1.46).
- "outcome duels matter" (ours_v3 vs sim_design_v3): **not supported** (+0.23 ± 0.17 at d = 20, −1.01 ± 1.18 at d = 50).
- The first three-seed look at d = 20 (pbo_v3 − ours_v3 = +1.71 ± 0.17, 3/3) shrank to +0.93 ± 0.49 (3/5) with two more
  seeds; the three-seed number must not be quoted.

### 4.3 What the two rounds showed about the hypothesis
1. **Outcome duels do resolve g.** With 30 outcome duels on profiles found by continuous search, the recommendation at
   the end of stage 1 has a g∘h part of −0.17 … +0.27 s at d = 50 and −0.51 … −0.16 s at d = 20 — BOPE's level — in 8 of 8
   runs. The diagnosis item "g is learned badly" is fixable exactly as hypothesised.
2. **The gain is lost when design duels start.** Final g∘h part of the same runs: 0.35, 5.43, 2.18, 3.22, 3.78 s (d = 50).
   The staged rule shows the same (0.13–2.06 s after ≈ 9 outcome duels → 1.06–2.78 s at the end), and sim_design_v3,
   which never asks an outcome duel, ends in the same place (2.52 s). So at d = 50 the measured part is not limited by
   how g is learned.
3. **Cause (log-only, `analysis_v5/d5_stage2.py`, the five O30 runs at d = 50).** Take the final recommendation's three
   a-coordinates and re-optimise the other 47 coordinates on the model's own ĝ∘ĥ. That hybrid design has true regret
   0.19 + 0.91 = 1.10 s (the recommendation: 2.99 + 0.91 = 3.90 s), and the model's g-part ranks it correctly (5.10 vs
   3.37 latent units). But the model's a-part gives it 2.17 against 9.06 for the recommendation: it believes that moving
   the 47 coordinates that a does not depend on costs 6.9 units of a. The a-kernel has one lengthscale per design
   variable, the fitted lengthscales of the 47 irrelevant variables are 1.3–2.7 (relevant ones 0.2–0.6), and at an RMS
   distance of 0.39 the a-estimate has reverted to its prior mean (posterior sd of a ≈ prior sd everywhere). The joint
   maximiser therefore stays near the designs that were shown in duels, where g∘h is 2–3 s short. All late design duels
   are between such designs (median g∘h deficit of the better design of a pair 2.0–2.4 s in the last 40 duels, for
   ours_v3, sim_design_v3 and pbo_v3 alike; `d4_pairs.py`).
4. **So the hypothesis in the brief is half right.** "Match BOPE on the measured part" is achievable (item 1), and a
   design with ≈ 1 s regret is available to the model at the end of the run (item 3) — the ≈ 1 s the brief estimated. What
   prevents it is not the simulator, the search or the outcome-duel rule but that the model of a does not know that a
   ignores most design variables. Section 1.3(c) judged a sparsity prior on the a-kernel unnecessary from the d = 20 logs;
   at d = 50 that judgement was wrong.
5. **Not done, deliberately.** The round-3 trigger fixed in ledger entry 6 (a part of ours_v3 > 2 s) did not fire
   (1.55 s), and the action fixed for that outcome was "no round 3". The obvious next change — a prior on the a-kernel
   that makes a design variable irrelevant to a unless the duels say otherwise, given equally to sim_design_v3 and tried
   for pbo_v3's kernel — has not been built or run. It needs a new development cycle with its own protocol; nothing
   here is evidence that it works.

### 4.4 Every variant tried
| Variant | Where | Result (s) | Kept? |
| --- | --- | --- | --- |
| ours_v3 (staged, τ_O = 1, cap 0.5) | rounds 1–2 + completion; d = 4, 20, 50; 5 seeds | 0.18 / 0.87 / 3.69 | frozen as ours_v3 |
| sim_design_composite_v3 | same | 0.18 / 1.10 / 2.68 | frozen |
| pbo_v3 | same | 0.21 / 1.80 / 4.21 | frozen |
| ours_v3_O30 (30 outcome duels first) | round 2; d = 20 (3 seeds), d = 50 (5) | 7.23 / 3.90 | ablation only (rule of entry 6) |
| ours_v3_costaware | debugging only, native, budget 20, 1 seed | 7.23 @20 | ablation, untested at full budget |
| ours_v3_pool, ours_v3_nosim | unit tests only (budget 8) | — | ablations, untested at full budget |
| bope_then_pick | debug (budget 12) + d = 50 seed 0 | 5.58 | control, 1 seed |

Selection: one decision was taken from development data (staged vs fixed 30; staged kept — it was also the a-priori
choice). No setting of section 3 was changed, so no knob was tuned for ours_v3 that the baselines did not get; τ_O, the
cap and the O-rule have no counterpart in pbo_v3 / sim_design_v3. Spread across the simulator variants at d = 50:
2.68–3.90 s (SE 0.6–1.1); pbo_v3 4.21. 72 method runs (8 debugging, 15 round 1, 17 round 2 incl. 9 extra seeds of
round-1 variants, 32 completion), 161 process-minutes inside runs, about 75 minutes wall on ≤ 3 processes; plus method-free
diagnostics, screening and the test suite (≈ 15 process-minutes).

## 5. Free settings — final status
No row of the table in section 3 changed. "Selected on dev": only the outcome-duel rule (staged kept over fixed-30,
2 candidates, 5 + 3 seeds). β = 1 is inherited from v2, where it was selected on RE37 d = 4 (notes/13).

## 6. Freeze
- **Code:** `code_v5/`, package hash (pmpbo/**/*.py except tests) **0bd649727a0cbe74**; unchanged since before round 1
  (ledger entries 4–8 all carry it). `scripts/` and `pmpbo/data/` caches are outside the hash; the caches already contain
  optimum and reference numbers of every frozen cell.
- **Held-out cells:** `results_v5/frozen_heldout.json` (rule 0.4 applied by `scripts/freeze_v5.py` to
  `results_v5/screening/rows_heldout.json`): 23 of 24 cells included.

| Problem (g) | d: matched λ | cube-centre regret (s) | best corner (s) | sd(U)/s | note |
| --- | --- | --- | --- | --- | --- |
| RE33 (chebyshev) | 4: 0.821, 10: 0.564, 20: 0.504 | **0.4**, 5.8, 7.1 | 10.0, 4.5, 3.2 | 3.2, 2.4, 2.1 | d = 50 excluded (corner 2.2 s, sd(U)/s 1.8) → not in the dimension tests; native centre 0.4 s |
| RE41 (chebyshev) | 7: 5.2, 10: 4.31, 20: 4.24, 50: 4.15 | 12.1–13.2 | 13.0–15.3 | 11.7–15.6 | |
| RE34 (chebyshev) | 5: 3.28, 10: 2.99, 20: 2.8, 50: 2.72 | 13.4–14.6 | 10.0 | 9.2–11.8 | |
| RE35 (chebyshev) | 7: 1.09, 10: 0.996, 20: 0.973, 50: 0.893 | 7.4–9.4 | 3.9–4.3 | 4.2–7.2 | corner close to the 3-s limit |
| RE42 (target_then_min) | 6: 1.3, 10: 1.17, 20: 1.15, 50: 1.13 | 14.4–15.2 | 11.8–15.9 | 11.1–16.9 | |
| RE61 (chebyshev) | 3: 2.76, 10: 1.86, 20: 4.09, 50: 1.79 | 5.8–13.5 | 7.5–17.8 | 6.7–15.4 | matched λ not monotone in d |

  Dimension-test problems (≥ 3 cells incl. d = 50): RE34, RE35, RE41, RE42, RE61. Centre < 3 s: RE33 native only
  (sensitivity analysis drops it). Caveat on the "BOPE floor": the cost of ignoring a is 10 s at the cached maximiser of
  g∘h in every cell, but the smallest cost over near-maximisers of g∘h is below 3 s in RE41 d = 50 (0.04), RE35 d = 50
  (0.34), RE61 d = 10, 20, 50 (1.5, 1.9, 0.0) and RE42 d = 20 (2.4): BOPE's observed regret there may be far from 10 s.
  This concerns the BOPE reference, not the primary test.
- **Primary test, predictions, refutation criteria:** section 0.5, unchanged. **My expectation after development
  (recorded here so that it cannot be confused with the predictions):** P1 will fail at d = 50 (ours_v3's g∘h part
  ≈ 2 s above BOPE's); P2's pooled test is more likely to fail than to pass (development: +0.5 ± 1.5 s at d = 50);
  P3 (outcome duels matter) will fail; sim_design_composite_v3 may do better than ours_v3 against pbo_v3 at d = 50.
  The held-out run is therefore expected to confirm a negative or weak result; whether it is worth a node before the
  a-kernel is fixed is the manager's decision.

## 7. Node job (not run)
Driver: `/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh SNAPSHOT_OF_code_v5 TAG TASKFILE...`; task files in
`results_v5/tasks/` (written by `code_v5/scripts/make_v5_tasks.py` from the frozen list; estimates in `estimates.json`).

| File | Runs | Content | Core-h | Node wall (126 parallel, 1.5× margin) |
| --- | --- | --- | --- | --- |
| `H1_heldout_core.tasks` | 2,030 | 23 held-out cells × 10 seeds × (ours_v3, pbo_v3, sim_design_v3, ours_v2_beta1, pbo_v2_beta1) = 1,150; 4 ablations on the 17 lifted cells = 680; 4 RE37 cells (labelled development) × 5 methods = 200 | 78 | ≈ 61 min |
| `H2_heldout_bope.tasks` | 540 | bope and bope_then_pick on the 23 + 4 cells | 76 | ≈ 60 min at 126; **use NPAR=96 (≈ 77 min)** |
| `N1_breadth_noregression.tasks` | 510 | the 17 native breadth tasks not already in H1 × 10 seeds × 3 v3 methods (v2 arms: existing `suite_breadth` logs) | 11 | ≈ 13 min |

3,080 runs. Outputs: `/pscratch/sd/i/istewart/prefbo_runs/v5_heldout/`, `v5_dev/`, `v5_breadth/`.
Measured per-run times (lifted RE37, budget 100, one thread, shared login node; `results_v5/timing.json`), d = 4 / 20 / 50:
ours_v3 90 / 225 / 312 s; sim_design_v3 92 / 232 / 326 s; pbo_v3 25 / 30 / 30 s; ours_v2_beta1 40 / 65 / 85 s; pbo_v2_beta1
15 / 23 / 30 s; bope 448 / 708 / 1,123 s (node logs; d = 50 read at comparison 100 of the 150-budget E5 runs);
bope_then_pick 340 s at d = 50 (one run), **250 / 390 s at d = 4 / 20 are scaled from BOPE, not measured**; the three
untested ablations are assumed to cost what ours_v3 costs. **Not measured:** the dependence on the number of outcomes
(RE41, RE42: m = 3; RE61: m = 5; RE37: m = 2) and on problem evaluation cost — hence the 1.5× margin. Peak memory:
0.40–0.63 GB per v2/v3 run at every d; 2.1 GB for bope_then_pick at d = 50; BOPE at d = 50 was not measured by me
(I may not run it on a held-out task, and its RE37 runs predate this work) — with 126 parallel runs 4 GB each would be
504 GB, so the BoTorch file should run with NPAR=96.

## 8. What would make a referee distrust this
1. The development result is negative at d = 50 and nothing reaches 2 SE; with 5 seeds the SEs at d = 50 are 0.6–1.5 s,
   so differences below ≈ 3 s could not have been detected. One development problem.
2. The method that goes to the held-out run failed its own development criterion; the pre-registered primary test is
   therefore expected to fail, and a pass would be weak evidence from a method its developer did not expect to pass.
3. The best development arm at d = 50 is the *ablation without outcome duels* (sim_design_v3); promoting it after the
   fact would be selection. It is in the node job as a pre-declared secondary comparison only.
4. The mechanism in 4.3 comes from one variant (O30), five runs, one problem, by log reconstruction; the fix it suggests
   is untested.
5. Three ablations were never run at full budget; the control bope_then_pick has one development run.
6. The v3 search gives pbo_v3 nothing at d = 50 and may hurt at d = 4 (pbo_v2 0.11 vs pbo_v3 0.21 s, −0.10 ± 0.08):
   "matched preference-only BO" is pbo_v3 by the protocol, but pbo_v2_beta1 is in the job and should be shown beside it.
7. Held-out status is imperfect: v2 methods were run earlier on some held-out tasks, and I read the RE33 d = 50 v2 logs
   for the diagnosis. No v3 choice used them, but that rests on my word and on the ledger.
8. Lifted tasks share one construction (h0(Ax), a on the first three native coordinates, optimum nearly separable at
   high d); at d = 50 every method on the development task is still far from x* and BOPE's realised cost (23 s) is more
   than twice the nominal 10 s.
9. The BOPE column at d = 50 is a rescored 150-budget run read at comparison 100, not a 100-budget run.

---

## 9. Round 3 (third and final; content fixed by the coordinator before any run — ledger entries 14–17)

**Development result, selected, not evidence.** Lifted RE37, budget 100, seeds 0–9, regret in s = g∘h part + a part
(`analysis_v5/r3_table.out` has every seed).

| d | arm family | ours | sim_design (no outcome duels) | pbo | pbo − ours (paired) | sim_design − ours |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | v3 | 0.17 ± 0.03 = 0.07 + 0.10 | 0.16 ± 0.03 | 0.19 ± 0.04 | +0.02 ± 0.04 | −0.01 ± 0.02 |
| 4 | R3-A sparse | 0.26 ± 0.13 = 0.13 + 0.13 | 0.27 ± 0.06 | 0.27 ± 0.14 | +0.01 ± 0.21 | +0.02 ± 0.16 |
| 4 | R3-B knownS | 0.10 ± 0.03 = 0.01 + 0.09 | 0.08 ± 0.02 | 0.22 ± 0.08 | +0.12 ± 0.08 | −0.02 ± 0.03 |
| 20 | v3 | 1.02 ± 0.23 = 0.80 + 0.22 | 1.23 ± 0.19 | 1.58 ± 0.25 | +0.56 ± 0.44 (6/10) | +0.21 ± 0.32 |
| 20 | R3-A sparse | 0.39 ± 0.09 = 0.17 + 0.22 | 0.71 ± 0.28 | 2.64 ± 0.31 | +2.26 ± 0.28 (10/10) | +0.32 ± 0.31 |
| 20 | R3-B knownS | 0.29 ± 0.06 = 0.07 + 0.22 | 0.28 ± 0.05 | 0.78 ± 0.11 | +0.49 ± 0.11 (9/10) | −0.01 ± 0.07 |
| 50 | v3 | 3.44 ± 0.60 = 2.45 + 0.99 | 3.12 ± 0.46 | 3.84 ± 0.41 | +0.40 ± 0.78 (7/10) | −0.32 ± 0.82 |
| 50 | R3-A sparse | 3.94 ± 1.14 = 0.47 + 3.47 | 2.47 ± 1.27 (median 0.75) | 6.01 ± 0.77 | **+2.07 ± 1.16 (1.8 SE, 7/10)** | −1.47 ± 1.93 |
| 50 | R3-B knownS | 0.30 ± 0.07 = 0.08 + 0.22 | 0.16 ± 0.03 | 3.65 ± 0.37 | **+3.35 ± 0.41 (8.2 SE, 10/10)** | −0.14 ± 0.08 |

**Criterion (d = 50, pbo − ours ≥ 1 s and ≥ 2 SE):** R3-A **not met** (2.07 s but 1.8 SE; and pbo_v3_sparse is 2.2 s worse
than plain pbo_v3, so against the better preference-only arm there is nothing). R3-B **met** — in a different
information setting: the method is told which design coordinates the unmeasured part depends on.

**Reading.**
- The mechanism of 4.3 is confirmed by intervention: once the a-kernel cannot spend variance on irrelevant variables,
  the g∘h part at d = 50 falls from 2.45 s to 0.08 s (knownS) / 0.47 s (sparse).
- The sparse prior fixes the g∘h part but not reliably the a part: in half the seeds the three a-variables are found
  late or not at all (a part 4–10 s). 46 % of its hyperparameter fits at d = 50 stop at the optimiser's 60-iteration limit
  (recorded, not tuned); whether a longer fit would help is untested and is not proposed as a further round.
- **Outcome duels are not shown to matter in any variant**; in the passing variant the arm without them is nominally
  better at d = 50 (0.16 vs 0.30 s, −0.14 ± 0.08, 3/10 seeds). What produces the advantage is simulator + continuous
  search + knowing S.
- Being told S gives preference-only BO little at d = 50 (3.84 → 3.65 s) and something at d = 20 (1.58 → 0.78): it still
  has to learn a 50-dimensional g∘h from comparisons. That asymmetry is the point of the comparison and also its weakness
  (see below).
- With ten seeds the plain-v3 development numbers of section 4 shrank again (pbo_v3 − ours_v3 at d = 20: +0.56 ± 0.44).

**Frozen for the single held-out run:** `ours_v3_knownS` (matched arms `pbo_v3_knownS`, `sim_design_composite_v3_knownS`),
code hash **e450d3c649c72ddc** (`/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3` = `code_v5`), the 23 cells of
`results_v5/frozen_heldout.json`, primary test of 0.5 with D = regret(pbo_v3_knownS) − regret(ours_v3_knownS).
Predictions for the held-out run, written now: pooled D(50) ≥ 1 s and positive on every dimension-test problem; D grows
with log d; the g∘h part of ours_v3_knownS within 1 s of BOPE's in every cell; **ours_v3_knownS is not better than
sim_design_composite_v3_knownS** (|difference| < 0.5 s pooled at d ≥ 20). Refutation criteria as in 0.5.

**Node job** (`results_v5/tasks/`, `estimates_knownS.json`; 126 parallel, 1.5× margin; times from RE37 at each d):

| File | Code dir | Runs | Content | Node wall |
| --- | --- | --- | --- | --- |
| `K1_heldout_core.tasks` | v5_R3 | 1,840 | 23 cells × 10 seeds × (3 knownS arms, ours_v3, pbo_v3, sim_design_v3, ours_v2_beta1, pbo_v2_beta1) | ≈ 45 min |
| `K2_heldout_bope.tasks` | v5_R3 | 460 | bope, bope_then_pick | ≈ 51 min at 126; use NPAR=96 (≈ 65 min; BOPE memory at d = 50 unmeasured, bope_then_pick 2.1 GB) |
| `K3_breadth_noregression.tasks` | v5_R3 | 420 | 14 native bump breadth tasks not in K1 × 3 knownS arms (the 3 held-back-output tasks have no S and are left out; v2/v3 arms: existing logs / superseded file) | ≈ 10 min |
| `K4_optional_sparse.tasks` | v5_R3 | 690 | the three sparse arms — failed their development criterion, secondary only | ≈ 24 min |
| `K5_residual_CODE_baselines.tasks` | `v2_584c521_baselines` | 460 | `residual_two_phase_lin`, `residual_two_phase_trueg` | ≈ 13 min, **time above d = 4 not measured** |

3,180 runs + 690 optional. The residual baselines are **not** in code_v5 and cannot be run from the same code: they live in
the reviewed copy `v2_584c521_baselines` (hash 86f912d7d92840dd), which shares the task and scoring code, so the same
argument lines work there; I have not run them on any lifted task (their per-run time at d = 20, 50 is a guess of 3× and 6×
the measured 31 s), that copy's caches lack the lifted optima (its warm-up computes them with the same code — check that
`u_opt` agrees with K1's logs), and neither baseline is told S. Peak memory of v2/v3 arms: ≤ 0.9 GB per run.

**What a referee would distrust about the passing result.** (1) It is a development result on one problem, chosen as the
second of two variants in the third round after two failures. (2) Known S is a strong assumption and the task is built
so that it is exactly right (a depends on precisely the stated three coordinates). (3) The preference-only analogue with
S is my construction; a different way of giving S to PBO might do better, and plain pbo_v3 must be shown beside it.
(4) Outcome duels — the paper's distinctive query — contribute nothing measurable; the result supports "simulator +
design duels + known S", and `sim_design_composite_v3_knownS` is the simpler method that does as well. (5) The sparse
variant that needs no such knowledge missed its criterion. (6) Everything in section 8 still applies.
