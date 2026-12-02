# 41 — Adversarial review of notes/40 (truss failure diagnosis) (2026-11-30)

Reviewer: independent of notes/40. I tried to refute its root-cause claim. Nothing in `code/`, the snapshots or
`analysis/truss_diag/` was changed. My scripts and outputs are in `analysis/truss_diag_review/`. They import the same
copy of the frozen package (`/pscratch/sd/i/istewart/prefbo_runs/truss_diag_pkg`) and reuse `d2_replay.rebuild`
read-only. Compute: about 10 login-node minutes on one core, plus one debug-QOS node for about 3 minutes (`run_r6.sh`,
40 replays).

| script | question | output |
| --- | --- | --- |
| `r1_gpfit.py` | fitted ĥ: mean constant, noise, scaling, error over the uniform cube | stdout (quoted in finding 1) |
| `r2_logs.py` | counts, checkpoint regrets, design duels involving cliff designs | `r2_logs.out` |
| `r3_null_cf.py` | does the exact-h counterfactual discriminate? (preference-free utilities on true h) | `r3_null_cf.out` |
| `r4_overshoot.py` | ĥ by hand vs BoTorch; where the overshoot comes from; refit without cliff simulations | `r4_overshoot.out` |
| `r5_bulk.py` | is h really "flat at y ≈ 1 over ~99 % of the cube"? | `r5_bulk.out` |
| `r6_ahat.py` + `run_r6.sh` | intervention: remove â from the rebuilt final model | `out/r6_*.txt` |
| `r7_cliffsims.py` | share of simulations on cliff designs, per arm | `r7_cliffsims.out` |

"Cliff design" means a design whose true stress or displacement outcome is below 0 (normalised).

---

## Findings

**1. OK: no harness bug in the outcome-model path. The overshoot is ordinary GP algebra.**
I tried each candidate bug in turn.
- *Simulations and normalisation.* The logged simulation outputs equal the true task h(X_S) exactly (max |diff| = 0,
  TRUSS72 Chebyshev seed 0). The KS function is the stable log-sum-exp form and is correct
  (`eng_problems.TorchTruss.ks`).
- *Standardisation.* `Standardize` means and standard deviations equal the sample moments of Y_S.
- *Evaluation, sign and mean.* At x_rec and at the cube centre I recomputed the posterior mean by hand as
  μ + k*ᵀ(K + σ²I)⁻¹(y − μ) with the fitted RBF-ARD hyperparameters. It agrees with BoTorch to two decimals in every case
  (4 seeds × 2 points × 2 outputs). The fitted constant mean is *pessimistic*, not inflated: in original units it is
  −3 to −8, against a plateau at 1. So the overshoot does not come from reversion to a high mean, and there is no sign
  flip.
- *Inputs and output scale.* X is the unit cube with no input transform. The BoTorch 0.18 default has no ScaleKernel,
  so the output scale is fixed at 1 in standardised units. That is a library default, not a bug.

Why the mean can exceed every observation (seed 0, centre: ĥ_stress = 5.01; all 196 observations ≤ 1.00): the
prediction is a difference of large terms. The cliff simulations (y down to −27) contribute −30 to −84 in original
units and the plateau simulations +35 to +97. The fit is a near-interpolation (noise ≈ 0.003–0.006, long lengthscales
on most coordinates), so the weights of nearby cliff points take both signs, and negative weights on very negative
targets push the mean up. This is the usual RBF ringing on step-like data.

The decisive test is to refit **without the cliff simulations** (`r4`). The overshoot then disappears:
- seed 0: ĥ(centre) goes from (5.01, 2.85) to (0.92, 0.86), against truth (1.00, 1.02);
- seeds 0, 1, 2, 6: ĥ(x_rec) goes to 0.5–0.85.

The cliff is still missed (truth −3 … −18), but no longer optimistically beyond 1. Verdict: not a bug, and a real
property of a stationary GP fitted to heavy-tailed step data.

