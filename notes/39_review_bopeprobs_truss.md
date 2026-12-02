# 39 — Adversarial review of notes/36 (BOPE problems + trusses, blocks A/B/C) (2026-11-30)

Reviewer: independent. Pre-registration checked: notes/33 §4. Target: notes/36, `analysis/analyse_bopeprobs.py`,
`analysis/bopeprobs_out/`. I tried to refute the analysis in both directions.

My own scripts are in the session scratchpad (`rev/load.py, stats.py, a.py, b.py, c.py, c5.py, y.py, ks.py, seeds.py,
resc.py, t25.py`). They read the 1,430 result JSONs directly, with no project summariser. The task code was imported from a
private **copy** of `code_snapshots/v5_bopeprobs` and was used only to evaluate outcomes and U at logged designs. Nothing in
notes, paper, code or snapshots was edited. Login-node compute was light: a few minutes on one core, `nice`.

Tags: **CONFIRMED-ERROR** = something in notes/36 or notes/33 is wrong. **CONCERN** = the statement is defensible but
misleading, fragile or under-qualified. **OK** = checked and holds.

---

## Findings

**1. OK: reconciliation and every table number.** I recomputed the following from the JSONs and they match notes/36 to the
printed precision:
- Block A (s_ref = `s_rule03` from `rows_A.json`): A1 gaps −1.04/+0.80/−0.19/+0.20; A3 mean −0.46 ± 0.41, mean |Δ| 0.83,
  TOST p 0.053/0.001, p(worse) 0.84.
- Block B: all arm means, B2 −0.25 ± 0.11 (p_pbo-better 0.053), B3 −0.01 ± 0.09, sdc part −0.22, B4 +0.54 ± 0.07 (10/10,
  p 0.001).
- Block C: all arm means and medians, per-cell D, T1 −43.02 ± 16.05 (0/10 seeds, p 1.0), T2 −48.3 ± 32.7 (p 0.98),
  C3 +0.30/+0.48/+20.0/+65.1/+3.42, C4 −44.3, C5 +1.87 ± 0.47 (10/10, p 0.001).
- Counts of seeds above the cube-centre regret.

Within every cell, all arms and seeds share one `noise_scale_s` and one `u_opt` (checked in B and C). In A the logged s
belongs to the 0.001-target human, and the note correctly replaces it with the registered s_ref. Rescoring with the task's
`U` reproduces the logged final regret exactly (TRUSS72 cheb, TRUSS120 ttm, TRUSS25; max |diff| 0.0). U(x_opt) = u_opt.
There are no negative regrets at any checkpoint.

**2. OK: verdict wording against notes/33 §4.** A1 NOT MET (refuted), A2 moot, A3 NOT MET (not worse), B1 MET, B2 NOT MET,
B3 NOT MET on sign, B4 NOT MET, C1–C4 NOT MET, C5 NOT MET (positive): each follows the literal registered wording, test and
direction. The units are right (s_ref in A, s in B/C). Two failures are literal but sit inside the noise, and the note says
so: B2 (ours_v3 1.14 ± 0.24 > 1) and B3 (−0.01 ± 0.09 < 0).

**3. CONFIRMED-ERROR (task semantics, notes/33 §2.1 and notes/36 §6): on the 72- and 120-bar trusses the "peak
utilisation" outcomes are mostly the KS constant, not peak utilisation.** With ρ = 50, KS(r) ≈ max r + log(n)/ρ when all
r are small. log(72)/50 = 0.0855 and log(120)/50 = 0.096.

| TRUSS72 | max stress / allowable | KS(stress) | max disp / allowable |
| --- | --- | --- | --- |
| cube centre | 0.011 | 0.089 | 0.0008 |
| x_opt (cheb) | 0.019 | 0.090 | 0.003 |
| median of a 4,096-point Sobol sample | 0.063 | 0.097 | 0.027 |

With BOCoDe's bounds (0.1–33.5), the 72-bar truss is heavily over-designed across almost the whole cube. The percentile
normalisation maps −KS ∈ [−0.261, −0.089] onto [0, 1]. As a result:
- A design at 25 % of allowable stress gets y_stress ≈ −3.
- The optimum has y_weight = 2.75, far outside the normalised range.
- The Chebyshev g penalises these y values linearly.

