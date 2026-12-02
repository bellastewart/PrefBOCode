# 20 — Adversarial review of the constraints extension (v3, snapshot `v3_ca90ac5`) (2026-11-30)

Reviewed: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v3_ca90ac5/` (read only), `notes/16_constraints.md`, the pilot logs in `results_v3/`, and — because job C1 finished while I was working (840/840 logs, no `.failed` file) — the confirmation logs in `v3_C1_constraints`, `v3_C1_margin20`, `v3_C1_uonly` (read only). Nothing in the snapshot or in those directories was modified. My scripts and their raw outputs are in `code/review_checks_code_v3/` (`c1`–`c8`). All experiments ran on a copy of the snapshot in the session scratchpad.

Everything below is something I read in the code, recomputed from logs, or measured. Where I only read and did not run, I say so. Regret is in noise scales s throughout.

**One caveat about my own runs.** The scratchpad directory is shared with other agents. My first copy (`scratchpad/snap`) had its cache files rewritten between about 14:58 and 15:13: the CRE24 main-task entry of `optima.json` changed from −0.800504 to −0.801704 (code files stayed identical to the snapshot, verified with `diff -r`). I could not reproduce this from my scripts, and `constraint_scales.json` was rewritten without the lock file that pmpbo's own cache writer creates, so I attribute it to another user of the shared directory; I cannot prove that. Affected: the CRE24 block of `c4` and item (3) of `c6` used an optimum 0.05 s lower (immaterial for what they show), and item (5) of `c6` is void (I do not use it). The optimum searches (`c2`), the formula check (`c1`), the log recomputations of the pilot and of the main arm (`c3`) and the extra diagnostics (`c5`) ran before the change; the margin-20/u_only recomputation ran on a fresh private copy that I verified identical to the snapshot afterwards.

---

## Verdict

**The confirmation numbers can be trusted as measurements.** I found no bug that invalidates a result: ground truth holds for all four tasks, the constraint formulas match the published suite, the logged regret of every checkpoint in all 840 logs equals my recomputation from `x_rec` (maximum difference 0.0 s), and no method reads feasibility, Δ or the optimum that it should not have.

**What the numbers cannot carry is three of the interpretations placed on them:**

1. "Preference-only BO never finds the feasible region" (CRE24) is not what the logs show, and where it fails it is a property of this human model and of PBO v2's recommender, not of preference-only learning.
2. "The gap grows as the feasible fraction shrinks" is confounded with the size of the penalty step Δ and rests on one task.
3. Nothing in the constraints result is specific to our method. It is "a simulator with a constraint surrogate" (the author already says this; the confirmation data make it sharper).

**Relabel or exclude:**

| item | action |
| --- | --- |
| CRE23 | development task; label, do not count as evidence |
| CRE31 | boundary artefact (6 of 7 optimum coordinates on the cube; oracle-PBO reaches regret 0.00 ± 0.00 in 15/15 seeds); exclude from any claim about learning, or label |
| CRE24 | keep only for the binary outcome (feasible recommendation or not); report no regret difference below about 3 s; never quote its regret gap as an effect size (it is Δ) |
| `u_only` arm | label as a by-construction bound; it is not evidence of PBO failing |
| `margin20` arm | fine; CRE24 regrets there are scored against an optimum 0.05 s lower than the main arm |
| BOPE | label as "at its floor (ignores a)"; its infeasible recommendations are a missing verification step |
| `pbo_v2_beta1_feasoracle` | state its cost: about 3.4 × 10⁵ true-feasibility evaluations per run |

**Controls a referee will require** (last section): a PBO that keeps the designs it has been shown; a PBO with constraint GPs fed by the same ≤ 46 simulations but no outcome model; a human who slopes toward feasibility (hinge) and a smaller margin; a feasibility-feedback PBO baseline; at least one smooth task with a small feasible region and a large constraint gain.

---

## Findings ranked by severity

### F1. PBO v2 on CRE24 is shown feasible designs and discards them — biases the headline against PBO

**Where:** `pmpbo/methods/v2.py:344` (pair rule: maximum-variance pair inside the plausible set; nothing makes a past winner be asked again) and `v2.py:487` (recommendation = argmax of the posterior mean over the whole cube, with no reference to designs that won duels).

**Evidence (confirmation logs, `c5_c1_extra.out`, `c3_logs_C1_main.out`):**

| CRE24, 15 seeds | runs shown ≥ 1 feasible design | feasible-vs-infeasible duels won by the feasible design | final rec infeasible | final rec worse than best design shown by > 10 s |
| --- | --- | --- | --- | --- |
| `pbo_v2_beta1`, margin 5 | 8/15 | 13/13 | 15/15 | 5/15 |
| `pbo_eubo`, margin 5 | 8/15 | 107/111 | 12/15 | 1/15 |
| `pbo_v2_beta1`, margin 20 | 10/15 | 63/63 | 11/15 | 6/15 |
| `pbo_eubo`, margin 20 | 8/15 | 256/256 | 8/15 | 0/15 |

Pilot seed 0 already shows it (`results_v3/eval/CRE24…pbo_v2_beta1__b60__s0.json`): duel 23 pits a feasible design with regret about 2.5 s against an infeasible one, the feasible one wins, the design is never asked again, and the final recommendation has regret 24 s. notes/16 reports "every one of its 60 duels contains an infeasible design" (true) and "never finds it" (not true in this run).

**Why it matters.** PBO v2 reaches feasible designs at about the chance rate (120 designs shown, P(≥ 1 feasible) = 1 − 0.9958¹²⁰ = 40 %; observed 8/15), which is a statement about the task. That it then ends infeasible in 15/15 is a statement about this PBO's pair rule and recommender. A model-free winner-stays control (`c4`, 300 seeds, same human) ends feasible in 20 % of runs on CRE24 with uniform random challengers and in 10–29 % with local challengers, against PBO v2's 0/15 (P(0/15 | p = 0.2) = 0.035). Its mean regret is 21.8–25.7 s, the same as PBO's 24.2 s and PBO-EUBO's 21.2 s: on CRE24 neither PBO is distinguishable from undirected search.

**Fix:** add a preference-only baseline whose recommendation is restricted to compared designs (or that re-duels the incumbent), report "ever shown a feasible design" next to "infeasible recommendation", and reword notes/16.

### F2. The CRE24 failure is produced by the human model: the penalised utility has a deceptive optimum and no slope toward feasibility — biases against PBO

**Where:** `pmpbo/task.py:218–245` (Δ = constraint gain + margin; penalty Δ·(1 + v/(v + v_med))).

**Evidence (`c4_prefonly_controls_margin5.out`, `c6_misc.out`):**

| task | P(human prefers the less-violating of two random infeasible designs) | same with the unpenalised human | Spearman(U_c, −violation) on infeasible designs | P(answer nearly deterministic, p < 0.02 or > 0.98) |
| --- | --- | --- | --- | --- |
| CRE23 | 0.63 | 0.58 | 0.40 | 0.68 |
| CRE31 | 0.71 | 0.68 | 0.59 | 0.86 |
| CRE32 | 0.78 | 0.74 | 0.77 | 0.65 |
| CRE24 | **0.51** | 0.40 | **0.02** | 0.82 |

- On CRE24 the human's answers about infeasible designs carry no information about which way feasibility lies (0.51 is chance). On the other three they do, but most of that is U itself (compare the second column): the penalty's slope adds 3–5 points.
- The best infeasible design under U_c is 22.6 s below the feasible optimum (my differential evolution over infeasible designs). PBO v2 ends at 24.16 ± 0.47 (minimum over all checkpoints 22.95) and `ours_v2_beta1_nocon` at 23.65 ± 0.10. Both methods converge to the optimum of the human's utility over the infeasible region. The feasible optimum sits behind a 34 s cliff in a region that is 0.42 % of the box.
- A reading of why, from the definition and not measured beyond the numbers above: in the two pilot runs PBO v2's final recommendation violates only constraint 6 (normalised violation 0.59 and 0.60). Moving from there to the boundary removes at most Δ·v/(v + v_med) ≈ 17 s of penalty, while the constraint gain is 29 s, so the saturating slope can be outweighed by U and the step is the only thing that makes the feasible optimum best. Δ was defined as "the smallest step" that keeps the human's optimum feasible; with a large gain that choice leaves a strong optimum outside.
- Near-deterministic answers (65–86 % of random infeasible pairs) are caused by the noise scale, which is calibrated on the top 10 % of feasible designs (`task.py:265–295`, read only), and not by the step: the unpenalised human is about as deterministic.

**Is the step too large or too small?** Neither is the right description. On CRE23/31/32 Δ ≈ 5–6 s against sd(U_feasible) of 3.7–11.7 s: a moderate cliff that PBO learns (final recommendations infeasible in 0/15, 0/15, 2/15 for PBO v2). On CRE24 Δ = 34 s and the problem is not determinism but direction.

**Answer to the question posed:** the pilot's CRE24 result is a property of (a) this human model (no directional signal, deceptive optimum), (b) a 0.42 % region that 120 undirected looks hit 40 % of the time, and (c) PBO v2 not keeping its hits (F1). It is not a property of preference-only learning.

**Fix:** run a human whose penalty grows faster than the constraint gain (hinge κ·v with κ·v ≥ gain plus the step), and a human who gives explicit "unacceptable" feedback; state in the paper that the result is conditional on the human model.

### F3. "The gap grows as the feasible fraction shrinks" is confounded with Δ and rests on one task — overstates the claim

**Evidence (confirmation, paired ours − PBO v2, 15 seeds):**

| task | feasible | Δ / s | ours − PBO v2, margin 5 | ours − PBO v2, margin 20 | PBO v2 infeasible final (m5 / m20) | PBO-EUBO infeasible final (m5 / m20) |
| --- | --- | --- | --- | --- | --- | --- |
| CRE23 (dev) | 64 % | 5.0 | −1.23 ± 0.48 | −2.55 ± 0.76 | 0/15, 0/15 | 0/15, 0/15 |
| CRE31 | 18 % | 5.9 | −0.78 ± 0.61 | −0.74 ± 0.55 | 0/15, 0/15 | 1/15, 0/15 |
| CRE32 | 2.6 % | 5.1 | −2.33 ± 0.70 | −1.94 ± 0.35 | 2/15, 0/15 | 5/15, 0/15 |
| CRE24 | 0.42 % | 34.0 | −22.71 ± 0.48 | −35.24 ± 4.36 | 15/15, 11/15 | 12/15, 8/15 |

- Across the first three tasks the gap is not monotone in the feasible fraction and the three values are within about 1.5 s of each other.
- The CRE24 gap is the penalty: an infeasible recommendation costs at least Δ by definition of the regret. Raising the margin from 5 to 20 *improves* PBO v2's feasible-recommendation rate (0/15 → 4/15) and worsens its mean regret (24.2 → 36.7).
- CRE24 differs from the other three in three ways at once: feasible fraction, Δ (34 s against 5–6 s) and non-smooth outcomes. Four tasks, one of them the development task, cannot separate these.

**Fix:** make the infeasible-recommendation rate and the feasible-regret the primary metrics, quote regret gaps only together with Δ, and claim at most "PBO recommends infeasible designs when the feasible region is ≤ about 1 % of the box and the human gives no direction".

### F4. Not an advantage of our method — confirmed, and sharper than in the pilot

**Evidence (confirmation, paired, 15 seeds):**

| task | ours − oracle-PBO | ours − sim+design | ours − ours_nocon | first feasible simulation, ours / BOPE / oracle (median, 1-based) | initial simulations |
| --- | --- | --- | --- | --- | --- |
| CRE23 | +0.02 ± 0.10 | −0.07 ± 0.11 | −0.41 ± 0.14 | 1 / 1 / 1 | 10 |
| CRE31 | +0.69 ± 0.49 | −0.37 ± 0.54 | −2.31 ± 0.94 | 3 / 3 / 3 | 16 |
| CRE32 | +0.17 ± 0.14 | −0.07 ± 0.17 | −1.48 ± 0.43 | 15 / 15 / 15 | 14 |
| CRE24 | +0.10 ± 0.26 | +0.06 ± 0.15 | −22.20 ± 0.24 | 17 / 17 / 17 | 16 |

- Ours is indistinguishable from PBO with a feasibility oracle and from ours without outcome duels on every task. Without the constraint handling ours is PBO (CRE24: 23.65 against 24.16, 15/15 infeasible).
- On the two small-region tasks the first simulation *after* the initial design is already feasible, for ours, for BOPE's constrained qLogNEI and for the oracle's constrained EI alike. The feasible regions of these analytic problems are easy for a GP to learn: CRE24's 0.42 % is mostly one near-linear constraint in two variables (x₁/x₂ ≥ 5 is satisfied on 1.0 % of the box; `c1_formulas.out`).
- **Would random search with the simulator do as well?** No. Rejection sampling inside ours' simulation cap finds a feasible design in 17 % of runs on CRE24 (46 simulations; expected 238 draws) and 70 % on CRE32 (44 simulations); with 2000 simulations it always does but still ends at 7.7 s and 4.0 s (`simfeas_koth` in `c4`). So the advantage is not merely "has a feasibility check": it is "has a feasibility check and a surrogate that extrapolates it", which every simulator method here has.
- **Simulations spent** (confirmation means): ours 36 / 45 / 44 / 46 on CRE23 / CRE31 / CRE32 / CRE24, of which 25–29 are incumbent simulations and 0.0–0.1 are "search". The count is reported in the author's tables. The "search = 0" column misleads: the feasible region is found by the incumbent-verification step, which is the search in practice. On every constrained task the verification simulations take 25–29 of the 30 adaptive simulations, so the three-action rule's own simulation choice is rarely exercised.
- `pbo_v2_beta1_feasoracle` evaluates true feasibility on 338,820 designs in one 60-comparison CRE24 run (480 calls; `c6` item 4). notes/16 calls it a simulator-using method; the number should be stated.

**Plainly:** the constraints result shows that a method which can query the constraints and model them asks the human only about feasible designs and never recommends an infeasible one (0 of 720 checkpoints for ours across the four tasks). It shows nothing about partially measurable preferences: the same result is obtained without outcome duels and without an outcome model.

### F5. The `u_only` arm penalises PBO by construction — would overstate PBO failure if presented as a result

**Where:** task rule R2′ requires the box optimum to be infeasible; `scoring.py:369–384` scores every method by U_c.

**Evidence:** CRE31 `u_only`, PBO v2: regret 6.35 ± 0.00, 15/15 "infeasible", all seven coordinates of every recommendation on the cube boundary. PBO finds the exact unconstrained optimum, which violates a constraint whose gain is 0.86 s, and is charged Δ. CRE23: 6/15 infeasible (gain 0.000 s), CRE32: 11/15 (gain 0.09 s). The author labels this arm "a bound, not evidence"; keep that label in any table.

### F6. BOPE recommends designs that are infeasible by a hair — small bias against BOPE; the BOPE leg of H1 is decided by the unmeasured part

**Where:** `methods/core.py:383–397` (recommendation = `constrained_argmax` with PoF ≥ 0.95, never simulated); ours has the incumbent-verification step (`v2.py:454–473`) from the three development iterations, BOPE has no counterpart.

**Evidence (`c5_c1_extra.out`):** checkpoints declared admissible but truly infeasible: BOPE 50/180 on CRE31, 7/180 on CRE23, 4/180 on CRE32 and CRE24; ours 0/180 on each. Final recommendations infeasible: 6/15 (CRE31), 2/15 (CRE23), normalised violations 1e-4 to 7e-4, each charged ≥ Δ. Inflation of BOPE's mean regret: about 2.3 s of 70.0 (CRE31) and 0.7 s of 17.9 (CRE23).

**The fix after the pilot crash** (`core.py:349–356`, `_Sliced.forward` for `samples.dim() < 3`): I read it and it is correct for BoTorch's infeasible-cost call (posterior mean of shape (n, o) → objective averaged over preference samples). All 60 BOPE confirmation runs finished; on CRE24 and CRE32 the first feasible simulation comes at the first adaptive step, so the path that crashed is exercised and works. Constraint handling (feasibility-weighted qLogNEI over a batched outcome+constraint model, `prune_baseline=False`, `core.py:364–370`) is the natural BoTorch composition; I did not find a published "standard constrained BOPE" to compare against.

**What the BOPE comparison shows:** BOPE's regret equals its floor (17.9 / 70.0 / 6.9 / 7.3 against floors 21.3 / 71.8 / 6.1 / 6.8). Rule R3 selects tasks with a floor ≥ 3 s, so "ours beats BOPE" (t = −5.7 to −56) is the v2 result about the unmeasured part and was guaranteed by task selection. It adds no information about constraints. Note also that BOPE beats PBO v2 by 16.9 s on CRE24: a simulator that ignores a still beats no simulator.

**Fix:** let BOPE recommend the best simulated feasible design or simulate its recommendation; report BOPE's feasible-regret.

### F7. CRE24 ground truth: correct to 0.001 s in the main arm, inconsistent by 0.05 s across arms, and sitting on a 1.1 s discontinuity — cosmetic for the 20 s effects, decisive for anything near 1 s

**Where:** `scoring.py:252–257` keys the optimum by `TaskConfig.key()`, which includes `human` and `pen_margin` (`task.py:81–86`) although u_opt depends on neither; BOCoDe `CRE_problems.py:272` rounds x₃.

**Evidence (`c2_optima_*.out`, `c6_misc.out`, snapshot `optima.json`, logged `u_opt`):**

| task | cached feasible optimum | my best (method) | improvement |
| --- | --- | --- | --- |
| CRE23 | −0.27028048 | −0.27028048 (feasibility-rule DE ×3, 150/150 SLSQP starts) | 0.0000 s |
| CRE31 | 1.63510882 | 1.63510883 | 0.0000 s |
| CRE32 | −0.10571162 | −0.10571161 | 0.0000 s |
| CRE24, main arm | −0.80050450 | −0.80048699 (DE ×3 and exact enumeration of the 12 tooth counts) | **+0.0007 s** |
| CRE24, `margin20` and `u_only` arms | −0.80170446 | same | **+0.051 s** |

- I beat no optimum by a meaningful amount. The three smooth tasks are unimodal as far as 150 SLSQP starts each can tell.
- CRE24: all 150 of my SLSQP starts end 1.25–1.26 s below the optimum, confirming that SLSQP agreement validates nothing here. Enumerating the tooth count gives cell optima at −0.51 s (17 teeth), 0 (18), −0.27 s (19), −1.25 s (20), −2.5 s (21) and worse. The global optimum is at the upper edge of the 18-teeth cell, u₃ = 1.5/11, where x₃ = 18.5 is rounded to 18 by round-half-to-even; at u₃ + 10⁻⁹ the utility drops by 1.10 s.
- The main-arm value was inserted by hand (the entry carries a `note`); the snapshot's own `find_optimum` returns −0.801704, which is what the warm step wrote for the other two keys. So "regret is identical in definition for every setting" is violated by 0.05 s on CRE24 (visible in the logs: ours 1.45 in the main arm, 1.40 under margin 20, same runs).
- Among 8,322 feasible designs of 2 × 10⁶ uniform draws, none is within 1 s of the optimum and 0.05 % are within 2 s. Final recommendations of the simulator methods are spread over 17–20 teeth with mean regrets of 0.6–3.4 s by cell. **Regret differences of about 1 s on CRE24 reflect which tooth count a run lands on and are not meaningful.**
- The cached box optimum of CRE24 is 0.27 s too low (my DE: −0.102457 against −0.108919), so Δ should be 34.3 s, not 34.05 s. The margin still holds with room (best infeasible design 22.6 s below the optimum). Box optima of the other three tasks are confirmed.
- The pilot rescoring (`scripts/rescore_v3.py`) shifts every regret by +1.254 s. For infeasible recommendations the correct change under the new Δ is smaller, so the pilot's CRE24 PBO regrets in notes/16 (25.2, 26.3) are about 2.0 s too high relative to the confirmation's definition (`c3_logs_pilot.out`, column "logged − recomputed"). Affects notes/16 only.

**Fix:** key the optimum by the true utility only; set CRE24 to −0.800487 everywhere; recompute u_box with a global method.

### F8. Task selection — the relaxed rule is defensible procedurally, but three of four tasks have constraints that cost less than 1 s

- Relaxing R2 before any method ran and disclosing it is procedurally fine. The consequence is that on CRE23, CRE31, CRE32 the constraint gain is 0.000, 0.86 and 0.09 s (`c6` item 3). On those tasks feasibility matters only through the 5 s step, a free parameter of the simulated human. Under the written rule only CRE24 passes.
- The four tasks are not a fair sample of anything: one development task, one boundary task, one non-smooth task whose feasible region is a two-variable corner, one clean task (CRE32). On CRE32 the confirmation resolves the gap (−2.33 ± 0.70 against PBO v2, 14/15; −3.71 ± 0.94 against EUBO), which the pilot did not.
- CRE31 corner artefact, confirmed: final recommendations have 5.7–6.2 of 7 coordinates on the boundary for every method except BOPE (4.7), including both PBOs, and oracle-PBO scores exactly 0.00 in 15/15 seeds. The task tests whether a method learns seven monotone directions.
- Ours had three design iterations of constraint handling on the development task; PBO and BOPE had none (the author says so). F6 is one visible consequence.
- Penalty sensitivity is one-sided: only margin 20 was run. A margin of 1–2 s and a hinge are the informative directions.

### F9. Simulations wasted on already-simulated designs — cosmetic, slightly against the simulator methods

**Where:** `v2.py:389–391` (the three-action rule's simulation target is chosen by `uh2`, which is not zero at simulated designs).

**Evidence (`c8_dups.out`):** exact duplicates among simulations, all from the rule's own `mv` step: `ours_v2_beta1_noverify` 107 of 545 on CRE31, `sim_design_composite_v2_beta1` 66 of 675 on CRE31, ours 17 of 669 on CRE31 and 10 of 690 on CRE24. Not introduced by v3; the corner task exposes it.

### F10. Tests — 96 pass in my copy (201 s); gaps that matter

- `test_constraints.py:84` asserts `n_agree >= 3`, the criterion notes/16 itself declares invalid.
- `test_constraints.py:305` guards the regression assertion with `if bool(t.feasible(x))`. The design is feasible today (I checked: regret +0.23 s), so the assertion runs, but a change in tolerance would silently skip it. The 2¹⁶-point Sobol check in the same test could not have caught the pilot's 1.25 s error on a 0.42 % region.
- `test_constraints.py:222–248`: the spy patches `simulate` and `simulate_constraints` only; the docstring claims the constraint functions are covered. They cannot be patched that way because scoring calls them. My check: `Task.feasible` is called 0 times in a full `pbo_v2_beta1` run (`c6` item 4), and reading shows `task.feasible` / `task.violation` are referenced by methods only in `constraints.py:59–67` (oracle).
- `test_regret_penalises…` compares optima across human settings on CRE23 only; on CRE24 it would fail by 0.05 s (F7).
- The published-formula test covers one constraint of one problem. My `c1` covers all objectives and constraints of the four tasks (below).
- Untested: the search branch of `feasibility_sim` (triggered 2 times in 15 runs on CRE24); the cap-reached path; `rescore_v3.py`; `summarize_v3.py`; the oracle method when no evaluated design is feasible; BOPE's recommendation feasibility.
- No tautology that hides a bug. `test_penalised_utility` re-derives Δ from the same formula but also checks the margin property on an independent sample.

---

## What I checked and found correct

- **Constraint formulas and signs** (`c1_formulas.out`): BOCoDe CRE23, CRE24, CRE31, CRE32 against the published `reproblem.py` (downloaded from the Tanabe & Ishibuchi repository) on 4000 Sobol designs each: bounds identical, objectives identical to 1e-15 relative, max(0, c_BOCoDe) equals the published violation to 1e-15, feasibility agrees on 4000/4000. The published code also rounds x₃ in CRE24.
- **Feasible fractions** (2²⁰ uniform draws): 64.26 %, 18.16 %, 2.61 %, 0.422 % (SE ≤ 0.05 points), matching the cache; the 1e-6 tolerance changes nothing at this precision.
- **Penalised utility** (`task.py:228–245`): matches the written definition; every infeasible design is at least 5.0 s below the feasible optimum on the three smooth tasks (my DE over infeasible designs gives exactly Δ) and 22.6 s on CRE24.
- **Regret**: one `Scorer` for all methods; recomputed from `x_rec` for all checkpoints of all 840 confirmation logs with zero difference; smallest regret in any confirmation log 0.000 s (CRE31, at the corner), none negative.
- **Noise scale over feasible designs**: read in `task.py:265–295`; not recomputed independently.
- **Leakage**: methods touch `task.feasible` / `task.violation` only in the oracle indicator; `pen_delta`, `u_opt`, `x_opt`, `v_med` are used only by the human, the scorer and the post-run annotation; the oracle variant is selected only by the registry entry `pbo_v2_beta1_feasoracle` (`methods/__init__.py`). The simulator methods receive constraints divided by a scale estimated from 65,536 box samples — the same kind of normalisation as the outcomes.
- **PBO's candidate and initialisation scheme** (read only): 256 fresh Sobol candidates per round plus compared designs and local perturbations, no initial design for PBO v2, three random pairs for PBO-EUBO. Reasonable for a method that knows nothing about feasibility.
- **PBO's GP on the discontinuous utility**: the amplitude adapts (final s² median 20–54, maximum 118 under the penalised human; prior median 4) and the shortest lengthscale has median 0.4–0.8 by task (minimum 0.12). It copes on the three moderate tasks: PBO v2 ends at 1.5 / 1.5 / 2.9 s against 0.3 / 0.0 / 0.4 s for the same model with true feasibility, so the discontinuity costs about 1.2–2.5 s. PBO beats the model-free winner-stays controls there (controls: 2.1 / 9.2 / 5.7 s at best).

## Fairness to PBO: how fast does it find a feasible design?

First comparison that shows a feasible design (confirmation, margin 5, median [min, max], runs that never do):

| task | PBO v2 | PBO-EUBO | chance (two uniform designs per duel) |
| --- | --- | --- | --- |
| CRE23 | 1 [1, 1], 0/15 | 1 [1, 2], 0/15 | 1 |
| CRE31 | 2 [1, 5], 0/15 | 3 [1, 6], 0/15 | median 2 |
| CRE32 | 22 [1, 56], 1/15 | 12 [6, 25], 2/15 | median 14, mean 20 |
| CRE24 | between comparison 2 and 12 in the 8 runs that do; 7/15 never | between 5 and 51 in the 8 runs that do; 7/15 never | 40 % of runs within 60 duels |

On the two small-region tasks PBO reaches feasible designs at about the rate of uniform sampling. The penalised human does not steer it there faster within 60 comparisons; what it does (on CRE32) is make PBO stay once it arrives.

## Conclusions of notes/16 against the logs

Recomputed from `results_v3/dev_CRE23` and `eval_rescored` (`c3_logs_pilot.out`): every regret mean, SE, seed list and paired difference in sections 3.1–3.2 reproduces. Overstatements and understatements:

- **Overstated:** "preference-only BO never finds it" (F1: pilot seed 0 was shown two feasible designs). Not rechecked: the duel counts "325 of 420" and "356 of 420".
- **Overstated by about 2 s:** rescored CRE24 regrets of infeasible recommendations (F7).
- **Understated:** the pilot called CRE32 unresolved and CRE31 "ours not better". With 15 seeds CRE32 resolves (−2.33 ± 0.70) and CRE31 leans to ours without resolving (−0.78 ± 0.61, 13/15 seeds better, driven by the corner).
- **Accurate and confirmed:** "the advantage is feasibility knowledge, not our method"; BOPE untested in the pilot (it now runs, and sits at its floor); the 64 % prediction miss (the gap at 64 % is −1.23 ± 0.48, where none was predicted).
- **Decision rule 0.6 applied to the confirmation:** supported on CRE32 and CRE24 (both legs beyond 2 SE), not supported on CRE31 (PBO leg at 1.3 SE). The mechanism check passes everywhere. By the author's own rule H1 "looks mixed", and the BOPE leg is uninformative (F6).

## Controls a referee would require

1. **PBO that keeps what it is shown**: recommendation restricted to compared designs or an incumbent-vs-challenger rule. Tests F1 directly.
2. **PBO + constraint GPs from the same ≤ 46 simulations, no outcome model.** `feasoracle` is its upper bound; this is the realistic "has a simulator for feasibility only" method and the direct test of "our method or a feasibility check".
3. **Human-model sensitivity**: a hinge that outweighs the constraint gain, a margin of 1–2 s, and explicit "unacceptable" feedback with a feasibility classifier in PBO (the baseline the author names in section 5 and did not build).
4. **Report by default**: infeasible-recommendation rate, feasible-regret, "ever shown a feasible design", simulations to first feasible design, and the oracle's feasibility-evaluation count.
5. **Tasks**: at least one smooth task with feasible fraction ≤ 3 % and a constraint gain of several s, with an interior optimum. At present that cell is empty: CRE24 has the gain but not the smoothness, CRE32 the smoothness but not the gain.
6. Model-free references in every table (winner-stays random and local search; rejection sampling with the simulator), from `c4_prefonly_controls.py`.

## Files

`code/review_checks_code_v3/`: `c1_formulas.py/.out`; `c2_optima.py`, `c2_optima_smooth.out`, `c2_optima_CRE24.out` (+ `.json`); `c3_logs.py`, `c3_logs_pilot.out`, `c3_logs_C1_main.out`, `c3_logs_C1_margin20_uonly.out`; `c4_prefonly_controls.py`, `c4_prefonly_controls_margin5.out/.json`; `c5_c1_extra.py/.out`; `c6_misc.py/.out` (item 5 void, see caveat); `c7_pytest_copy.log`; `c8_dups.py/.out`.