**2. CONCERN: notes/40 describes the overshoot as local ("at thin-member cliff designs", "at another sparse corner").
It is global, and the cliff simulations cause it.**
- In TRUSS72 Chebyshev seed 0 (`r1`), ĥ > 1.1 at 41 % (stress) and 39 % (displacement) of uniform random designs.
- At the cube centre ĥ_stress is 4.2–5.8 in seeds 0, 1, 2 and 6 (truth 1.00).
- x_rec is not far from the data: max k(x_rec, X_S) is 0.67–0.83.
- Refitting without the cliff simulations removes the overshoot everywhere (finding 1).

So the "whack-a-mole" picture should be corrected. A simulation at a cliff design does not only fail to fix the
overshoot elsewhere; it *creates* the overshoot elsewhere. That is a positive feedback loop:
1. outcome duels on impossible profiles push the search toward low areas;
2. the paced simulations land on the cliff;
3. the cliff data make ĥ ring above 1 across the cube;
4. the search goes to the next place where the ringing coincides with low weight.

This is consistent with the dose difference in `r7`: 11.9 % / 16.6 % of all simulations are cliff simulations for
ours_v3_knownS (Chebyshev / ttm), against 2.0 % / 3.3 % for sdc_knownS. The root-cause label "ĥ failure" survives. The
mechanism text in §1 items 2 and 4 and in the limitations paragraph does not.

**3. CONCERN: the "decisive counterfactual" (same duel model + true h) is valid for its first half but not its second.**
"Replacing ĥ by h removes the failure" is a fair sufficiency test that ĥ is the trigger. "So ĝ and â are adequate" does
not follow, because almost any utility that increases in all outcomes does as well on true h.

`r3` maximises, with the same `maximize_fn`, seeds and start points, utilities that use **no preference data**. Mean
regret over 10 seeds, in s:

| cell | counterfactual (notes/40) | mean(y) | min(y) | Chebyshev, random weights | y₀ only (sanity check) | pbo_v3_knownS |
| --- | --- | --- | --- | --- | --- | --- |
| TRUSS72 cheb | 4.7 | 7.7 | 9.9 | 9.0 | 231 | 5.9 |
| TRUSS72 ttm | 13.5 | **12.0** | 35.1 | 19.2 | 677 | 26.0 |
| TRUSS120 cheb | 0.4 | 28.9 | 5.1 | 10.9 | 81 | 8.1 |
| TRUSS120 ttm | 12.3 | **10.0** | 30.9 | 18.3 | 164 | 29.8 |

An equal-weight sum of the true outcomes matches or beats the learned model on both ttm cells and is within 3 s on
TRUSS72 Chebyshev. With true h, the problem reduces to "cut areas until stress or displacement starts to bind". That
is easy for any monotone utility. The test is therefore not discriminating about preference learning, except on
TRUSS120 Chebyshev, where the learned model beats every null.

