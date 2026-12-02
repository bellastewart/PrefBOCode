# 25 — Why does ours beat matched preference-only BO on lifted RE33 at d = 20–50? (2026-11-30)

Diagnostic investigation, built on notes/22 (adversarial review) and not repeating it. Everything is recomputed from the
raw run logs with my own scripts (`diag_RE33/scripts/d0…d10`, tables in `diag_RE33/tables/`, figure
`diag_RE33/figs/fig1_gh_gain_index.png`). New runs: 40 (20 per test task), from a private copy of snapshot
`v2_584c521` (`diag_RE33/code/`, unmodified), about 40 CPU-minutes. Units: noise scales s. "g∘h part" and "a part" are
the two summands of the regret, g∘h(x*) − g∘h(x̂) and a(x*) − a(x̂). "PBO" = `pbo_v2_beta1`, "ours" = `ours_v2_beta1`.
"Measured" = computed by me from logs or runs; "inferred" is flagged.

## Answer in brief

**RE33 is not special.** The ours − PBO gain on lifted tasks is one effect, located entirely in the simulated-outcome
part g∘h, and its size is set by how few comparisons there are per design variable (n/d), not by the problem:
−1.1 to −2.1 s at n/d ≤ 3 on RE33 and RE37 alike, fading to zero by n/d ≈ 10. With 60 comparisons PBO learns almost
nothing about the d − d_a outcome-only variables; ours gets part of it from the outcome model. RE33 d = 50 "won" in E2
because its seed-to-seed spread was small (SE 0.21 s against 0.83 s on RE37), not because its effect was larger:
over the five ours-arms with d ≥ 20 the mean gap is −1.54 s on RE33 and −1.26 s on RE37. It is not an artefact of the
PBO implementation. It is, however, a modest use of the simulator: on RE33 ours ends exactly where "pick the best of
the 2(d+1) initial random simulated designs" would end in g∘h, and BOPE is 3–5 s better on that part.

## 1. What is established (measured)

**1.1 The gain is in g∘h and is the same on RE33 and RE37** (confirms notes/22 points 1–2; `t2`, `t3`, `d9_extra.py`).
Ours − PBO at 60 comparisons, 10 seeds per cell, mean ± SE (seeds with ours better):

| cell | total | g∘h part | a part |
| --- | --- | --- | --- |
| RE33 d = 20, default sims | −0.90 ± 0.53 (7) | −0.84 ± 0.45 (8) | −0.06 ± 0.28 |
| RE33 d = 20, 200 / 600 sims | −2.29 ± 0.34 (10) / −1.23 ± 0.69 (9) | −1.98 ± 0.34 (10) / −1.76 ± 0.29 (10) | −0.31 ± 0.15 / +0.53 ± 0.70 |
| RE33 d = 50, default / 500 sims | −1.53 ± 0.21 (10) / −1.74 ± 0.46 (8) | −1.30 ± 0.29 (9) / −2.07 ± 0.40 (9) | −0.23 ± 0.29 / +0.34 ± 0.55 |
| RE37 d = 20, default | −1.11 ± 0.63 (8) | −1.81 ± 0.56 (8) | +0.70 ± 0.49 |
| RE37 d = 20, 200 / 600 sims | −1.52 ± 0.60 (8) / −1.52 ± 0.76 (7) | −1.64 ± 0.47 (8) / −1.58 ± 0.57 (8) | +0.12 ± 0.33 / +0.06 ± 0.34 |
| RE37 d = 50, default / 500 sims | −0.79 ± 0.83 (5) / −1.35 ± 0.50 (8) | −1.76 ± 0.61 (9) / −2.08 ± 0.51 (9) | +0.97 ± 0.36 / +0.73 ± 0.72 |

(The large-simulation arms share the PBO runs with the default arm, so the rows are not independent.) The g∘h gain is
−0.8 to −2.1 s on both problems. E5 (same RE37 task, other random streams, and four other RE37 arms) repeats it:
g∘h part at d = 50, 60 comparisons −1.11, −1.28, −1.38, −1.47 s; at d = 20: −2.48, −0.87, −0.64, −1.44 s.

**1.2 One index: comparisons per design variable** (`t7_index_all_cells.csv`, figure left). Over every lifted cell and
checkpoint (RE33 9, RE37 77; same runs at several n, so not independent):

| n/d | RE33 g∘h gain | RE37 g∘h gain (cells) |
| --- | --- | --- |
| ≤ 1.5 | −1.63 (4 cells: −1.30 … −1.94) | −1.46 (21) |
| 2–3 | −0.66 (3) | −1.41 (26) |
| 4–5 | +0.57 (1) | −0.62 (11) |
| 6–7.5 | −0.37 (1) | −0.41 (10) |
| ≥ 10 | – | −0.10 (9) |