**Consequence for notes/36 §6.1.** "Stresses and displacements blow up" is wrong for a large share of the "catastrophic"
seeds. For `ours_v3_knownS` on TRUSS72 Chebyshev:

| Seed | Peak stress | Peak displacement | Weight (centre 14,332) | Regret (centre 12.1 s) |
| --- | --- | --- | --- | --- |
| 3 | 16 % | 11 % | 7,531 | 20.5 s |
| 9 | 24 % | 13 % | 7,751 | 33.2 s |
| 2 | 79 % | 19 % | 8,534 | 89.6 s |

All three are feasible and roughly half the weight of the centre, yet each scores worse than the centre. Only seeds 0, 1, 6
and 7 are infeasible (peak stress 1.6–2.0×). In engineering terms, 6/10 of its recommendations are feasible, against
10/10 for `pbo_v3_knownS` and 9/10 for `bope`.

The regrets are correct **under the registered g**: the simulated human answers with this g, so the verdicts stand. What is
wrong is the physical description of the anomaly, and the "engineering utility" reading of these cells. TRUSS120 has the
same feature in a milder form (x_opt peak stress 0.044 vs KS 0.126).

**4. CONCERN: TRUSS25's utility optimum is infeasible.** All of the following exceed BOCoDe's 0.35 in displacement limit:
x_opt at 127 % of the limit, the cube centre at 127 %, and every recommendation of `ours_v3_knownS`, `pbo_v3_knownS` and
`bope` (0/10 feasible each). Feasible designs exist: the all-upper-bound design is at 65 %. The registered Chebyshev g
trades the constraint away. This does not change any verdict, but "an engineer's preference on a real truss" needs a
caveat for the 25-bar cells too.

**5. CONCERN (not a bug): mechanism of the headline anomaly.** I found no scoring, normalisation or recommendation bug.
The cube-centre regret is computed on the same U, u_opt and s as the run regrets (12.12 s recomputed directly). The logs
show a method behaviour that the task's heavy-tailed outcome scale amplifies:

- On TRUSS72 Chebyshev, `ours_v3_knownS` puts a median **48 %** of its post-initial simulations at designs with some
  normalised outcome < −1 (min ≈ −20). The figures for the other arms are 12 % (`ours_v3`), 3 % (`sdc_v3_knownS`) and 0 %
  (`bope`).
- All of them have N_S = 196. Even so, its outcome GP's end-of-run RMSE on the 512 Sobol test points is **0.90**, against
  0.16 (`sdc_v3_knownS`) and 0.17 (`bope`). Its corr(ĝ∘ĥ, g∘h) is 0.07.
- On TRUSS25 and TRUSS120 Chebyshev, no arm simulates in that region (0 %), and the failure there is mild or absent.

The likely mechanism: the acquisition simulates in the low-area region, the extreme outputs wreck the standardised
stationary outcome GP, and the known-S kernel (a on x_S only) leaves no design-space term to absorb the error. `ours_v3`,
not told S, has that term. This is a real property of the frozen method. However, it only shows up because the task's
outcome scale stretches a near-constant aggregate, and the utility is unbounded (finding 3). Whether `ours_v3_knownS`
would still lose to `pbo_v3_knownS` with a sensible outcome scale is **unknown**. Any rerun with log utilisations or
rescaled outcomes is exploratory and must not replace the registered result.

**6. OK: C1 is refuted even without TRUSS72.** T1's mean is dominated by TRUSS72's magnitude, but leaving that cell out
does not rescue C1:
- TRUSS25 and TRUSS120 pooled: D = −0.35 ± 0.84 (p 0.86).
- TRUSS120 alone: median D −2.6, 2/8 seeds.

So C1's refutation does not hinge on the finding-3 artefact. C2, C3 and C4 do lean heavily on the 72-bar cells, and their
magnitudes, not their signs, should be read with finding 3 in mind. Bounded alternatives would make this explicit:
rank-based or winsorised tests, or the regret capped at the centre regret.