Comparing with pbo_v3_knownS is also unfair: pbo has no access to h at all. The test does *mechanically* favour the
conclusion that "the failure sits entirely in ĥ". It also hides that ĝ, trained on impossible profiles, is part of the
mechanism (notes/40's own §2(a)). Report it as "the trigger is ĥ", not "the preference part is adequate".

**4. OK, now tested: the claim that ours_v3 recovers because of its full-D â.** notes/40 rated this medium and
untested. `r6` removes â from the rebuilt final model and maximises ĝ∘ĥ alone.

| | full Û (ĝ∘ĥ + â) | ĝ∘ĥ only |
| --- | --- | --- |
| **ours_v3, TRUSS72 Chebyshev** | all seeds 2.5–10.4 | 9/10 seeds above the centre (12.1), up to 567 |
| **ours_v3, TRUSS72 ttm** | 22–35 | **10/10** catastrophic, 1119–1953 |
| **ours_v3_knownS (control)** | catastrophic as logged | catastrophic or worse |

â(x_rec) for ours_v3 is 2.4–15.5 latent units. So ours_v3's measured part is as poisoned as the known-S model's, and
the full-D â is what rescues it. This **confirms** the mechanism, and upgrades it from inferred to shown by
intervention on the final model.

The logs also support the told-S half of the argument (`r2`). In ours_v3_knownS:
- 392 / 593 (Chebyshev) and 494 / 605 (ttm) design duels contain a cliff design;
- the cliff design **never** won against a non-cliff design.

So design duels kept saying "this design is bad", and the told-S model had no term in which to store that. This is
coherent with the code. Design-duel features are recomputed as aug_design(ĥ(x), x) with the *current* ĥ at every build
(`v2.build`). After a cliff design has been simulated, its loss only confirms that ĝ is low at true cliff profiles. It
says nothing about the new overshoot profile elsewhere.

Paper consequence: on TRUSS72 our not-told-S method works *because the design-space term overrides a harmful measured
part*. That is defensible, but say it plainly. It is not evidence that the outcome model helps there.

**5. CONCERN: notes/40 understates how badly ours_v3 behaves during stage 1, and the paragraph says it "avoids" the
failure.** Checkpoint regrets (`r2`):
- TRUSS72 Chebyshev, n = 20: 6/10 seeds above 100 s (128–456), not 7/10. The 7th seed, s8, peaks at n = 30 (417).
- TRUSS72 ttm: 9/10 seeds above 100 s at n = 20 (up to 2035). Several seeds stay catastrophic until n = 40–60.

ours_v3 *recovers from* the failure once design duels accumulate. It does not *avoid* it. Any anytime-regret figure
will show this.

**6. CONCERN: the evidence from BOPE is weaker than stated.**
- *Not independent.* The core engine's BOPE fits h with the same `models.fit_outcome_model` (`methods/core.py:196`). It
  is not an independent outcome-model implementation, so "affects BOPE, an independent BoTorch implementation, in the
  same way" (§4) overstates the corroboration. The duel model and the acquisition are different, which still shows the
  failure does not depend on our pairwise model.
- *Chebyshev rests on one seed.* On TRUSS72 Chebyshev, BOPE's final mean of 71.2 is one seed: s7 at 644, the other 9
  at 3–12. corr(log regret, overshoot) = 0.96 over 10 seeds is driven by that seed. BOPE does show transient spikes in
  5/10 Chebyshev trajectories.
- *ttm is broad.* On TRUSS72 ttm BOPE's failure is broad: 6/10 seeds above 50 s at the end.

State BOPE's failure cell by cell.

**7. CONCERN: "flat at y ≈ 1 over about 99 % of the cube" is overstated.** On 20 000 uniform designs (`r5`), TRUSS72
gives:

| outcome | median | IQR | share > 0.9 | share > 0.99 |
| --- | --- | --- | --- | --- |
| stress | 0.954 | 0.885–0.979 | 72 % | 9 % |
| displacement | 0.881 | 0.782–0.939 | 43 % | 2.5 % |

For comparison:
- TRUSS25 has medians 0.83 / 0.77;
- TRUSS120 has medians 0.73 / 0.79.

TRUSS72's bulk is compressed toward the top of the range with a long, steep lower tail. That is a difference of
degree, not "flat over 99 %". The property that distinguishes TRUSS72 is the depth of the tail: all-lower-bound gives
−9.4, and sparse designs reach −37, against Sobol 0.5 % quantile = 0. The bulk saturation matters less. Rewrite as
"compressed near the top of its range over most of the box, with a cliff of depth ~10–40 normalised units near the
lower area bound".

**8. OK, with a caveat: the plateau-plus-cliff property is a legitimate engineering property, not a screening
failure.**
- *The optimum sits at the cliff.* The utility optimum is on the cliff edge: x* has 8 (Chebyshev) and 52 (ttm)
  coordinates at the lower bound. This is the textbook minimum-weight sizing result, where many members sit at minimum
  gauge with constraints active. A preference-guided method should handle this case.
- *Screening did not cover it.* The pre-registered screening (notes/33 §3) tested effective dimension and unimodality of
  g∘h, not how learnable h is. Excluding the block now for a criterion invented after seeing the results would be
  outcome-driven, so the block stays valid.
- *Caveat (task construction).* Two choices make the bulk saturate: BOCoDe's wide upper bound (33.5 in²) and ρ = 50 KS
  with 72 members (notes/39: the "peak stress" outcome is mostly the KS constant). From memory, and not checked here,
  the classic 72-bar benchmark uses a much narrower area range (upper bound ≈ 3–4 in²). The paper should state that
  the outcome labelled "peak stress" behaves as an aggregate over most of the box, and that the bounds are BOCoDe's.
  This is disclosure, not invalidation.

**9. CONCERN (minor): replay fidelity is weaker than "same catastrophic class" suggests.** Re-maximising the rebuilt
model sometimes moves the regret a lot:
- ours_v3_knownS TRUSS72 Chebyshev s9: logged 33, re-optimised 104;
- ours_v3_knownS ttm s0: logged 109, re-optimised 329.

The posterior mean is strongly multimodal. Per-seed numbers from replays should be quoted as "of the same kind", not
as reproductions. This does not affect the diagnosis.

**10. Checks on the suggested limitations paragraph (claim 5).**

| sentence | verdict |
| --- | --- |
| "flat over most of the design box" | overstated (finding 7) |
| "predicts favourable, physically unattainable stresses for designs with many minimal members" | incomplete: the overshoot is global and is caused by the cliff simulations (finding 2) |
| "design comparisons cannot correct the outcome model's error at a particular design" | supported (finding 4 logs) |
| "Simulations … fix the error only locally" | understated: they also *create* overshoot elsewhere |
| "worse than the centre … in 7 of 10 runs" | true on TRUSS72 Chebyshev and ttm; name the cells |
| "regret up to several hundred noise scales" | **understated**: ttm final regret reaches 1612 s (seed 9) and 1198 (seed 4) |
| "Without the hint, a design-space component … avoids the failure" | overstated: it recovers after stage-1 failures (finding 5); the mechanism is now shown by intervention (finding 4) |
| "and so can BOPE" | true; give it per cell (finding 6) |
| "…places the cause in the outcome model rather than in the preference learning" | **overclaim** (finding 3): the counterfactual cannot certify the preference part, and ĝ's reward for y > 1 is part of the mechanism |

## Suggested replacement paragraph

> *Failure mode: misspecified outcome models.* On the 72-bar truss, stress and displacement sit near the top of their
> range over most of the design box and fall off a steep cliff (tens of normalised units) as many member areas
> approach their lower bound — where the optimum lies. A stationary GP outcome model fitted to these step-like data
> rings: once a few simulations land on the cliff, it predicts physically unattainable, favourable stresses across
> much of the box. Outcome comparisons on such predicted profiles teach the utility model, correctly, that they would
> be desirable, and the search is drawn to low-weight designs whose true stresses are far beyond the limits. Told the
> unmeasured variables, our model has no design-space term in which design comparisons can record "this design is
> bad", so it does not recover: the final recommendation is worse than the centre of the box in 7 of 10 runs on both
> utilities (regret up to ~1600 noise scales). Not told them, the same failure occurs during the outcome-comparison
> stage, and the full design-space component learned from design comparisons then overrides the poisoned measured
> part (removing it from the final model brings the failure back in 19 of 20 runs). BOPE, which uses the same outcome model,
> fails in the same way under target-then-minimise. With the true simulator in place of the outcome model the
> failure disappears; this identifies the outcome model as the trigger but does not test the preference model, since
> simple fixed utilities do equally well there.

## Bottom line

I could not refute the core diagnosis: no harness bug, ĥ is the trigger, and the told-S structure prevents recovery.
The GP arithmetic checks out by hand. There is no sign flip and no inflated mean. The overshoot vanishes when the
cliff simulations are removed. The â-rescue explanation is now confirmed by intervention (finding 4).

Corrections needed before any of this reaches the paper:
- the overshoot is global and *induced by* the cliff simulations (finding 2);
- the counterfactual does not show the preference part is "adequate" (finding 3);
- "flat over 99 %" is overstated (finding 7);
- ours_v3 recovers rather than avoids (finding 5);
- the BOPE corroboration is not independent and is per cell (finding 6);
- the paragraph underclaims the size of the regret (up to ~1600 s, finding 10).

No CONFIRMED-ERROR that changes the block's numbers or validity was found. The block stands, with the disclosures
above.