Spearman correlation of the gain with n/d: 0.82 on RE33, 0.68 on RE37; pooled fit gain ≈ −1.45 + 0.47 ln(n/d) s.
Native-dimension tasks (d = 3–7, 60–100 comparisons, n/d ≥ 9) sit at the zero end, which is why ours "merely ties"
there. The index says nothing about the problem: at equal n/d RE33 and RE37 lie on the same curve. In relative terms
RE33 is the *less* favourable problem: ours removes about 20 % of PBO's g∘h regret on RE33 at every d (6.35 → 5.05,
3.96 → 3.12, 1.60 → 1.23 s) against 40–75 % on RE37 (4.42 → 2.66, 2.39 → 0.57).

**1.3 What PBO fails at, and what ours does** (`t5`, `t2`). On RE33 d = 50 PBO's g∘h part moves from 7.3 s at 5
comparisons to 6.35 s at 60 (cube centre: 7.1 s): it learns the four a-coordinates (a part 1.0 s) and essentially
nothing about the 46 outcome-only variables. That is the failure the theory names (the measured part is
d-dimensional for a method without a simulator), not some other failure. Ours' a-coordinates are no better placed
(RMS error 0.12 vs 0.14). Fraction of the way from the centre to the optimum in the outcome-only coordinates at
d = 50: PBO 0.06, ours 0.18 (RE33); 0.11 vs 0.28 (RE37). Neither is near.

