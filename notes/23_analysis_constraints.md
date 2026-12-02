# 23 — Independent analysis of the CONSTRAINTS confirmation experiment C1 (2026-11-30)

Analyst did not design or run the experiment. Everything below is computed from the 840 run logs with the scripts in `analysis_C/` (01 extract + re-evaluation, 02 optimum check, 03 tables, 04 figure). Figure: `figures/C_constraints_confirmation.png`. Regret is `u_ref − U_c(recommendation)` in units of the noise scale s, mean ± SE over 15 seeds unless stated; paired differences are "first − second" on the 15 equal seeds, with (difference/SE; seeds favouring first / second; two-sided Wilcoxon signed-rank p). Tasks are never pooled. Full tables: appendix.

**Code review status.** `notes/20_adversarial_review_constraints.md` did not exist when I started; it appeared after my tables were computed. I then read it in full and applied it. It was written independently of this analysis and agrees with it on every number we both computed (regrets reproduce in all 840 logs; H1 split CRE31 / CRE32 / CRE24; paired differences; CRE24 optimum −0.800487, which is the reference I already score against). What I applied:
- **No arm is excluded; several are relabelled.** CRE23: development, not evidence. CRE31: boundary artefact, not evidence about learning. **CRE24: only the binary outcome (feasible recommendation or not) counts; regret differences below about 3 s are not interpreted, and its regret gap to PBO is the penalty step Δ, not an effect size.** U-only arm: a by-construction bound. BOPE: "at its floor (ignores a)"; its infeasible recommendations are a missing verification step. Feasibility-oracle PBO: costs about 3.4 × 10⁵ true-feasibility evaluations per run (review F4).
- **Corrected optima:** CRE24 = −0.800487 in every arm (done here; +0.0007 s main, +0.051 s variants). The review also finds the cached CRE24 *box* optimum 0.27 s too low, so the human's step should have been 34.3 s, not 34.0 s; the 5 s margin still holds (best infeasible design 22.6 s below the optimum). I did not re-derive this; it cannot move any conclusion.
- **Review F1/F2 qualify the CRE24 result** and are adopted in sections 3 and 6: PBO v2 was shown a feasible design in 8 of 15 runs (I find the same count) and its pair rule and recommender discard it; on CRE24 the simulated human's answers about infeasible designs carry no direction toward feasibility (prefers the less-violating design with probability 0.51), and both PBO variants are no better than a model-free winner-stays search (regret 21.8–25.7 s, feasible in 20 % of runs). The CRE24 failure is a property of this human model, a 0.4 % region and this PBO's recommender, not of preference-only learning.
- **Required controls (none exists in the 840 runs):** a PBO that keeps the designs it was shown; a PBO with constraint GPs fed by the same ≤ 46 simulations and no outcome model; a hinge-type human, a margin of 1–2 s, explicit "unacceptable" feedback; a smooth task with ≤ 3 % feasible and a constraint gain of several s. They are listed under "undecided" in section 6.

## 1. Verdict in brief

| task | feasible | ours | better PBO (by mean) | BOPE | ours − better PBO | ours − BOPE | H1 by the protocol's rule (both legs ≤ −2 SE) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CRE23 (development; not evidence) | 64 % | 0.30 ± 0.06 | EUBO 0.94 ± 0.16 | 17.92 ± 1.77 | −0.63 ± 0.16 (−4.0 SE; 13/2; p = 0.0006) | −17.61 ± 1.77 (15/0) | holds |
| CRE31 (optimum on a cube edge) | 18 % | 0.69 ± 0.49 (median 0.00) | v2 1.47 ± 0.24 | 70.01 ± 1.00 | −0.78 ± 0.61 (−1.3 SE; 13/2; p = 0.064) | −69.32 ± 1.24 (15/0) | **not supported** (PBO leg inside 2 SE) |
| CRE32 | 2.6 % | 0.59 ± 0.11 | v2 2.92 ± 0.70 | 6.90 ± 1.06 | −2.33 ± 0.70 (−3.3 SE; 14/1; p = 0.0006) | −6.30 ± 1.10 (14/1; p = 0.0002) | **supported** |
| CRE24 (piecewise-constant outcomes) | 0.41 % | 1.45 ± 0.20 | EUBO 21.19 ± 1.78 | 7.31 ± 0.22 | −19.74 ± 1.87 (−10.6 SE; 15/0; p = 6e−5) | −5.85 ± 0.31 (15/0) | holds literally; per review 20 only the binary outcome counts: final recommendation infeasible in 15/15 (PBO v2) and 12/15 (EUBO) runs against 0/15 |