**7. CONCERN (minor): the TRUSS72 0.04 s near-maximiser.** In `screen_v5.py` the value comes from `t.U(z)` at a point
clipped to the cube (SLSQP, near-maximiser constraint). It is therefore a genuine U evaluation of the same task, not a
numerical artefact. notes/36's "not reproduced" (L-BFGS-B from 76 other starts) does not refute it: TRUSS72 g∘h is
multimodal (31 % unimodality share, notes/33 §3.3). Treat the cached u_opt as beaten by ≥ 0.04 s. The registered check
(the independent `umax`, −0.087 s) still passes formally. Consequences:
- All TRUSS72 Chebyshev regrets are understated by ≥ 0.04 s, against values of 3–134 s.
- Paired differences are unchanged.
- No other cell is affected.

Suggested wording: "beaten by 0.04 s by a direct U evaluation; outside the registered check; negligible", not "not
reproduced".

**8. CONCERN: C5 is mislabelled, and it is fragile.**

*Labelling.* notes/36 §8 calls the C5 result "not pre-registered as a claim … a secondary, unregistered direction".
In fact D′ is a **registered secondary quantity**, and C5 is a registered prediction (0 < D′ < 1) whose refutation clause
names D′ ≥ 1 as "an unexpected positive". The correct label is: "registered secondary prediction C5 refuted in the
positive direction; not a registered claim of advantage; no multiplicity control."

*Fragility.* The +1.87 rests on `pbo_v3` being weak on TRUSS25 (7.92 vs 4.81 for `pbo_v2_beta1` and 4.46 for
`pbo_v3_knownS`). Against other comparators:

| `ours_v3` vs | Pooled advantage | p |
| --- | --- | --- |
| best preference-only arm not told S, per cell | +0.68 ± 0.45 | 0.19 |
| `pbo_v2_beta1` | +0.76 ± 0.45 | 0.08 |
| `sim_design_composite_v3` | −0.79 ± 0.39 (ours worse) | — |

It must not be promoted to a paper claim.

**9. CONCERN: "no BOPE-vs-PBO gap in BOPE's setting" is too strong.** A fair summary:
- The gap did not reach the registered 1 s_ref threshold in any cell.
- `pbo_restricted_ts` is behind BOPE on CC pwl: +0.80 ± 0.36 s_ref, 7/3, p = 0.032.
- On BOPE's own best-evaluated metric, BOPE is ahead in 3 of 4 cells, by ≤ 0.5 s_ref.
- The block has a ceiling: corner optima, the oracle at ≈ 0, every arm within ≈ 1 s_ref. It cannot resolve gaps smaller
  than about 1 s_ref.

1 s_ref is 0.06 to 0.45 utility units depending on the cell. Before writing "does not reproduce", compare that with the
size of the gap BOPE reports. Otherwise write "not detected at our registered threshold", and list the deviations from
BOPE: sequential experiments, logistic noise, 10 seeds, EUBO-ζ + qLogNEI.

**10. CONCERN (minor): notes/36 §6.1 conflates two failure types.** It counts `bope`'s above-centre seeds on
TRUSS25g/25/120 Chebyshev (5/3/5) together with the cliff failures. Those `bope` seeds come mostly from ignoring a: its
cost is ≈ 10 s, comparable to the centre regrets of 9–17 s. They are not the low-area failure. The cliff-type `bope`
failures are on TRUSS72 and TRUSS72/120 ttm.

**11. OK: no pairing problem.** Pairing is by seed, with the same task key, s and u_opt. The grouped cells use the parent's
normalisation (checked in code). The truss solver agrees with slientruss3d to 1e-15 at the captured design.

## Bottom line

**Usable with corrections.** Every number and every verdict letter in notes/36 reproduces, and the pre-registered verdicts
stand. C1/T1 is refuted robustly, including without TRUSS72. The required corrections are:
1. Rewrite the anomaly description (findings 3 and 5). Many "catastrophic" recommendations are feasible, lighter trusses
   that the registered utility scores badly. The utility's stress and displacement outcomes on the 72- and 120-bar trusses
   are dominated by the KS constant. Add the TRUSS25 infeasibility caveat (finding 4).
2. State that the mechanism is a method behaviour (simulating in the low-area region and degrading the outcome GP) that the
   task's heavy-tailed outcome scale amplifies. Whether it persists under a sensible outcome scale is open.
3. Relabel C5 as a registered secondary prediction refuted in the positive direction, and add the best-comparator numbers.
4. Soften the block-A summary to "gap not detected at the registered threshold under a ceiling".
5. Reword the 0.04 s optimum item.

The paper should not describe the truss block as an "engineering-utility" test without the caveats in findings 3 and 4.