**1.4 The a part** (the coordinator's question (a); `t3`, `t4`, `t5`).
- Ours starts 3–6 s worse than PBO on the a part on *both* problems (5–10 comparisons: its first recommendations
  follow the outcomes and ignore a; RE33 d = 50: 6.3 vs 1.8 s at 5; RE37: 4.8 vs 1.7 s). At 20 comparisons the penalty
  is still +1.7 to +1.9 s on RE33 and +1.0 to +1.6 s on RE37. On RE33 it is gone at 40; on RE37 with d_a = 4 it is
  +0.3 to +1.0 s at 60 in six default-simulation cells (E2 and E5, d ≥ 20, λ = 1 and 2: +0.70, +0.97, +0.66, +0.34,
  +0.29, +0.94) and about zero at 150 (−0.01, +0.44, −0.13, +0.31).
- **It is weaker evidence than notes/22 suggests.** In the large-simulation arms the contrast between the problems
  disappears (RE33 −0.31, +0.53, +0.34; RE37 +0.12, +0.06, +0.73). No single cell separates the two problems at 2 SE
  except d = 50 default (difference 1.2 ± 0.46 s). My reading: a transient start-up cost of about +0.5 s at 60
  comparisons whenever a is hard (d_a = 4), present on both problems, somewhat slower to clear on RE37.
- It does not exist where a is easy: d_a = 1, 2 (E5) and the later sweep (d_a = 3, λ = 3.1–4.3) have a parts of
  0.03–0.3 s for every method and differences of −0.08 to +0.22 s.
- Measured correlates on RE37 (d ≥ 20, 60 comparisons), none shown to be the cause: the joint model's a-component is
  weaker than on RE33 (regression slope of fitted a on true a 0.11–0.12 vs 0.23–0.36; correlation 0.36–0.45 vs
  0.60–0.72; fitted ρ 0.8–1.5 vs 2.0), and ours' third a-coordinate is biased by −0.10 to −0.13 toward the bound that
  g∘h pulls it to (PBO: −0.07 to +0.01), worth about 0.25 s. Not the cause: number of outcome duels (the
  sim+design variant, which asks none, shows +0.65, +0.62, +0.58 s in three of six cells), composition of the design
  duels (pair distances in a- and other coordinates, share of a-dominated pairs, label error all equal across methods),
  a per-seed trade-off between the two parts (Spearman −0.07, 60 seed-cells). **Root cause not isolated.**
- **It does not explain the null of the later sweep.** In `suite_lift` the a parts are equal (0.18–0.37 s, differences
  −0.08 to +0.16). The sweep is null because the g∘h gain itself is small there: d ≤ 20 with budget 100 is n/d = 5–10
  (RE37: −0.41 ± 0.40 at d = 20, +0.11 ± 0.18 at d = 10, on the curve of 1.2), and on RE41 it is absent
  (+0.31 ± 0.53, 0.00 ± 0.46).

## 2. Alternatives

- **H-a task properties** (`t1_task_properties.csv`). Lifted RE33 passes the screening rule at every d (BOPE floor
  17.9, 19.5, 20.5 s; best corner 6.8, 5.9, 5.1 s; sd(U)/s 3.6); cube centre 6.7, 8.2, 9.3 s. RE33 does differ in
  structure: all outcome-only variables of its optimum are on bounds (RE37: 48–50 %), g∘h is almost linear in x
  (R² 0.76, 0.89, 0.96 at d = 10, 20, 50; RE37 0.50, 0.58, 0.74), and pushing each outcome-only variable to the bound
  the gradient at the centre points to recovers 4.7 of 7.5 s (RE37 1.1 of 5.4; RE41 makes it worse). So RE33 *should*
  be the easy case for a method with an outcome model. **It is not exploited:** 9 % of ours' recommended coordinates
  are on a bound at d = 50 and its g∘h gain is no larger than on RE37. Share of sd(U) due to g∘h is the same on both
  problems (sd 0.99 vs 1.17 s at d = 50) and predicts nothing. Ruled out as the explanation.
- **H-b** see 1.3. PBO fails at the d-dimensional measured part.
- **H-c PBO artefact: ruled out as far as the logs go** (`t6_pathology_checks.csv`). PBO on lifted RE33, 30 runs: no
  frozen recommendation, no self-duel, closest pair 0.15, no lengthscale at a bound (range 0.15–3.5, median 2.5 at
  d = 50, the same as ours' design kernel 2.4), all 120 fits "ok", label error 0.15–0.17 as for ours, recommendation on
  a bound in 6 % of coordinates (ours 9 %). Against the independent baseline `pbo_eubo` the gap is the same: RE33
  −1.33 ± 0.70 (d = 20), −1.21 ± 0.51 (d = 50); RE37 −1.52 ± 0.55, −1.24 ± 0.86. **Not tested: β.** No lifted run with
  another β exists for either method; the node job below includes β ∈ {0.5, 1, 2} for both.
- **H-d ours-side shortcut: partly real** (`t6_shortcut_checks.csv`, figure right). Ours never recommends a simulated
  design (nearest one is 0.1–0.25 RMS away) and almost all simulations are the initial Sobol set (0.3–2 adaptive ones
  at d ≥ 20). But on RE33 its final g∘h part equals that of the g∘h-best design among the initial simulations:
  5.05 vs 4.96 s (d = 50), 3.12 vs 3.44 (d = 20), 1.23 vs 1.82 (d = 10); best of the same number of uniform random
  designs: 5.07, 3.49, 1.83. PBO is worse than that level at d ≥ 20 (6.35, 3.96). So on RE33 the whole advantage is
  what a random search over the 2(d+1) simulations would give if g were known; ours has to learn g from duels to get
  it, which is legitimate, but it adds nothing beyond it. On RE37 ours is 1.1–2.4 s better than that level. Outcome
  normalisation ranges come from a Sobol sample of the true simulator (already measured as immaterial in notes/15).
- **H-e simulations / exact h.** Exact h or 5–10× more initial simulations enlarge the g∘h gain on RE33 from −0.84 to
  −1.76 … −1.98 (d = 20) and from −1.30 to −1.78 … −2.07 (d = 50); on RE37 they do not (−1.81 → −1.39 … −1.64;
  −1.76 → −1.93 … −2.08). Consistent with H-d: on RE33 the level reached is tied to the quality of the simulated set.
- **H-f chance / selection.** "One of two problems" is a statement about standard errors. Native breadth
  (`cross_task.csv`): RE33 is on the favourable side but unremarkable (ours − PBO −0.58, −0.94, −0.27, −0.16 s at
  20, 40, 60, 100; AUC −0.45, second of eight after RE61 −0.55; mean over problems −0.05).

## 3. Prediction and test

Written before the runs (`diag_RE33/PREDICTION_preregistered.md`): E2 design (bump on coordinates 0–3, λ = 1, d = 50,
budget 60, 10 seeds) on RE34, never lifted before, and RE41, lifted before only at d ≤ 20 with no gain. Predicted
g∘h-part difference −0.6 to −2.2 s on both (point −1.4), ≥ 7 of 10 seeds; falsified above −0.4 s; a part −0.3 to +1.0.

| task (d = 50, 60 comparisons) | total | g∘h part | a part | verdict |
| --- | --- | --- | --- | --- |
| RE34 | −2.80 ± 0.49 (9/10, Wilcoxon p = 0.004) | **−3.21 ± 0.40 (10/10, p = 0.002)** | +0.41 ± 0.28 | sign and consistency as predicted; **larger than my band** |
| RE41 | −0.88 ± 0.31 (8/10, p = 0.027) | **−0.92 ± 0.34 (8/10, p = 0.037)** | +0.04 ± 0.23 | inside the band; the d ≤ 20 null on RE41 is an n/d effect plus a small problem effect, not an exception |

Regret levels: RE34 ours 6.47, PBO 9.26 (best corner 4.33, BOPE floor 8.41); RE41 ours 6.11, PBO 7.00 (best corner
3.28, floor 2.65 — this RE41 task fails the ≥ 3 s floor rule and both methods are worse than the best corner).
Trajectories repeat the pattern: a-part penalty at 20 comparisons (+2.65 ± 0.77, +0.84 ± 0.21), gone by 40–60.
**So the gain appears on all four problems at n/d = 1.2 (RE33 −1.30, RE37 −1.1 to −1.8, RE34 −3.2, RE41 −0.9): the
index predicts its presence; its size varies about threefold by problem and I have no validated predictor of that**
(PBO's remaining g∘h regret orders them roughly: 8.4, 6.4, 6.0, 4.4–5.3 s).

## 4. If ours matched BOPE on g∘h and PBO on a

Hypothetical regret = max(BOPE's g∘h part, 0) + PBO's a part (BOPE's g∘h part is negative where it overshoots the
optimum's outcome value by ignoring a; clipping at 0 is the conservative reading). Gap to PBO = −(PBO's g∘h part).

| task, comparisons | actual ours − PBO | hypothetical | hypothetical regret (PBO's) |
| --- | --- | --- | --- |
| RE33 d = 10 / 20 / 50, 60 | −0.46 / −0.90 / −1.53 | −1.60 / −3.96 / −6.35 | 0.90 / 0.96 / 1.04 (2.50 / 4.92 / 7.38) |
| RE37 d_a = 4, λ = 1, d = 10 / 20 / 50, 60 | −0.20 / −1.11 / −0.79 | −0.41 / −2.39 / −4.38 | 0.99 / 0.99 / 1.05 (1.40 / 3.38 / 5.44) |
| RE37 d = 50, 60: d_a = 1 / d_a = 2 / d_a = 4, λ = 2 | −1.06 / −1.41 / −0.53 | −4.36 / −4.39 / −5.32 | 0.33 / 0.43 / 0.80 |
| RE37 d = 50, 150: d_a = 1 / 2 / 4 (λ = 1) / 4 (λ = 2) | −0.86 / −0.50 / −1.54 / −1.43 | −3.67 / −3.25 / −3.89 / −4.63 | 0.35 / 0.39 / 0.57 / 0.30 |
| sweep RE37 d = 10 / 20, 100 | +0.11 / −0.44 | −0.59 / −1.81 | 0.19 / 0.26 |
| sweep RE41 d = 10 / 20, 100 | +0.09 / +0.39 | −1.31 / −3.74 | 0.15 / 0.34 |

Ours currently realises a fifth to a third of this. The hypothetical regret would be about 1 s or less at every d,
i.e. roughly flat in d, which is what the paper's dimension claim needs and what the present method does not deliver.

## 5. Implications for the dimension claim

1. Do not present RE33 as the problem where the claim holds. State one effect across lifted problems: with few
   comparisons per design variable (n/d ≤ 3) ours' regret is lower than matched preference-only BO's by about
   1–3 s, entirely in the simulated-outcome part (four problems, 8–10 of 10 seeds each at d = 50; RE34 and RE41 from a
   pre-stated test). It vanishes as n/d grows (≈ 0 at n/d ≥ 10), which includes every native-dimension result.
2. It is not "regret flat in d", and both methods remain worse than, or level with, the best cube corner at d = 50.
3. On RE33 the advantage is at random-search level in g∘h; say so, or wait for the method revision.
4. Report every lifted result split into the two parts, with the 20-comparison a-part penalty shown.

## 6. Node job (not run)

`diag_RE33/node_job_lift50_breadth.tasks`: 1,200 runs — RE33, RE37, RE34, RE41, RE35, RE42 lifted to d = 50, E2 design,
budget 150 (checkpoints every 5, so n/d = 0.1–3), 20 seeds, methods ours and PBO at β ∈ {0.5, 1, 2}, `pbo_eubo`,
sim+design, exact h, BOPE. Purpose: confirm the four-problem result with 20 seeds, close the β question, give BOPE's
g∘h level on the new problems, and test the n/d curve at d = 50 up to n/d = 3. Estimate: about 2–3 hours on one
node (BOPE at d = 50 dominates; drop it for under one hour). RE35 and RE42 at d = 50 are untried and unscreened.
`node_run.sh CODE_DIR diag_lift50 /global/u2/i/istewart/prefBO/diag_RE33/node_job_lift50_breadth.tasks`

## Limits

10 seeds per cell; cells at different n share runs and several arms share the PBO runs; the n/d fit is descriptive.
The magnitude band of my prediction failed on RE34 (too small). The a-part mechanism is not identified. β untested on
lifted tasks. The two test tasks were run on the login node with the unmodified snapshot; RE41's test task fails the
floor screen.