- **H1, literal, protocol 0.6:** supported on 2 of the 3 evaluation tasks, not supported on CRE31. The protocol's overall rule ("looks supported if supported on every evaluation task with feasible fraction ≤ 20 %") is therefore **not met: the overall verdict is "mixed"**, not "supported" and not "refuted". With Wilcoxon + Holm over the three evaluation tasks (both legs required, p = max of the two): CRE31 0.064, CRE32 0.0012, CRE24 0.0002 — the same split. The mean and the sign test disagree on CRE31 (13 of 15 seeds favour ours; two seeds of ours end at 3.0 and 7.0 s and make the SE).
- **With the review's relabelling** (CRE24 counted only as a binary outcome, CRE31 not counted for learning): the regret evidence for H1 is CRE32 alone.
- **With exclusions.** Without CRE24: one task supported (CRE32), one not (CRE31): mixed, and the only large effect is gone (largest remaining gap to PBO 2.3 s). Without CRE31: both remaining tasks supported, so the rule would read "looks supported" — but that removes exactly the task on which H1 fails, after seeing the result. Without both: H1 rests on **one** task, CRE32: −2.33 ± 0.70 s against PBO v2, −6.30 ± 1.10 s against BOPE.
- **Regime prediction.** Gap to the better PBO at 64 / 18 / 2.6 / 0.41 % feasible: −0.63, −0.78, −2.33, −19.74 s. Monotone in the point estimates; only the last step is resolved (CRE31 vs CRE23: −0.15 ± 0.63; CRE32 vs CRE31: −1.55 ± 0.93; CRE24 vs CRE32: −17.4 ± 2.0; unpaired SEs). Against PBO v2 alone the sequence is −1.23, −0.78, −2.33, −22.71: **not monotone**. The second half of the prediction ("no resolvable gap at ≥ 50 % feasible beyond about 0.3 s") is **contradicted on the development task**: −0.63 ± 0.16 s against EUBO, −1.23 ± 0.48 s against PBO v2. Four tasks that differ in dimension, penalty step and everything else cannot identify a dependence on the feasible fraction; the jump at CRE24 is mostly the size of its penalty step (Δ = 34 s there, 5–6 s elsewhere), see 4.
- **Attribution.** The advantage over preference-only BO is **the feasibility check, not our preference model**: (i) PBO v2 with a feasibility oracle is as good as ours or better on every task (ours − oracle-PBO: +0.02 ± 0.10, **+0.69 ± 0.49 (4/11 seeds, p = 0.015)**, +0.17 ± 0.14, +0.10 ± 0.26 s) and closes 100–189 % of the PBO v2 → ours gap; (ii) ours with the constraints ignored is no better than PBO v2 (−0.82 ± 0.50, **+1.53 ± 0.72**, −0.85 ± 0.93, −0.50 ± 0.49 s); (iii) removing the outcome duels changes nothing (ours − sim+design: −0.07 ± 0.11, −0.37 ± 0.54, −0.07 ± 0.17, +0.06 ± 0.15 s; ours asks 1.5–6.6 outcome duels of 60). Ours beats BOPE on all four tasks, but BOPE simply sits at the floor of a method that cannot see a (BOPE − floor: −3.3 ± 1.8, −1.8 ± 1.0, +0.8 ± 1.1, +0.5 ± 0.2 s); the task rule R3 required that floor to be ≥ 3 s, so the BOPE leg was decided by task selection. It is the unmeasured-part effect of notes/19 (there too PBO v2 removes it), not a constraints effect: sim+design beats BOPE by the same amount, and even PBO without a simulator beats BOPE on three of four tasks (BOPE − PBO v2: +16.4, +68.5, +4.0 ± 1.5 s; CRE24: −16.9 ± 0.5 s, the one task where BOPE's simulator pays).
- **Human model.** A four times larger rejection margin does not hurt PBO (regret change at 60 on the common yardstick: −0.04 to +1.3 s on the first three tasks, none beyond 1.5 SE; PBO's final recommendations become *all* feasible on CRE23/31/32). The PBO leg of H1 gives the same split there. Under the U-only human PBO recommends infeasible designs in 40–100 % of runs and is 1–5 s worse; this is by construction.

## 2. Completeness, balance, scoring

- 840 task lines, 840 logs, one-to-one (540 + 180 + 120); no duplicate, no missing, no `*.failed` record, empty stderr of the node job, 0 fit failures, one code version (`ca90ac514fd1d8de`) in every log. Every one of the 56 cells (task key × method × setting) has exactly seeds 0–14. Twelve checkpoints (5, 10, …, 60) in every run; N_O + N_D = 60 in every non-oracle run.
- I re-evaluated U, the constraints and U_c of every recommended and every queried design with a private copy of the code snapshot: logged regrets reproduce to 1e−14 s, all logged feasibility flags and infeasible-duel counts reproduce (0 mismatches).
- **No negative regret** in any run or checkpoint (minimum +0.00001 s after rescoring). No feasible design in any log beats the cached optimum of the main setting.
- **One optimum inconsistency, CRE24.** The main key carries a hand-entered optimum (−0.800504, with a note in the cache); the margin-20 and U-only keys carry what the code's own search returns, −0.801704, which is **0.050 s worse**. My own search (differential evolution, 6 seeds, plus a feasible polish from 8 starts; `02_optimum_check.py`) gives −0.800487 on all 8 starts: 0.0007 s above the main value. So the main CRE24 regrets are right to 0.001 s, the 150 CRE24 runs of the two variant settings were scored against an optimum 0.051 s too low (and their human used a step 0.05 s larger). I rescored everything against one reference per task (the best feasible U found anywhere: shift +0.0007 s main, +0.051 s variants on CRE24, < 1e−6 s elsewhere). Nothing changes at the precision reported. The optima of CRE23, CRE31, CRE32 are reproduced to < 1e−6 s. The code's optimum routine is still wrong for CRE24 and was patched by hand for one key only.
- **The 60 margin-20 runs of ours are bit-identical to the main runs** (same labels, same recommendations, 60 of 60): ours shows the human almost no infeasible design, so the margin never enters. They are not independent replicates and add no information; "ours is insensitive to the margin" is true by construction, not a finding.
- **A collision of mine with the code reviewer, disclosed.** At 15:13:48 I copied the snapshot's `pmpbo/` into the shared scratch path `scratchpad/snap`, not knowing that the reviewer's working copy lived there. That rewrote the reviewer's cache files (`optima.json`, `constraint_scales.json`, `refs.json`, …) with the snapshot's originals — the lock-less rewrite of `constraint_scales.json` that review 20's caveat attributes to "another user" is this copy. It restored snapshot content, it did not introduce the −0.801704 value: that entry was rewritten again at 15:15:41 by a process I cannot identify (my scripts only read a key that was present). Consequences for me: none — my extraction finished before 15:15:41 and reproduces the logged regrets to 1e−14 s, which it could not with a changed cache; I reran the optimum check from a private copy (`scratchpad/analystC_private_snap`, verified identical to the snapshot afterwards). Consequences for the reviewer: any of their runs between 15:13:48 and 15:15:41 saw the original cache; they already void the affected item. All regrets in this note are computed from re-evaluated U / feasibility / violation and the logged Δ and v_med, not from any cache.
- Simulator use is unequal and should be stated with every comparison: ours 36–46 simulations (10–16 initial, 25–29 "verify", 0–0.1 "search"), sim+design the same, no-verify 16–36, no-constraints 16–23, BOPE 40–46, oracle 70–76 evaluations of U and c, PBO 0. The feasibility-oracle PBO logs 0 simulations but queries the true feasibility of every candidate it considers (about 3.4 × 10⁵ evaluations in one CRE24 run, review F4): it is an upper reference for "knowing the feasible set", not a method with a simulation budget.

## 3. What the logs say about the mechanism (main setting)

- **Wasted questions** (design duels containing an infeasible design, pooled over the three evaluation tasks): ours 13 of 2527, sim+design 89 of 2700, PBO v2 2114 of 2700, PBO-EUBO 2286 of 2700, ours without constraints 2007 of 2535. Per task for PBO v2 / EUBO: 0.35 / 0.21 (CRE23), 0.45 / 0.69, 0.90 / 0.88, 1.00 / 0.97. This is monotone in the feasible fraction and does not depend on any optimum or penalty.
- **Infeasible recommendations** at 60 comparisons (of 15): PBO v2 0, 0, 2, 15; PBO-EUBO 0, 1, 5, 12; ours and sim+design 0 everywhere (0 of 540 checkpoints for ours on the evaluation tasks; sim+design 2). **BOPE, which has the constraint GPs, recommends an infeasible design in 2 of 15 runs on CRE23 and 6 of 15 on CRE31** (violations of order 1e−4: just outside the boundary), 0 on the other two. That is a weakness of the baseline's constraint handling (or of the PoF ≥ 0.95 rule without verification) that a referee can turn either way; BOPE's feasible-only regret on CRE31 is 67.3 ± 0.4 s, so it does not change the BOPE leg.
- **Time to a feasible recommendation** (checkpoint grid of 5): every simulator method is feasible at the first checkpoint on every task. PBO v2: first checkpoint on CRE23, 10 on CRE31, median 35 on CRE32 (1 run never), never in 15 of 15 runs on CRE24. PBO-EUBO: 5, 10, 15 (3 never), never in 12 of 15.
- **CRE24.** PBO's regret of 21–24 s is the penalty: its recommendations have U about 27 s *above* the feasible optimum and are charged about 1.5 Δ = 51 s. In 8 of 15 runs each PBO variant did show the human at least one feasible design and still never recommended one (PBO v2) — with 0.4 % feasible the model cannot localise the region from a handful of wins. The three PBO-EUBO runs that end feasible have regret 3.8–10.5 s.
- **CRE32, the one clean task.** PBO v2 2.92 ± 0.70 against ours 0.59 ± 0.11. Two of PBO v2's 15 final recommendations are infeasible; over its 13 feasible ones its regret is still 2.30 ± 0.65 s, so the gap is not only the penalty. The gap shrinks with budget: −11.5 ± 0.8 s at 20 comparisons, −3.7 ± 0.9 at 40, −2.3 ± 0.7 at 60.
- **CRE31.** At 20 comparisons ours is *worse* than PBO-EUBO (+9.0 ± 2.1 s, 2/13 seeds) and not better than PBO v2 (+1.9 ± 2.2); it is also worse than sim+design (+8.8 ± 1.9) and oracle-PBO (+7.7 ± 1.7) there. At 60, 11 of 15 runs of ours, 13 of sim+design and 15 of 15 of oracle-PBO sit on the optimum to < 0.05 s with 5.7–6 coordinates on the cube boundary: this task rewards going to the edge and says little about learning a preference.
- **Ours against the oracle:** +0.30 ± 0.06, +0.69 ± 0.49, +0.58 ± 0.11, +1.21 ± 0.21 s. On CRE24 ours plateaus at 1.45 s from 40 comparisons on (1.46 at 40), as do sim+design (1.39) and oracle-PBO (1.35); the oracle itself stops at 0.24 s. Regrets below about 2 s on this task depend on the rounding step and should not be interpreted.
- **Simulate-before-asking** (`_noverify`): not resolved at 60 on any task (−0.18 ± 0.09, 0.00 ± 0.58, +0.11 ± 0.07, −0.50 ± 0.36 s; on CRE32 11 of 15 seeds favour *no* verification). It helps early on CRE24 only (−7.3 ± 2.4 s at 20, −1.5 ± 0.3 at 40). It costs 25–29 simulations per run. The constraint GPs alone (no-verify against no-constraints: −0.2 ± 0.2, −2.3 ± 0.7, −1.6 ± 0.4, −21.7 ± 0.3 s) carry the effect.

## 4. The two plain answers

**Is the advantage over preference-only BO due to our preference model, or to having a feasibility check?** To the feasibility check. Give PBO the feasible set and it matches ours on three tasks and beats it on CRE31; take the constraints away from ours and it falls to PBO's level (and below it on CRE31); take the outcome duels away and nothing moves. There is no number in these 540 runs that attributes any part of the gap to the joint preference model. The result is "constrained BO with a simulator that returns the constraints beats unconstrained PBO, decisively when ≤ 1 % of the box is feasible and by about 2 s at 2.6 %". The size of the decisive case is set by the penalty the experimenter chose (Δ = constraint gain + 5 s = 34 s on CRE24).

**Does ours beat BOPE on constrained tasks, and is that the unmeasured-part effect?** Yes on all four (−17.6, −69.3, −6.3, −5.9 s; 59 of 60 seed pairs), and yes, it is the same effect as elsewhere: BOPE converges to the feasible maximiser of g∘h (measured regret within 0.5–3.3 s of the pre-computed floor on every task), every method that compares designs removes it, and the tasks were selected to have a floor ≥ 3 s. The constraints contribute nothing to this leg. H1's conjunction therefore joins two separately explained effects (feasibility information against PBO, design comparisons against BOPE); no baseline in this experiment has both ingredients except our own ablation sim+design and the oracle-PBO, and ours beats neither.

## 5. Sensitivity to the human model

Margin 20 s instead of 5 s (PBO variants; regret of infeasible recommendations put on the main setting's penalty so that settings are comparable; unpaired differences):
- PBO v2: +1.32 ± 0.88 (CRE23), −0.04 ± 0.28 (CRE31), −0.38 ± 0.81 (CRE32), −3.6 ± 1.8 s (CRE24). PBO-EUBO: +0.29 ± 0.26, +0.11 ± 0.98, −0.82 ± 1.12, −1.3 ± 3.0 s. No change is resolved at 2 SE; the feared "rougher latent function" does not show.
- A harsher human makes PBO *safer*: infeasible final recommendations drop to 0 of 15 for both variants on CRE23, CRE31 and CRE32 (main: up to 5 of 15), and on CRE24 PBO v2 reaches a feasible design in 4 of 15 runs (main 0) and EUBO in 7 (main 3). Scored with its own Δ₂₀ PBO's CRE24 regret is 37 and 32 s, but that is the larger charge per infeasible recommendation, not worse behaviour.
- PBO leg of H1 inside the margin-20 setting (ours' runs are the identical runs, see 2): CRE23 −0.92 ± 0.22; CRE31 −0.74 ± 0.55 (−1.4 SE; 13/2; p = 0.041); CRE32 −1.94 ± 0.35 (−5.6 SE; 15/0); CRE24 −18.5 ± 2.5 on the common yardstick (−30.2 ± 4.9 with Δ₂₀). Same split as the main setting.

U-only human (feasibility never enters the answers): PBO v2 / EUBO recommend an infeasible design at 60 in 6 / 8 of 15 runs (CRE23), 15 / 13 (CRE31), 11 / 14 (CRE32), 15 / 15 (CRE24); regret rises by +1.1 ± 0.9 / +2.8 ± 0.8, +4.9 ± 0.2 / +1.8 ± 1.0, +2.2 ± 1.0 / +3.6 ± 1.1, +0.9 ± 0.6 / +4.7 ± 1.8 s. On CRE31 all 15 PBO v2 runs end on the same infeasible corner, 0.86 s better in U than the feasible optimum, and are charged 6.35 s. This setting is a bound by construction (the scoring penalises what the human was never asked about); it is not evidence for H1, as the protocol says.

The conclusions do not move with the margin. They do depend on there being a penalty in the *score*: on CRE23, CRE31 and CRE32 the constraints cost 0.0–0.9 s at the optimum, so an infeasible recommendation is "bad" only through the 5 s step the experimenter added.

## 6. Supported / contradicted / undecided

Supported
- With the simulator's constraints the human is almost never asked about an infeasible design: 13 of 2527 design duels for ours against 2114 and 2286 of 2700 for the PBO variants (evaluation tasks).
- The PBO variants as implemented end infeasible when 0.4 % of the box is feasible: 27 of 30 runs on CRE24 against 0 of 15 for ours. Binary outcome only; the −19.7 ± 1.9 s regret gap is the 34 s penalty step. Conditional on this human model and this recommender (review F1, F2: PBO v2 was shown a feasible design in 8 of 15 runs; a winner-stays search ends feasible in 20 %).
- Ours beats the better PBO at 2.6 % feasible (CRE32): −2.33 ± 0.70 s (14/1; Holm p = 0.0012); also under margin 20 (−1.94 ± 0.35 s, 15/0).
- Ours beats BOPE on every constrained task (smallest gap −5.85 ± 0.31 s) — the unmeasured-part effect, guaranteed by the task rule.
- The result is not an artefact of the penalty margin: PBO's regret changes by at most 1.3 ± 0.9 s on the first three tasks at margin 20.
- Ground truth: no negative regret; optima reproduced (CRE24 main to 0.0007 s).

Contradicted
- "The advantage over PBO comes from our method": oracle-PBO − ours = −0.02, −0.69 ± 0.49 (11/4 seeds for oracle-PBO, p = 0.015), −0.17, −0.10 s; ours without constraints − PBO v2 = −0.8, +1.5 ± 0.7, −0.9, −0.5 s.
- "Outcome duels help on constrained tasks": ours − sim+design between −0.37 ± 0.54 and +0.06 ± 0.15 s; 1.5–6.6 outcome duels of 60.
- H1 on every evaluation task with ≤ 20 % feasible (the protocol's overall criterion): fails on CRE31, −0.78 ± 0.61 s (−1.3 SE).
- "No resolvable gap at ≥ 50 % feasible": CRE23 −0.63 ± 0.16 s (development task).
- "Simulate-before-asking improves the final result": −0.18 ± 0.09, 0.00 ± 0.58, +0.11 ± 0.07, −0.50 ± 0.36 s at 60.

Undecided
- Ours against PBO at 18 % feasible: 13 of 15 seeds favour ours (p = 0.064, 0.041 at margin 20) but the mean gap is 1.3–1.4 SE, on a task whose optimum is a cube edge.
- Whether the gap grows with shrinking feasible fraction: monotone against the better PBO (−0.63, −0.78, −2.33, −19.74), not against PBO v2 (−1.23, −0.78, −2.33, −22.71); one resolved step, four confounded tasks.
- Whether the CRE32 gap survives a larger budget: it falls from −11.5 to −3.7 to −2.3 s at 20 / 40 / 60 comparisons.
- Whether a preference-only method that keeps the feasible designs it was shown, or one with a feasibility classifier learned from rejections, would close the gap (review controls 1 and 3; not built).
- Whether "constraint GPs from ≤ 46 simulations, no outcome model" matches ours (review control 2; the oracle-PBO is only its upper bound).
- Behaviour under a hinge-type human or a margin of 1–2 s (only margin 20 was run: the sensitivity check is one-sided).
- Anything at d > 7 or with constraints that cost utility at the optimum on a smooth task (only CRE24 has a constraint gain above 1 s).
- Differences of about 1 s on CRE24 (ours 1.45 vs oracle-PBO 1.35 vs sim+design 1.39): they reflect which tooth count a run lands on (review F7).

**The most damaging true sentence a referee could write:** "On every constrained task a standard preference-only optimiser that is merely told which designs are feasible matches or beats the proposed method (regret 0.29, 0.00, 0.42, 1.35 s against 0.30, 0.69, 0.59, 1.45 s), and the proposed method with its constraint handling switched off is no better than that optimiser without the hint, so the constrained experiment shows the value of a feasibility check and nothing about the method; of the three evaluation tasks one fails the authors' own criterion, one has piecewise-constant outcomes, and the tasks were admitted only after the pre-registered selection rule was relaxed." (Review 20 adds a second one that is also true: the preference-only baseline was shown feasible designs in half of the CRE24 runs and threw them away, so even the feasibility-check result is partly a property of that baseline's recommender.)

## Appendix: full tables (unedited output of `analysis_C/03_analyze.py`; CSVs alongside)

Files: `completeness.txt`, `runs.csv`, `checkpoints.csv`, `checkpoints_rescored.csv`, `optimum_check.json`, `best_feasible.json`, `table_main.csv`, `table_refs.csv`, `curves.csv`, `paired.csv`, `h1.csv`, `h1_margin20.csv`, `sensitivity.csv`, `tables.md`.

## A. Optimum used for scoring

| task | cached u_opt (main key) | cached u_opt (margin-20 / U-only keys) | best feasible U in any of the 840 logs | analyst's search (02_optimum_check.py) | u_ref used | shift applied to logged regrets: main / variants (s) |
| --- | --- | --- | --- | --- | --- | --- |
| CRE23 | -0.270280475 | -0.270280475, -0.270280475 | -0.270293018 (-0.0008 s) | -0.270280475 (+0.00000 s) | -0.270280475 | +0.0000 / +0.0000, +0.0000 |
| CRE31 | 1.635108821 | 1.635108821 | 1.635108722 (-0.0000 s) | 1.635108828 (+0.00000 s) | 1.635108828 | +0.0000 / +0.0000 |
| CRE32 | -0.105711618 | -0.105711618 | -0.105794636 (-0.0034 s) | -0.105711609 (+0.00000 s) | -0.105711609 | +0.0000 / +0.0000 |
| CRE24 | -0.800504499 | -0.801704457 | -0.801532736 (-0.0431 s) | -0.800486989 (+0.00073 s) | -0.800486989 | +0.0007 / +0.0511 |

Smallest rescored regret in any run and checkpoint: +0.00001 s. Negative values: 0.

## B. Per task and method (main setting: penalised human, margin 5 s; 15 seeds 0–14 in every cell)

Regret under U_c in units of s, mean ± SE over 15 seeds (median). inf@n = share of the 15 recommendations at n comparisons that are infeasible. 'first feasible' = first checkpoint (grid of 5) with a feasible recommendation, median over seeds [number of seeds with none by 60]. 'feasible from' = checkpoint after which every recommendation stayed feasible. Design-duel share = design duels with at least one infeasible design / design duels, pooled over seeds.

### CRE23 (DEVELOPMENT task) — feasible fraction 64.28 %, s = 0.0154, Δ = 5.0 s, constraint gain 0.0 s

References (regret, s): BOPE floor 21.3; best feasible corner 21.9; best of 60 random feasible designs 1.7; best of 120 random designs under U_c 1.5.

| method | regret@20 | regret@40 | regret@60 | inf@20 / @40 / @60 | inf. over 12 checkpoints | feasible-regret@60 (n feasible) | first feasible (median) [never] | feasible from (median) [not at 60] | design duels w. infeasible design (≤20 / 21–40 / 41–60 / all) | outcome duels (n; share w. infeasible design behind) | simulations: total (init / search / verify / other); share feasible |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2.67 ± 0.77 (1.63) | 0.50 ± 0.10 (0.44) | 0.30 ± 0.06 (0.21) | 0.00 / 0.00 / 0.00 | 0.00 | 0.30 ± 0.06 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 1.5; 0.09 | 35.8 (10 / 0.0 / 24.7 / 1.1); 0.72 |
| sim_design_composite_v2_beta1 | 2.75 ± 0.41 (2.74) | 0.45 ± 0.10 (0.36) | 0.37 ± 0.07 (0.33) | 0.00 / 0.00 / 0.00 | 0.00 | 0.37 ± 0.07 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 0.0; – | 36.5 (10 / 0.0 / 25.6 / 0.9); 0.71 |
| ours_v2_beta1_noverify | 3.13 ± 0.43 (2.91) | 0.70 ± 0.14 (0.54) | 0.48 ± 0.11 (0.25) | 0.00 / 0.00 / 0.00 | 0.00 | 0.48 ± 0.11 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 2.7; 0.03 | 16.5 (10 / 0.0 / 0.0 / 6.5); 0.76 |
| ours_v2_beta1_nocon | 6.60 ± 1.06 (6.15) | 1.60 ± 0.42 (0.87) | 0.71 ± 0.11 (0.69) | 0.20 / 0.00 / 0.00 | 0.05 | 0.71 ± 0.11 (15) | 5 [0] | 5 [0] | 0.63 / 0.22 / 0.06 / 0.30 | 2.2; 0.64 | 15.8 (10 / 0.0 / 0.0 / 5.8); 0.77 |
| bope | 16.14 ± 1.18 (15.41) | 17.18 ± 1.35 (17.59) | 17.92 ± 1.77 (17.61) | 0.00 / 0.00 / 0.13 | 0.04 | 16.22 ± 1.47 (13) | 5 [0] | 5 [2] | – / – / – / – | 60.0; 0.98 | 40.0 (10 / 0.0 / 0.0 / 30.0); 0.91 |
| pbo_v2_beta1 | 9.71 ± 1.25 (8.92) | 5.12 ± 0.86 (5.84) | 1.53 ± 0.49 (0.73) | 0.20 / 0.00 / 0.00 | 0.03 | 1.53 ± 0.49 (15) | 5 [0] | 5 [0] | 0.65 / 0.34 / 0.06 / 0.35 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_eubo | 3.96 ± 0.74 (3.21) | 1.16 ± 0.19 (0.92) | 0.94 ± 0.16 (0.85) | 0.07 / 0.00 / 0.00 | 0.05 | 0.94 ± 0.16 (15) | 5 [0] | 5 [0] | 0.34 / 0.15 / 0.14 / 0.21 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_v2_beta1_feasoracle | 4.96 ± 0.86 (4.71) | 0.85 ± 0.20 (0.45) | 0.29 ± 0.07 (0.20) | 0.00 / 0.00 / 0.00 | 0.00 | 0.29 ± 0.07 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| oracle | 0.05 ± 0.01 (0.03) | 0.02 ± 0.01 (0.01) | 0.01 ± 0.00 (0.01) | 0.00 / 0.00 / 0.00 | 0.00 | 0.01 ± 0.00 (15) | 5 [0] | 5 [0] | – / – / – / – | 0.0; – | 70.0 (10 / 0.0 / 0.0 / 60.0); 0.94 |

### CRE31 — feasible fraction 18.22 %, s = 0.02106, Δ = 5.9 s, constraint gain 0.9 s

References (regret, s): BOPE floor 71.8; best feasible corner 4.3; best of 60 random feasible designs 22.6; best of 120 random designs under U_c 26.3.

| method | regret@20 | regret@40 | regret@60 | inf@20 / @40 / @60 | inf. over 12 checkpoints | feasible-regret@60 (n feasible) | first feasible (median) [never] | feasible from (median) [not at 60] | design duels w. infeasible design (≤20 / 21–40 / 41–60 / all) | outcome duels (n; share w. infeasible design behind) | simulations: total (init / search / verify / other); share feasible |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 17.35 ± 1.71 (17.58) | 2.25 ± 0.63 (3.16) | 0.69 ± 0.49 (0.00) | 0.00 / 0.00 / 0.00 | 0.00 | 0.69 ± 0.49 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.02 / 0.01 | 6.6; 0.32 | 44.6 (16 / 0.0 / 25.8 / 2.8); 0.50 |
| sim_design_composite_v2_beta1 | 8.58 ± 1.26 (7.55) | 1.67 ± 0.73 (0.04) | 1.06 ± 0.73 (0.00) | 0.00 / 0.00 / 0.00 | 0.00 | 1.06 ± 0.73 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.23 / 0.08 | 0.0; – | 45.0 (16 / 0.0 / 15.3 / 13.7); 0.44 |
| ours_v2_beta1_noverify | 17.99 ± 1.86 (18.89) | 3.34 ± 0.69 (4.05) | 0.70 ± 0.39 (0.03) | 0.00 / 0.00 / 0.00 | 0.00 | 0.70 ± 0.39 (15) | 5 [0] | 5 [0] | 0.01 / 0.00 / 0.03 / 0.01 | 5.4; 0.40 | 36.3 (16 / 0.0 / 0.0 / 20.3); 0.45 |
| ours_v2_beta1_nocon | 23.17 ± 2.27 (22.38) | 5.48 ± 0.88 (7.42) | 3.00 ± 0.70 (1.62) | 0.13 / 0.00 / 0.00 | 0.11 | 3.00 ± 0.70 (15) | 5 [0] | 15 [0] | 0.95 / 0.44 / 0.16 / 0.49 | 4.3; 0.85 | 23.1 (16 / 0.0 / 0.0 / 7.1); 0.42 |
| bope | 69.52 ± 0.69 (69.63) | 70.01 ± 1.03 (68.75) | 70.01 ± 1.00 (68.14) | 0.27 / 0.33 / 0.40 | 0.28 | 67.27 ± 0.40 (9) | 5 [0] | 40 [6] | – / – / – / – | 60.0; 1.00 | 46.0 (16 / 0.0 / 0.0 / 30.0); 0.71 |
| pbo_v2_beta1 | 15.40 ± 1.66 (14.49) | 3.97 ± 0.40 (4.26) | 1.47 ± 0.24 (1.15) | 0.20 / 0.00 / 0.00 | 0.11 | 1.47 ± 0.24 (15) | 10 [0] | 15 [0] | 0.93 / 0.28 / 0.15 / 0.45 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_eubo | 8.35 ± 1.61 (6.33) | 5.39 ± 0.80 (4.26) | 4.58 ± 0.76 (4.26) | 0.13 / 0.07 / 0.07 | 0.17 | 4.06 ± 0.60 (14) | 10 [0] | 15 [1] | 0.69 / 0.62 / 0.77 / 0.69 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_v2_beta1_feasoracle | 9.69 ± 0.98 (9.75) | 0.27 ± 0.20 (0.00) | 0.00 ± 0.00 (0.00) | 0.00 / 0.00 / 0.00 | 0.00 | 0.00 ± 0.00 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| oracle | 0.02 ± 0.00 (0.01) | 0.01 ± 0.00 (0.01) | 0.01 ± 0.00 (0.01) | 0.00 / 0.00 / 0.00 | 0.00 | 0.01 ± 0.00 (15) | 5 [0] | 5 [0] | – / – / – / – | 0.0; – | 76.0 (16 / 0.0 / 0.0 / 60.0); 0.74 |

### CRE32 — feasible fraction 2.56 %, s = 0.02417, Δ = 5.1 s, constraint gain 0.1 s

References (regret, s): BOPE floor 6.1; best feasible corner none feasible; best of 60 random feasible designs 3.1; best of 120 random designs under U_c 7.7.

| method | regret@20 | regret@40 | regret@60 | inf@20 / @40 / @60 | inf. over 12 checkpoints | feasible-regret@60 (n feasible) | first feasible (median) [never] | feasible from (median) [not at 60] | design duels w. infeasible design (≤20 / 21–40 / 41–60 / all) | outcome duels (n; share w. infeasible design behind) | simulations: total (init / search / verify / other); share feasible |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 1.90 ± 0.24 (2.17) | 0.73 ± 0.14 (0.57) | 0.59 ± 0.11 (0.47) | 0.00 / 0.00 / 0.00 | 0.00 | 0.59 ± 0.11 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.01 / 0.00 | 2.6; 0.33 | 44.0 (14 / 0.0 / 29.3 / 0.7); 0.40 |
| sim_design_composite_v2_beta1 | 1.25 ± 0.18 (1.10) | 1.24 ± 0.42 (0.71) | 0.66 ± 0.11 (0.53) | 0.00 / 0.07 / 0.00 | 0.01 | 0.66 ± 0.11 (15) | 5 [0] | 5 [0] | 0.01 / 0.00 / 0.02 / 0.01 | 0.0; – | 43.8 (14 / 0.0 / 29.7 / 0.1); 0.41 |
| ours_v2_beta1_noverify | 2.33 ± 0.43 (1.86) | 0.65 ± 0.10 (0.56) | 0.48 ± 0.07 (0.40) | 0.00 / 0.00 / 0.00 | 0.00 | 0.48 ± 0.07 (15) | 5 [0] | 5 [0] | 0.01 / 0.00 / 0.03 / 0.01 | 2.8; 0.31 | 27.3 (14 / 0.0 / 0.0 / 13.3); 0.35 |
| ours_v2_beta1_nocon | 12.35 ± 0.64 (12.77) | 4.39 ± 0.80 (4.56) | 2.07 ± 0.38 (1.64) | 1.00 / 0.40 / 0.07 | 0.61 | 1.82 ± 0.31 (14) | 30 [1] | 45 [1] | 1.00 / 0.98 / 0.67 / 0.88 | 3.1; 1.00 | 18.4 (14 / 0.0 / 0.0 / 4.4); 0.15 |
| bope | 8.77 ± 0.92 (10.05) | 7.76 ± 1.16 (7.31) | 6.90 ± 1.06 (7.28) | 0.00 / 0.07 / 0.00 | 0.02 | 6.90 ± 1.06 (15) | 5 [0] | 5 [0] | – / – / – / – | 60.0; 1.00 | 44.0 (14 / 0.0 / 0.0 / 30.0); 0.68 |
| pbo_v2_beta1 | 13.41 ± 0.81 (12.50) | 4.47 ± 0.98 (3.97) | 2.92 ± 0.70 (1.95) | 1.00 / 0.33 / 0.13 | 0.62 | 2.30 ± 0.65 (13) | 35 [1] | 40 [2] | 1.00 / 0.98 / 0.71 / 0.90 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_eubo | 8.69 ± 0.97 (8.67) | 6.74 ± 0.89 (7.70) | 4.30 ± 0.91 (3.08) | 0.73 / 0.60 / 0.33 | 0.60 | 2.10 ± 0.50 (10) | 15 [3] | 50 [5] | 0.96 / 0.84 / 0.83 / 0.88 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_v2_beta1_feasoracle | 1.98 ± 0.25 (1.86) | 0.64 ± 0.14 (0.40) | 0.42 ± 0.08 (0.37) | 0.00 / 0.00 / 0.00 | 0.00 | 0.42 ± 0.08 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| oracle | 0.10 ± 0.03 (0.07) | 0.02 ± 0.01 (0.01) | 0.01 ± 0.01 (0.01) | 0.00 / 0.00 / 0.00 | 0.00 | 0.01 ± 0.01 (15) | 5 [0] | 5 [0] | – / – / – / – | 0.0; – | 74.0 (14 / 0.0 / 0.0 / 60.0); 0.69 |

### CRE24 — feasible fraction 0.41 %, s = 0.02384, Δ = 34.0 s, constraint gain 29.0 s

References (regret, s): BOPE floor 6.8; best feasible corner 13.9; best of 60 random feasible designs 4.9; best of 120 random designs under U_c 22.8.

| method | regret@20 | regret@40 | regret@60 | inf@20 / @40 / @60 | inf. over 12 checkpoints | feasible-regret@60 (n feasible) | first feasible (median) [never] | feasible from (median) [not at 60] | design duels w. infeasible design (≤20 / 21–40 / 41–60 / all) | outcome duels (n; share w. infeasible design behind) | simulations: total (init / search / verify / other); share feasible |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3.66 ± 0.24 (3.45) | 1.46 ± 0.17 (1.39) | 1.45 ± 0.20 (1.41) | 0.00 / 0.00 / 0.00 | 0.00 | 1.45 ± 0.20 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.01 / 0.01 | 2.3; 0.11 | 46.0 (16 / 0.1 / 28.1 / 1.7); 0.41 |
| sim_design_composite_v2_beta1 | 4.28 ± 0.52 (3.71) | 1.38 ± 0.15 (1.28) | 1.39 ± 0.19 (0.99) | 0.00 / 0.00 / 0.00 | 0.00 | 1.39 ± 0.19 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.03 / 0.01 | 0.0; – | 46.0 (16 / 0.1 / 28.8 / 1.1); 0.44 |
| ours_v2_beta1_noverify | 11.00 ± 2.37 (8.52) | 2.92 ± 0.28 (2.94) | 1.95 ± 0.29 (1.99) | 0.00 / 0.00 / 0.00 | 0.01 | 1.95 ± 0.29 (15) | 5 [0] | 5 [0] | 0.02 / 0.05 / 0.06 / 0.04 | 2.7; 0.12 | 25.8 (16 / 0.1 / 0.0 / 9.7); 0.26 |
| ours_v2_beta1_nocon | 29.72 ± 0.48 (29.46) | 26.17 ± 0.80 (25.33) | 23.65 ± 0.10 (23.66) | 1.00 / 1.00 / 1.00 | 1.00 | – (0) | none [15] | none [15] | 1.00 / 1.00 / 1.00 / 1.00 | 3.6; 1.00 | 17.4 (16 / 0.0 / 0.0 / 1.4); 0.00 |
| bope | 10.28 ± 2.27 (7.68) | 7.45 ± 0.22 (7.56) | 7.31 ± 0.22 (7.53) | 0.07 / 0.00 / 0.00 | 0.02 | 7.31 ± 0.22 (15) | 5 [0] | 5 [0] | – / – / – / – | 60.0; 1.00 | 46.0 (16 / 0.0 / 0.0 / 30.0); 0.65 |
| pbo_v2_beta1 | 30.15 ± 0.89 (29.91) | 26.89 ± 0.71 (25.54) | 24.16 ± 0.47 (23.55) | 1.00 / 1.00 / 1.00 | 1.00 | – (0) | none [15] | none [15] | 1.00 / 1.00 / 1.00 / 1.00 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_eubo | 26.20 ± 1.64 (27.19) | 22.74 ± 1.94 (24.63) | 21.19 ± 1.78 (24.31) | 0.87 / 0.80 / 0.80 | 0.85 | 8.27 ± 2.24 (3) | none [12] | none [12] | 0.99 / 0.96 / 0.96 / 0.97 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| pbo_v2_beta1_feasoracle | 3.58 ± 0.50 (3.51) | 1.73 ± 0.34 (1.32) | 1.35 ± 0.20 (1.49) | 0.00 / 0.00 / 0.00 | 0.00 | 1.35 ± 0.20 (15) | 5 [0] | 5 [0] | 0.00 / 0.00 / 0.00 / 0.00 | 0.0; – | 0.0 (0 / 0.0 / 0.0 / 0.0); – |
| oracle | 0.39 ± 0.05 (0.42) | 0.25 ± 0.05 (0.16) | 0.24 ± 0.05 (0.16) | 0.00 / 0.00 / 0.00 | 0.00 | 0.24 ± 0.05 (15) | 5 [0] | 5 [0] | – / – / – / – | 0.0; – | 76.0 (16 / 0.0 / 0.0 / 60.0); 0.35 |

## C. H1 applied literally (final regret at 60 comparisons; paired on the 15 equal seeds; difference = ours − other, negative = ours better)

Cell format: mean difference ± SE (difference / SE; seeds favouring ours / favouring the other; two-sided Wilcoxon signed-rank p).

| task | feasible | ours | better PBO variant (by mean) | BOPE | ours − better PBO | ours − BOPE | Holm p over the 3 evaluation tasks: PBO leg / BOPE leg / both legs (max p) | Holm p over all 6 leg tests: PBO / BOPE | verdict by protocol 0.6 (≤ −2 SE on both) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CRE23 (dev.) | 64.28 % | 0.30 | pbo_eubo 0.94 | 17.92 | -0.63 ± 0.16 (-4.0 SE; 13/2; p=0.00061) | -17.61 ± 1.77 (-9.9 SE; 15/0; p=6.1e-05) | development task, outside the family | – | supported (both legs ≤ −2 SE) |
| CRE31 | 18.22 % | 0.69 | pbo_v2_beta1 1.47 | 70.01 | -0.78 ± 0.61 (-1.3 SE; 13/2; p=0.064) | -69.32 ± 1.24 (-55.8 SE; 15/0; p=6.1e-05) | 0.064 / 0.00018 / 0.064 | 0.064 / 0.00037 | NOT supported (PBO leg within 2 SE of zero or positive; BOPE leg holds) |
| CRE32 | 2.56 % | 0.59 | pbo_v2_beta1 2.92 | 6.90 | -2.33 ± 0.70 (-3.3 SE; 14/1; p=0.00061) | -6.30 ± 1.10 (-5.7 SE; 14/1; p=0.00018) | 0.0012 / 0.00018 / 0.0012 | 0.0012 / 0.00055 | supported (both legs ≤ −2 SE) |
| CRE24 | 0.41 % | 1.45 | pbo_eubo 21.19 | 7.31 | -19.74 ± 1.87 (-10.6 SE; 15/0; p=6.1e-05) | -5.85 ± 0.31 (-19.1 SE; 15/0; p=6.1e-05) | 0.00018 / 0.00018 / 0.00018 | 0.00037 / 0.00037 | supported (both legs ≤ −2 SE) |

Against each PBO variant separately and at earlier checkpoints (ours − other):

| task | other | @20 | @40 | @60 |
| --- | --- | --- | --- | --- |
| CRE23 | pbo_v2_beta1 | -7.04 ± 1.68 (-4.2 SE; 13/2; p=0.0012) | -4.62 ± 0.88 (-5.2 SE; 14/1; p=0.00012) | -1.23 ± 0.48 (-2.6 SE; 14/1; p=0.00018) |
| CRE23 | pbo_eubo | -1.29 ± 0.56 (-2.3 SE; 11/4; p=0.048) | -0.66 ± 0.17 (-4.0 SE; 13/2; p=0.00061) | -0.63 ± 0.16 (-4.0 SE; 13/2; p=0.00061) |
| CRE23 | bope | -13.48 ± 1.39 (-9.7 SE; 15/0; p=6.1e-05) | -16.69 ± 1.35 (-12.3 SE; 15/0; p=6.1e-05) | -17.61 ± 1.77 (-9.9 SE; 15/0; p=6.1e-05) |
| CRE31 | pbo_v2_beta1 | +1.94 ± 2.23 (+0.9 SE; 6/9; p=0.42) | -1.72 ± 0.87 (-2.0 SE; 11/4; p=0.048) | -0.78 ± 0.61 (-1.3 SE; 13/2; p=0.064) |
| CRE31 | pbo_eubo | +9.00 ± 2.05 (+4.4 SE; 2/13; p=0.0012) | -3.14 ± 1.02 (-3.1 SE; 11/4; p=0.01) | -3.88 ± 0.83 (-4.7 SE; 14/1; p=0.00018) |
| CRE31 | bope | -52.17 ± 1.87 (-27.8 SE; 15/0; p=6.1e-05) | -67.76 ± 1.28 (-52.8 SE; 15/0; p=6.1e-05) | -69.32 ± 1.24 (-55.8 SE; 15/0; p=6.1e-05) |
| CRE32 | pbo_v2_beta1 | -11.51 ± 0.78 (-14.7 SE; 15/0; p=6.1e-05) | -3.74 ± 0.91 (-4.1 SE; 13/2; p=0.00031) | -2.33 ± 0.70 (-3.3 SE; 14/1; p=0.00061) |
| CRE32 | pbo_eubo | -6.80 ± 0.97 (-7.0 SE; 14/1; p=0.00012) | -6.01 ± 0.98 (-6.1 SE; 13/2; p=0.00031) | -3.71 ± 0.94 (-3.9 SE; 12/3; p=0.0015) |
| CRE32 | bope | -6.88 ± 1.02 (-6.8 SE; 13/2; p=0.00031) | -7.03 ± 1.22 (-5.8 SE; 14/1; p=0.00018) | -6.30 ± 1.10 (-5.7 SE; 14/1; p=0.00018) |
| CRE24 | pbo_v2_beta1 | -26.50 ± 0.96 (-27.6 SE; 15/0; p=6.1e-05) | -25.43 ± 0.72 (-35.1 SE; 15/0; p=6.1e-05) | -22.71 ± 0.48 (-47.1 SE; 15/0; p=6.1e-05) |
| CRE24 | pbo_eubo | -22.54 ± 1.60 (-14.1 SE; 15/0; p=6.1e-05) | -21.28 ± 1.99 (-10.7 SE; 15/0; p=6.1e-05) | -19.74 ± 1.87 (-10.6 SE; 15/0; p=6.1e-05) |
| CRE24 | bope | -6.62 ± 2.18 (-3.0 SE; 15/0; p=6.1e-05) | -5.99 ± 0.28 (-21.4 SE; 15/0; p=6.1e-05) | -5.85 ± 0.31 (-19.1 SE; 15/0; p=6.1e-05) |

## D. Regime prediction (gap ours − PBO against the feasible fraction)

| task | feasible | ours − better PBO @60 | ours − pbo_v2_beta1 @60 | ours − pbo_eubo @60 | ours − pbo_v2_beta1 @20 | ours − pbo_v2_beta1 @40 |
| --- | --- | --- | --- | --- | --- | --- |
| CRE23 | 64.28 % | -0.63 ± 0.16 (-4.0 SE; 13/2; p=0.00061) | -1.23 ± 0.48 (-2.6 SE; 14/1; p=0.00018) | -0.63 ± 0.16 (-4.0 SE; 13/2; p=0.00061) | -7.04 ± 1.68 (-4.2 SE; 13/2; p=0.0012) | -4.62 ± 0.88 (-5.2 SE; 14/1; p=0.00012) |
| CRE31 | 18.22 % | -0.78 ± 0.61 (-1.3 SE; 13/2; p=0.064) | -0.78 ± 0.61 (-1.3 SE; 13/2; p=0.064) | -3.88 ± 0.83 (-4.7 SE; 14/1; p=0.00018) | +1.94 ± 2.23 (+0.9 SE; 6/9; p=0.42) | -1.72 ± 0.87 (-2.0 SE; 11/4; p=0.048) |
| CRE32 | 2.56 % | -2.33 ± 0.70 (-3.3 SE; 14/1; p=0.00061) | -2.33 ± 0.70 (-3.3 SE; 14/1; p=0.00061) | -3.71 ± 0.94 (-3.9 SE; 12/3; p=0.0015) | -11.51 ± 0.78 (-14.7 SE; 15/0; p=6.1e-05) | -3.74 ± 0.91 (-4.1 SE; 13/2; p=0.00031) |
| CRE24 | 0.41 % | -19.74 ± 1.87 (-10.6 SE; 15/0; p=6.1e-05) | -22.71 ± 0.48 (-47.1 SE; 15/0; p=6.1e-05) | -19.74 ± 1.87 (-10.6 SE; 15/0; p=6.1e-05) | -26.50 ± 0.96 (-27.6 SE; 15/0; p=6.1e-05) | -25.43 ± 0.72 (-35.1 SE; 15/0; p=6.1e-05) |

## E. Attribution (paired, 15 seeds; first − second; negative = first better)

| task | ours − PBO+feasibility oracle | ours − sim+design (no outcome duels) | ours − nocon | ours − noverify | feas.-oracle PBO − pbo_v2 | sim+design − pbo_v2 | share of the pbo_v2→ours gap closed by the feasibility oracle | nocon − pbo_v2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CRE23 | +0.02 ± 0.10 (+0.2 SE; 7/8; p=0.98) | -0.07 ± 0.11 (-0.6 SE; 7/5; p=0.75) | -0.41 ± 0.14 (-2.9 SE; 13/2; p=0.0067) | -0.18 ± 0.09 (-1.9 SE; 9/6; p=0.17) | -1.25 ± 0.49 (-2.5 SE; 15/0; p=6.1e-05) | -1.16 ± 0.50 (-2.3 SE; 14/1; p=0.002) | 101 % (gap 1.23 s) | -0.82 ± 0.50 (-1.6 SE; 9/6; p=0.19) |
| CRE31 | +0.69 ± 0.49 (+1.4 SE; 4/11; p=0.015) | -0.37 ± 0.54 (-0.7 SE; 7/8; p=1) | -2.31 ± 0.94 (-2.4 SE; 13/2; p=0.015) | -0.00 ± 0.58 (-0.0 SE; 9/6; p=0.28) | -1.47 ± 0.24 (-6.0 SE; 15/0; p=6.1e-05) | -0.41 ± 0.84 (-0.5 SE; 13/2; p=0.083) | 189 % (gap 0.78 s) | +1.53 ± 0.72 (+2.1 SE; 5/10; p=0.026) |
| CRE32 | +0.17 ± 0.14 (+1.2 SE; 5/10; p=0.17) | -0.07 ± 0.17 (-0.4 SE; 7/6; p=0.75) | -1.48 ± 0.43 (-3.4 SE; 12/3; p=0.0054) | +0.11 ± 0.07 (+1.5 SE; 4/11; p=0.21) | -2.50 ± 0.72 (-3.5 SE; 14/1; p=0.00061) | -2.26 ± 0.76 (-3.0 SE; 11/4; p=0.01) | 107 % (gap 2.33 s) | -0.85 ± 0.93 (-0.9 SE; 6/9; p=0.68) |
| CRE24 | +0.10 ± 0.26 (+0.4 SE; 7/8; p=0.76) | +0.06 ± 0.15 (+0.4 SE; 3/5; p=0.67) | -22.20 ± 0.24 (-92.5 SE; 15/0; p=6.1e-05) | -0.50 ± 0.36 (-1.4 SE; 10/5; p=0.19) | -22.81 ± 0.54 (-42.3 SE; 15/0; p=6.1e-05) | -22.76 ± 0.47 (-48.5 SE; 15/0; p=6.1e-05) | 100 % (gap 22.71 s) | -0.50 ± 0.49 (-1.0 SE; 9/6; p=0.52) |

Same at 20 and 40 comparisons (ours − other):

| task | other | @20 | @40 |
| --- | --- | --- | --- |
| CRE23 | pbo_v2_beta1_feasoracle | -2.29 ± 1.14 (-2.0 SE; 11/4; p=0.048) | -0.35 ± 0.20 (-1.8 SE; 9/6; p=0.17) |
| CRE23 | sim_design_composite_v2_beta1 | -0.08 ± 0.63 (-0.1 SE; 8/4; p=0.48) | +0.05 ± 0.17 (+0.3 SE; 5/7; p=0.69) |
| CRE23 | ours_v2_beta1_nocon | -3.94 ± 1.33 (-3.0 SE; 12/3; p=0.0084) | -1.10 ± 0.44 (-2.5 SE; 12/3; p=0.0034) |
| CRE23 | ours_v2_beta1_noverify | -0.46 ± 0.87 (-0.5 SE; 9/5; p=0.47) | -0.20 ± 0.15 (-1.3 SE; 10/5; p=0.28) |
| CRE31 | pbo_v2_beta1_feasoracle | +7.66 ± 1.72 (+4.5 SE; 2/13; p=0.00061) | +1.98 ± 0.63 (+3.1 SE; 2/13; p=0.00061) |
| CRE31 | sim_design_composite_v2_beta1 | +8.76 ± 1.90 (+4.6 SE; 1/13; p=0.0015) | +0.58 ± 0.86 (+0.7 SE; 5/10; p=0.3) |
| CRE31 | ours_v2_beta1_nocon | -5.82 ± 2.54 (-2.3 SE; 11/4; p=0.064) | -3.23 ± 1.19 (-2.7 SE; 11/4; p=0.018) |
| CRE31 | ours_v2_beta1_noverify | -0.64 ± 2.58 (-0.2 SE; 9/6; p=0.64) | -1.09 ± 0.90 (-1.2 SE; 12/3; p=0.14) |
| CRE32 | pbo_v2_beta1_feasoracle | -0.09 ± 0.31 (-0.3 SE; 5/10; p=0.89) | +0.10 ± 0.18 (+0.5 SE; 7/8; p=0.52) |
| CRE32 | sim_design_composite_v2_beta1 | +0.64 ± 0.31 (+2.1 SE; 4/9; p=0.055) | -0.51 ± 0.45 (-1.1 SE; 7/6; p=0.6) |
| CRE32 | ours_v2_beta1_nocon | -10.46 ± 0.65 (-16.1 SE; 15/0; p=6.1e-05) | -3.66 ± 0.80 (-4.6 SE; 14/1; p=0.00043) |
| CRE32 | ours_v2_beta1_noverify | -0.44 ± 0.58 (-0.7 SE; 7/8; p=0.76) | +0.08 ± 0.10 (+0.8 SE; 6/9; p=0.6) |
| CRE24 | pbo_v2_beta1_feasoracle | +0.08 ± 0.68 (+0.1 SE; 7/8; p=0.93) | -0.27 ± 0.37 (-0.7 SE; 9/6; p=0.64) |
| CRE24 | sim_design_composite_v2_beta1 | -0.62 ± 0.54 (-1.2 SE; 3/2; p=0.35) | +0.08 ± 0.10 (+0.8 SE; 4/2; p=0.92) |
| CRE24 | ours_v2_beta1_nocon | -26.06 ± 0.61 (-42.6 SE; 15/0; p=6.1e-05) | -24.71 ± 0.79 (-31.1 SE; 15/0; p=6.1e-05) |
| CRE24 | ours_v2_beta1_noverify | -7.34 ± 2.39 (-3.1 SE; 13/2; p=0.0015) | -1.45 ± 0.33 (-4.4 SE; 13/2; p=0.0012) |

BOPE in detail (is its deficit the unmeasured part?). 'floor' = regret of the feasible maximiser of g∘h (what a method blind to a converges to).

| task | BOPE floor | BOPE regret@60 | BOPE infeasible@60 | BOPE feasible-regret@60 (n) | BOPE − floor | ours − BOPE | sim+design − BOPE | nocon − BOPE | feas.-oracle PBO (no outcome model) − BOPE: see paired.csv | ours outcome duels / 60 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CRE23 | 21.3 | 17.92 ± 1.77 (17.61) | 0.13 | 16.22 ± 1.47 (13) | -3.34 ± 1.77 | -17.61 ± 1.77 (-9.9 SE; 15/0; p=6.1e-05) | -17.54 ± 1.77 (-9.9 SE; 15/0; p=6.1e-05) | -17.20 ± 1.82 (-9.5 SE; 15/0; p=6.1e-05) | | 1.5 |
| CRE31 | 71.8 | 70.01 ± 1.00 (68.14) | 0.40 | 67.27 ± 0.40 (9) | -1.83 ± 1.00 | -69.32 ± 1.24 (-55.8 SE; 15/0; p=6.1e-05) | -68.95 ± 1.44 (-47.8 SE; 15/0; p=6.1e-05) | -67.01 ± 1.16 (-57.6 SE; 15/0; p=6.1e-05) | | 6.6 |
| CRE32 | 6.1 | 6.90 ± 1.06 (7.28) | 0.00 | 6.90 ± 1.06 (15) | 0.78 ± 1.06 | -6.30 ± 1.10 (-5.7 SE; 14/1; p=0.00018) | -6.23 ± 1.00 (-6.2 SE; 15/0; p=6.1e-05) | -4.83 ± 0.99 (-4.9 SE; 13/2; p=0.00043) | | 2.6 |
| CRE24 | 6.8 | 7.31 ± 0.22 (7.53) | 0.00 | 7.31 ± 0.22 (15) | 0.50 ± 0.22 | -5.85 ± 0.31 (-19.1 SE; 15/0; p=6.1e-05) | -5.91 ± 0.30 (-19.9 SE; 15/0; p=6.1e-05) | +16.35 ± 0.24 (+67.2 SE; 0/15; p=6.1e-05) | | 2.3 |

Recommendations at 60 comparisons that sit on the cube boundary (coordinates within 1e-3 of 0 or 1) and exact hits (regret < 0.05 s):

| task | optimum coords on boundary | method | mean # boundary coords of x_rec | runs with regret < 0.05 s | runs with regret < 1 s |
| --- | --- | --- | --- | --- | --- |
| CRE23 | 0 of 4 | ours_v2_beta1 | 0.0 | 0/15 | 15/15 |
| CRE23 | 0 of 4 | sim_design_composite_v2_beta1 | 0.0 | 1/15 | 14/15 |
| CRE23 | 0 of 4 | ours_v2_beta1_noverify | 0.0 | 1/15 | 12/15 |
| CRE23 | 0 of 4 | ours_v2_beta1_nocon | 0.0 | 0/15 | 13/15 |
| CRE23 | 0 of 4 | bope | 1.2 | 0/15 | 0/15 |
| CRE23 | 0 of 4 | pbo_v2_beta1 | 0.1 | 0/15 | 9/15 |
| CRE23 | 0 of 4 | pbo_eubo | 0.0 | 0/15 | 9/15 |
| CRE23 | 0 of 4 | pbo_v2_beta1_feasoracle | 0.0 | 2/15 | 15/15 |
| CRE23 | 0 of 4 | oracle | 0.0 | 15/15 | 15/15 |
| CRE31 | 6 of 7 | ours_v2_beta1 | 5.7 | 11/15 | 13/15 |
| CRE31 | 6 of 7 | sim_design_composite_v2_beta1 | 5.7 | 13/15 | 13/15 |
| CRE31 | 6 of 7 | ours_v2_beta1_noverify | 5.9 | 9/15 | 13/15 |
| CRE31 | 6 of 7 | ours_v2_beta1_nocon | 5.7 | 0/15 | 1/15 |
| CRE31 | 6 of 7 | bope | 4.7 | 0/15 | 0/15 |
| CRE31 | 6 of 7 | pbo_v2_beta1 | 6.0 | 0/15 | 6/15 |
| CRE31 | 6 of 7 | pbo_eubo | 6.2 | 0/15 | 0/15 |
| CRE31 | 6 of 7 | pbo_v2_beta1_feasoracle | 6.0 | 15/15 | 15/15 |
| CRE31 | 6 of 7 | oracle | 6.0 | 15/15 | 15/15 |
| CRE32 | 2 of 6 | ours_v2_beta1 | 1.7 | 0/15 | 12/15 |
| CRE32 | 2 of 6 | sim_design_composite_v2_beta1 | 1.7 | 0/15 | 12/15 |
| CRE32 | 2 of 6 | ours_v2_beta1_noverify | 1.3 | 0/15 | 15/15 |
| CRE32 | 2 of 6 | ours_v2_beta1_nocon | 1.9 | 0/15 | 4/15 |
| CRE32 | 2 of 6 | bope | 2.1 | 0/15 | 2/15 |
| CRE32 | 2 of 6 | pbo_v2_beta1 | 1.7 | 0/15 | 6/15 |
| CRE32 | 2 of 6 | pbo_eubo | 2.5 | 0/15 | 3/15 |
| CRE32 | 2 of 6 | pbo_v2_beta1_feasoracle | 1.6 | 1/15 | 14/15 |
| CRE32 | 2 of 6 | oracle | 2.0 | 14/15 | 15/15 |
| CRE24 | 3 of 7 | ours_v2_beta1 | 1.7 | 0/15 | 5/15 |
| CRE24 | 3 of 7 | sim_design_composite_v2_beta1 | 1.7 | 0/15 | 8/15 |
| CRE24 | 3 of 7 | ours_v2_beta1_noverify | 2.3 | 0/15 | 4/15 |
| CRE24 | 3 of 7 | ours_v2_beta1_nocon | 2.2 | 0/15 | 0/15 |
| CRE24 | 3 of 7 | bope | 4.3 | 0/15 | 0/15 |
| CRE24 | 3 of 7 | pbo_v2_beta1 | 1.8 | 0/15 | 0/15 |
| CRE24 | 3 of 7 | pbo_eubo | 2.8 | 0/15 | 0/15 |
| CRE24 | 3 of 7 | pbo_v2_beta1_feasoracle | 2.2 | 0/15 | 5/15 |
| CRE24 | 3 of 7 | oracle | 2.6 | 1/15 | 15/15 |

## F. Sensitivity to the human model

Regret under the run's own penalty step ('own Δ') and under the main setting's step ('Δ₅', common yardstick; identical for feasible recommendations). Differences between settings are unpaired (different task keys): difference of means ± SE of the difference (Welch).

| task | method | setting | Δ / s | regret@60 own Δ | regret@60 Δ₅ | median (Δ₅) | regret@20 Δ₅ | regret@40 Δ₅ | inf@20 / @40 / @60 | feasible-regret@60 (n) | design duels w. infeasible | setting − main, regret@60 Δ₅ (Welch) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CRE23 | pbo_v2_beta1 | main | 5.0 | 1.53 ± 0.49 | 1.53 ± 0.49 | 0.73 | 9.71 ± 1.25 | 5.12 ± 0.86 | 0.20 / 0.00 / 0.00 | 1.53 ± 0.49 (15) | 0.35 |  |
| CRE23 | pbo_v2_beta1 | margin20 | 20.0 | 2.85 ± 0.74 | 2.85 ± 0.74 | 1.66 | 10.80 ± 0.99 | 6.77 ± 0.66 | 0.00 / 0.00 / 0.00 | 2.85 ± 0.74 (15) | 0.22 | +1.32 ± 0.88 |
| CRE23 | pbo_v2_beta1 | uonly | 5.0 | 2.61 ± 0.74 | 2.61 ± 0.74 | 0.63 | 13.97 ± 1.96 | 5.62 ± 1.21 | 0.80 / 0.53 / 0.40 | 0.39 ± 0.13 (9) | 0.76 | +1.07 ± 0.89 |
| CRE23 | pbo_eubo | main | 5.0 | 0.94 ± 0.16 | 0.94 ± 0.16 | 0.85 | 3.96 ± 0.74 | 1.16 ± 0.19 | 0.07 / 0.00 / 0.00 | 0.94 ± 0.16 (15) | 0.21 |  |
| CRE23 | pbo_eubo | margin20 | 20.0 | 1.23 ± 0.20 | 1.23 ± 0.20 | 0.98 | 5.25 ± 0.76 | 1.52 ± 0.19 | 0.00 / 0.00 / 0.00 | 1.23 ± 0.20 (15) | 0.14 | +0.29 ± 0.26 |
| CRE23 | pbo_eubo | uonly | 5.0 | 3.70 ± 0.79 | 3.70 ± 0.79 | 5.42 | 4.39 ± 0.91 | 4.23 ± 0.85 | 0.40 / 0.53 / 0.53 | 0.65 ± 0.33 (7) | 0.70 | +2.76 ± 0.81 |
| CRE23 | ours_v2_beta1 | main | 5.0 | 0.30 ± 0.06 | 0.30 ± 0.06 | 0.21 | 2.67 ± 0.77 | 0.50 ± 0.10 | 0.00 / 0.00 / 0.00 | 0.30 ± 0.06 (15) | 0.00 |  |
| CRE23 | ours_v2_beta1 | margin20 | 20.0 | 0.30 ± 0.06 | 0.30 ± 0.06 | 0.21 | 2.67 ± 0.77 | 0.50 ± 0.10 | 0.00 / 0.00 / 0.00 | 0.30 ± 0.06 (15) | 0.00 | +0.00 ± 0.08 |
| CRE31 | pbo_v2_beta1 | main | 5.9 | 1.47 ± 0.24 | 1.47 ± 0.24 | 1.15 | 15.40 ± 1.66 | 3.97 ± 0.40 | 0.20 / 0.00 / 0.00 | 1.47 ± 0.24 (15) | 0.45 |  |
| CRE31 | pbo_v2_beta1 | margin20 | 20.9 | 1.44 ± 0.14 | 1.44 ± 0.14 | 1.34 | 20.22 ± 1.59 | 2.86 ± 0.27 | 0.00 / 0.00 / 0.00 | 1.44 ± 0.14 (15) | 0.38 | -0.04 ± 0.28 |
| CRE31 | pbo_v2_beta1 | uonly | 5.9 | 6.35 ± 0.00 | 6.35 ± 0.00 | 6.35 | 14.54 ± 1.85 | 5.72 ± 0.75 | 0.33 / 0.60 / 1.00 | – (0) | 0.82 | +4.88 ± 0.24 |
| CRE31 | pbo_eubo | main | 5.9 | 4.58 ± 0.76 | 4.58 ± 0.76 | 4.26 | 8.35 ± 1.61 | 5.39 ± 0.80 | 0.13 / 0.07 / 0.07 | 4.06 ± 0.60 (14) | 0.69 |  |
| CRE31 | pbo_eubo | margin20 | 20.9 | 4.69 ± 0.61 | 4.69 ± 0.61 | 4.26 | 7.72 ± 1.06 | 4.93 ± 0.65 | 0.00 / 0.00 / 0.00 | 4.69 ± 0.61 (15) | 0.61 | +0.11 ± 0.98 |
| CRE31 | pbo_eubo | uonly | 5.9 | 6.41 ± 0.57 | 6.41 ± 0.57 | 6.35 | 11.08 ± 1.57 | 6.75 ± 0.62 | 0.87 / 0.73 / 0.87 | 2.29 ± 1.96 (2) | 0.94 | +1.83 ± 0.95 |
| CRE31 | ours_v2_beta1 | main | 5.9 | 0.69 ± 0.49 | 0.69 ± 0.49 | 0.00 | 17.35 ± 1.71 | 2.25 ± 0.63 | 0.00 / 0.00 / 0.00 | 0.69 ± 0.49 (15) | 0.01 |  |
| CRE31 | ours_v2_beta1 | margin20 | 20.9 | 0.69 ± 0.49 | 0.69 ± 0.49 | 0.00 | 17.35 ± 1.71 | 2.25 ± 0.63 | 0.00 / 0.00 / 0.00 | 0.69 ± 0.49 (15) | 0.01 | +0.00 ± 0.70 |
| CRE32 | pbo_v2_beta1 | main | 5.1 | 2.92 ± 0.70 | 2.92 ± 0.70 | 1.95 | 13.41 ± 0.81 | 4.47 ± 0.98 | 1.00 / 0.33 / 0.13 | 2.30 ± 0.65 (13) | 0.90 |  |
| CRE32 | pbo_v2_beta1 | margin20 | 20.1 | 2.54 ± 0.40 | 2.54 ± 0.40 | 2.30 | 12.73 ± 0.38 | 4.20 ± 0.46 | 1.00 / 0.07 / 0.00 | 2.54 ± 0.40 (15) | 0.76 | -0.38 ± 0.81 |
| CRE32 | pbo_v2_beta1 | uonly | 5.1 | 5.13 ± 0.76 | 5.13 ± 0.76 | 6.03 | 11.51 ± 0.90 | 7.68 ± 0.79 | 0.87 / 0.80 / 0.73 | 0.66 ± 0.22 (4) | 1.00 | +2.21 ± 1.03 |
| CRE32 | pbo_eubo | main | 5.1 | 4.30 ± 0.91 | 4.30 ± 0.91 | 3.08 | 8.69 ± 0.97 | 6.74 ± 0.89 | 0.73 / 0.60 / 0.33 | 2.10 ± 0.50 (10) | 0.88 |  |
| CRE32 | pbo_eubo | margin20 | 20.1 | 3.48 ± 0.66 | 3.48 ± 0.66 | 3.46 | 8.24 ± 1.19 | 5.24 ± 1.22 | 0.53 / 0.13 / 0.00 | 3.48 ± 0.66 (15) | 0.82 | -0.82 ± 1.12 |
| CRE32 | pbo_eubo | uonly | 5.1 | 7.87 ± 0.68 | 7.87 ± 0.68 | 7.85 | 10.32 ± 0.84 | 8.62 ± 0.70 | 0.87 / 0.93 / 0.93 | 1.99 ± nan (1) | 0.99 | +3.57 ± 1.13 |
| CRE32 | ours_v2_beta1 | main | 5.1 | 0.59 ± 0.11 | 0.59 ± 0.11 | 0.47 | 1.90 ± 0.24 | 0.73 ± 0.14 | 0.00 / 0.00 / 0.00 | 0.59 ± 0.11 (15) | 0.00 |  |
| CRE32 | ours_v2_beta1 | margin20 | 20.1 | 0.59 ± 0.11 | 0.59 ± 0.11 | 0.47 | 1.90 ± 0.24 | 0.73 ± 0.14 | 0.00 / 0.00 / 0.00 | 0.59 ± 0.11 (15) | 0.00 | +0.00 ± 0.15 |
| CRE24 | pbo_v2_beta1 | main | 34.0 | 24.16 ± 0.47 | 24.16 ± 0.47 | 23.55 | 30.15 ± 0.89 | 26.89 ± 0.71 | 1.00 / 1.00 / 1.00 | – (0) | 1.00 |  |
| CRE24 | pbo_v2_beta1 | margin20 | 49.1 | 36.70 ± 4.33 | 20.54 ± 1.75 | 23.73 | 30.46 ± 1.15 | 26.01 ± 1.64 | 1.00 / 0.87 / 0.73 | 9.89 ± 1.24 (4) | 0.94 | -3.62 ± 1.82 |
| CRE24 | pbo_v2_beta1 | uonly | 34.1 | 25.16 ± 0.43 | 25.08 ± 0.43 | 24.69 | 33.87 ± 0.74 | 27.08 ± 0.49 | 1.00 / 1.00 / 1.00 | – (0) | 1.00 | +0.93 ± 0.64 |
| CRE24 | pbo_eubo | main | 34.0 | 21.19 ± 1.78 | 21.19 ± 1.78 | 24.31 | 26.20 ± 1.64 | 22.74 ± 1.94 | 0.87 / 0.80 / 0.80 | 8.27 ± 2.24 (3) | 0.97 |  |
| CRE24 | pbo_eubo | margin20 | 49.1 | 31.64 ± 4.74 | 19.92 ± 2.37 | 24.46 | 24.89 ± 2.45 | 19.89 ± 2.25 | 0.67 / 0.53 / 0.53 | 14.30 ± 4.26 (7) | 0.94 | -1.28 ± 2.96 |
| CRE24 | pbo_eubo | uonly | 34.1 | 26.00 ± 0.37 | 25.92 ± 0.37 | 25.70 | 29.70 ± 1.00 | 26.43 ± 0.54 | 1.00 / 1.00 / 1.00 | – (0) | 1.00 | +4.73 ± 1.82 |
| CRE24 | ours_v2_beta1 | main | 34.0 | 1.45 ± 0.20 | 1.45 ± 0.20 | 1.41 | 3.66 ± 0.24 | 1.46 ± 0.17 | 0.00 / 0.00 / 0.00 | 1.45 ± 0.20 (15) | 0.01 |  |
| CRE24 | ours_v2_beta1 | margin20 | 49.1 | 1.45 ± 0.20 | 1.45 ± 0.20 | 1.41 | 3.66 ± 0.24 | 1.46 ± 0.17 | 0.00 / 0.00 / 0.00 | 1.45 ± 0.20 (15) | 0.01 | +0.00 ± 0.29 |

H1's PBO leg re-applied inside the margin-20 setting (ours, pbo_v2, pbo_eubo all run there; paired on seeds; regret under own Δ₂₀ and under Δ₅):

| task | better PBO (by mean, own Δ) | ours − better PBO, own Δ₂₀ | ours − better PBO, Δ₅ yardstick | ours − pbo_v2 (Δ₅) | ours − pbo_eubo (Δ₅) |
| --- | --- | --- | --- | --- | --- |
| CRE23 | pbo_eubo | -0.92 ± 0.22 (-4.3 SE; 13/2; p=0.0015) | -0.92 ± 0.22 (-4.3 SE; 13/2; p=0.0015) | -2.55 ± 0.76 (-3.3 SE; 13/2; p=0.00031) | -0.92 ± 0.22 (-4.3 SE; 13/2; p=0.0015) |
| CRE31 | pbo_v2_beta1 | -0.74 ± 0.55 (-1.4 SE; 13/2; p=0.041) | -0.74 ± 0.55 (-1.4 SE; 13/2; p=0.041) | -0.74 ± 0.55 (-1.4 SE; 13/2; p=0.041) | -3.99 ± 0.73 (-5.5 SE; 14/1; p=0.0012) |
| CRE32 | pbo_v2_beta1 | -1.94 ± 0.35 (-5.6 SE; 15/0; p=6.1e-05) | -1.94 ± 0.35 (-5.6 SE; 15/0; p=6.1e-05) | -1.94 ± 0.35 (-5.6 SE; 15/0; p=6.1e-05) | -2.89 ± 0.69 (-4.2 SE; 13/2; p=0.00085) |
| CRE24 | pbo_eubo | -30.19 ± 4.89 (-6.2 SE; 15/0; p=6.1e-05) | -18.46 ± 2.50 (-7.4 SE; 15/0; p=6.1e-05) | -19.08 ± 1.79 (-10.7 SE; 15/0; p=6.1e-05) | -18.46 ± 2.50 (-7.4 SE; 15/0; p=6.1e-05) |

U-only human: PBO (uonly) against ours (main setting), unpaired difference of means at 60 (ours − PBO; Welch SE), and against PBO in the main setting:

| task | method | ours(main) − PBO(U-only) | PBO(U-only) − PBO(main) |
| --- | --- | --- | --- |
| CRE23 | pbo_v2_beta1 | -2.31 ± 0.74 | +1.07 ± 0.89 |
| CRE23 | pbo_eubo | -3.40 ± 0.79 | +2.76 ± 0.81 |
| CRE31 | pbo_v2_beta1 | -5.65 ± 0.49 | +4.88 ± 0.24 |
| CRE31 | pbo_eubo | -5.72 ± 0.76 | +1.83 ± 0.95 |
| CRE32 | pbo_v2_beta1 | -4.54 ± 0.76 | +2.21 ± 1.03 |
| CRE32 | pbo_eubo | -7.28 ± 0.68 | +3.57 ± 1.13 |
| CRE24 | pbo_v2_beta1 | -23.71 ± 0.47 | +1.00 ± 0.64 |
| CRE24 | pbo_eubo | -24.55 ± 0.43 | +4.81 ± 1.82 |
