# 40 — Why ours_v3_knownS (and BOPE) recommend catastrophic designs on the 72/120-bar trusses (2026-11-30)

Diagnostician: independent of the method's development. Nothing in `code/` or in the snapshots was changed. Replays
import a **copy** of `code_snapshots/v5_bopeprobs` (`/pscratch/sd/i/istewart/prefbo_runs/truss_diag_pkg`), so the
snapshot's caches could not be written. Scripts and raw outputs are in `analysis/truss_diag/`:
`d1_outcomes.py` (log + true task functions), `d2_replay.py` (rebuilds a v3 run's final model from its log),
`d4_hmodel.py` (outcome-GP check for every simulator arm, BOPE included), `d5_summarise.py` → `d5_summary.out`, and
`run_debug.sh` (one debug-QOS node, 519 replays, about 20 min). Regret is in units of s, as in notes/36.

**Replay fidelity.** For each run I refit the outcome GP ĥ on the logged simulations with the frozen
`models.fit_outcome_model`. It reproduces the logged lengthscales exactly (max |Δ log ℓ| = 0 in 169/169 replays). The
duel model is the frozen `laplace.PairModel` with the engine's own kernel, the logged duels and the logged
hyperparameters. Re-maximising its posterior mean with the engine's `maximize_fn` gives back a design of the same kind
as the logged x_rec in 21/21 TRUSS72 replays: the same catastrophic class, with similar or worse regret.

---

## 1. Short answer

**Root cause (high confidence): the outcome model ĥ fails out of distribution, and in the known-S model nothing can
correct that failure.**

1. **The response.** On TRUSS72 the stress and displacement outcomes form a *plateau plus a cliff*. Member areas span
   0.1–33.5 in² (335:1) and the loads are small. Across the Sobol bulk the median peak stress utilisation is 0.064 and
   the median peak displacement utilisation is 0.027. Both lie below the floor of the KS aggregate (log n / ρ = 0.086 and
   0.055), so the two outcomes sit flat at y ≈ 1 over about 99 % of the cube. They fall to y = −10 … −37 once
   enough areas approach the lower bound. The largest value either outcome can physically reach is about 1.02.
2. **The outcome GP.** A stationary ARD-RBF GP with standardised outputs, fitted to about 150–200 such points in 72-d,
   *overshoots* in the low-area region. At the recommendations it predicts stress/displacement of 2–6 (physically
   impossible) where the truth is −3 … −18. Its posterior sd there is 0.3–2, which makes the errors 4–50 sd.
3. **The learned g.** ĝ is not wrong about the true outcomes; it ranks h(x_rec) as bad. But stage 1 asks outcome duels
   on *predicted* profiles, 53 % of which have stress/displacement > 1.1. The simulated human correctly prefers these
   impossible profiles. So ĝ learns, correctly, to reward y_stress, y_disp > 1, and it rewards ĥ's overshoot.
4. **The search and the simulations.** Maximising ĝ∘ĥ finds the overshoot regions. The paced simulator calls go there:
   39 % (Chebyshev) and 60 % (target_then_min) of ours_v3_knownS's adaptive simulations land on cliff designs, against
   2 % / 6 % for sdc_knownS. Each such simulation fixes ĥ at that point, but the GP then overshoots at another sparse
   corner ("whack-a-mole"). The recommendation's regret swings between about 10 and 300 s from checkpoint to
   checkpoint (§3.3).
5. **No correction.** Told S, the model is ĝ(ĥ(x)) + â(x_S). Design duels can change only ĝ, as a function of ĥ(x), and
   â on three coordinates, so they **cannot express "ĥ is wrong at this x"**. Not told S (ours_v3), â has
   lengthscales on all 72 design coordinates. It learns a large design-space term (â(x_rec) ≈ 2–14 latent units) that
   anchors the recommendation to designs that were compared and won. ours_v3 suffers the same ĥ catastrophe *during
   stage 1* (regret 128–456 s at n = 20 in 7/10 seeds) and recovers once design duels start. BOPE has no design duels
   and no â, so it shows the same failure (corr(log regret, ĥ overshoot) = 0.96 on TRUSS72 Chebyshev).

**Decisive counterfactual.** Take the *same final duel model* of ours_v3_knownS and replace ĥ by the true h. Its
maximiser then has regret 4.7 s (TRUSS72 Chebyshev; the logged runs: 134), 13.5 s (TRUSS72 target_then_min; 600),
0.4 s (TRUSS120 Chebyshev; 9.4) and 12.3 s (TRUSS120 target_then_min; 55). Those numbers are at or below
pbo_v3_knownS's (5.9 / 26.0 / 8.1 / 29.8). So the preference part of the model, ĝ and â, is adequate, and the failure
sits entirely in ĥ and in how ĥ's errors propagate. This is an exact-h oracle, not a method, and it must not be cited as
a result.

**Bug or method property?** It is **not a harness bug.** The truss h matches slientruss3d (notes/33), the scores
reproduce, the bounds and hint coordinates are correct, and the recommendation rule does what it is meant to do. It is
a **genuine property of the frozen method** (and of BOPE), triggered by a **task property** that screening did not
detect: TRUSS72's saturated-plateau-plus-cliff outcomes. That property comes from BOCoDe's 335:1 area bounds
combined with the KS floor. It is physically correct but should be disclosed (§4). The block's numbers stand.

---

## 2. Evidence for and against each hypothesis

### (a) Extrapolation of the learned outcome utility ĝ — **refuted as the cause; confirmed as an amplifier**
- Against: at x_rec the duel model's own ĝ evaluated at the **true** h(x_rec) is low, e.g. −2.98 latent at TRUSS72
  Chebyshev seed 0 against +9.62 at ĥ(x_rec) and +6.01 at h(x*). Mean ĝ(ĥ) − ĝ(h) at x_rec is 10.3 latent units
  (TRUSS72 Chebyshev), 6.6 (TRUSS72 ttm) and 5.6 (TRUSS120 ttm). ĝ therefore knows the true outcomes are bad, and the
  error enters through ĥ. The true outcomes of x_rec are mostly *inside* the range already seen in simulations
  (`d1_outcomes.out`: y < min of simulated y in 0/10 seeds, and only partly below the outcome-duel range in 3/10).
- For (as an amplifier): 53 % of the profiles shown in ours_v3_knownS's outcome duels on TRUSS72 Chebyshev have
  stress or displacement > 1.1, i.e. physically unattainable (49 % for ttm, 40 % for TRUSS120 Chebyshev). The fitted
  ĝ has long y-lengthscales (2–17) and rises into the region y > 1. sdc_knownS asks no outcome duels. Its ĝ only sees
  predicted outcomes of designs that were compared (max y ≈ 1.1), its lengthscales are short (0.15–1.0), and it does
  not reward overshoot.

### (b) Outcome-model (ĥ) failure — **confirmed: the primary cause**
`d5_summary.out`, recommendation of the final checkpoint:

| Cell | arm | regret | mean ĥ overshoot at x_rec (max of stress/disp, normalised) | mean max z = (ĥ−h)/sd | max ĥ_stress/disp (physical max ≈ 1.02) | corr(log regret, overshoot) |
| --- | --- | --- | --- | --- | --- | --- |
| TRUSS72 cheb | ours_v3_knownS | 134.3 | **8.51** | 6.4 | **3.63** | 0.90 |
| | ours_v3 | 4.8 | 0.45 | 1.6 | 1.40 | −0.18 |
| | sdc_knownS | 3.6 | 0.08 | 1.0 | 1.04 | 0.27 |
| | bope | 71.2 | — | 4.2 | 1.49 | **0.96** |
| TRUSS72 ttm | ours_v3_knownS | 600.2 | **6.67** | 6.1 | 2.25 | 0.94 |
| | bope | 416.1 | — | 5.2 | 2.54 | 0.83 |
| | sdc_knownS | 16.6 | 0.08 | 0.3 | 1.03 | −0.44 |
| TRUSS120 ttm | ours_v3_knownS | 55.0 | 0.60 | 4.8 | 0.82 | 0.91 |
| | bope | 60.1 | — | 5.5 | 0.82 | 0.89 |
| TRUSS72g cheb s4 | ours_v3_knownS | 317.3 | ĥ_stress 1.75 vs h −8.53 (sd 0.80) | 12.8 | | |

Within each failing arm, seeds with larger ĥ overshoot have larger regret (corr 0.83–0.96). On TRUSS120 the cliff is
mild (lower bound 0.775, min y ≈ −1.5). The failure there is a smaller ĥ error (z ≈ 5) that the target_then_min hinge
amplifies, and it is not catastrophic (55 against a centre of 36 s).

### (c) Task-construction bug — **no bug found; one undisclosed task property**
- Bounds: BOCoDe's (TRUSS25 0.1–3.4, TRUSS72 0.1–33.5, TRUSS120 0.775–20 in²). h is checked against slientruss3d
  (notes/33 §2.1). Hint coordinates (0, 4, 12) / (0, 1, 2) agree with notes/33. Normalisation is the package's
  0.5/99.5-percentile rule, applied correctly. Rescoring reproduces every regret (notes/36 §1).
- Property: on TRUSS72 the KS outputs are dominated by the KS floor over the Sobol bulk. Median peak utilisation is
  0.064 (stress) and 0.027 (displacement), below the floors 0.086 and 0.055 (TRUSS25: 0.43 / 1.8; TRUSS120: 0.28 / 0.84,
  where KS ≈ the real maximum). Two of the three outcomes are therefore flat in most of the cube and fall off a cliff
  near the lower bound: all-lower-bound gives y = (3.24, −9.4, −0.3), and sparse random designs reach −14.7 / −37.7.
  This is correct physics for BOCoDe's bounds plus our choice of ρ = 50. It explains why the failure is specific to the
  72-bar structure, grouped or ungrouped. Screening (notes/33 §3) measured effective dimension and unimodality of g∘h
  but not the stationarity of h, so it did not flag this.

### (d) Recommendation rule runs to box corners — **refuted as the cause**
The rule (multi-start L-BFGS-B on the posterior mean) does what it should. Re-optimisation lands on the same class of
design. The *model* prefers x_rec to x* by Û(x_rec) − Û(x*) = 17.3 latent units on average (TRUSS72 Chebyshev). The
lower-bound coordinates (20–44 of 72) are a symptom: the cheapest way to raise ĥ's weight outcome, which is linear and
well modelled, is to cut areas, and ĥ wrongly says stress and displacement stay fine. With true h, the same model's
maximiser has 0–11 coordinates at the bound (median 2; x* itself has 8 on TRUSS72 Chebyshev and 52 on TRUSS72 ttm).
Being at the bound is therefore not harmful in itself.

### Regret decomposition (g∘h part + λ·a part), final recommendation, mean over 10 seeds (`d1_outcomes.out`)
| Cell | ours_v3_knownS | bope |
| --- | --- | --- |
| TRUSS72 cheb | 134.2 = **131.0** + 3.3 | 71.2 = **65.9** + 5.3 |
| TRUSS72 ttm | 600.2 = **595.6** + 4.5 | 416.1 = **407.6** + 8.4 |
| TRUSS120 ttm | 54.9 = **52.9** + 2.0 | 60.1 = 49.5 + 10.6 |
| TRUSS72g cheb | 34.2 = **32.7** + 1.5 (seed 4: 317.0 + 0.4) | 23.1 = 12.7 + 10.5 |

In every failing run more than 95 % of the regret is the g∘h part. Every catastrophic recommendation has true stress
or displacement utilisation far beyond the allowable limits (y ≪ 0).

## 3. Why the comparison arms survive

1. **sdc_knownS** has the same model class as ours_v3_knownS but no outcome duels and no stage 1. Its ĝ is never
   trained on impossible profiles and does not reward overshoot. Its search therefore rarely goes to the cliff (2–6 % of
   adaptive simulations), and ĥ stays accurate where it recommends (z ≈ 1). Evaluated at ours_v3_knownS's x_rec, sdc's
   own ĥ is also wrong (seed 2: ĥ_stress 0.91 vs h −3.07), but sdc's recommender never goes there.
2. **ours_v3 (not told S)** is poisoned the same way in stage 1 (§1, item 5; 14–29 % cliff simulations). Its full-D
   â dominates the utility at the recommendation (â(x_rec) up to 14 latent units). The duels train â, as a
   function of all 72 coordinates, to favour designs that won actual comparisons, so â works as a design-space residual
   for ĥ's errors. On TRUSS72 ttm this leaves it near the cube centre (28.4 vs centre 33.9), safe but not good.
3. **pbo_v3_knownS** has no ĥ at all. Its kernel k_all(x) + ρ k_S(x_S) models U directly in design space.

### 3.3 Timing (seeds 0 and 1, TRUSS72 Chebyshev, every checkpoint replayed; `out/traj_*`)
Seed 0: regret 26 → **234** (n = 20, still stage 1: outcome duels and simulations only) → 265 → 19 → 226 → 232 → 296 →
242 → 312 → 426. At n = 20, ĥ(x_rec) = (2.14, 1.13, 2.26) with sd (0.05, 0.28, 0.71), against the truth
(2.17, −9.20, −6.81): z ≈ 36 on stress. Seed 1 swings 9 → 225 → 15 → 55 → 198 → 6 → 35 → 37 → 161 → 345. The failure starts
before any design duel and never settles. Each cliff simulation corrects one region, and the next maximiser of ĝ∘ĥ
finds another overshoot.

## 4. Consequences for the paper and the block

- The block C numbers are valid as measured: no rerun or exclusion is justified by a bug. The primary test remains
  refuted (notes/36).
- Disclose as a task property: on TRUSS72 two of the three outcomes saturate at the KS floor over most of the design
  cube and drop sharply near the lower area bound. This is a hard case for any stationary-GP outcome model, and it
  affects BOPE, an independent BoTorch implementation, in the same way.
- Do not present the exact-h counterfactual (§1) as a result. It is a diagnosis only, and "a better outcome model would
  fix it" is untested. No method change is proposed or run here.

**Limitations / failure-mode paragraph (suggested text).**
> *Failure mode: misspecified outcome models.* When the simulator's outcomes are strongly non-stationary, our method
> told S can fail badly, and so can BOPE. On the 72-bar truss, stress and displacement are flat over most of the design
> box and blow up as member areas approach their lower bound. A stationary GP outcome model fitted to about 200
> simulations in 72 dimensions then predicts favourable, physically unattainable stresses for designs with many minimal
> members. Outcome comparisons on such predicted profiles teach the utility model, correctly, that these profiles would
> be desirable. Because the measured part of the utility is modelled only through the predicted outcomes, and the
> unmeasured part only through the three hinted variables, design comparisons cannot correct the outcome model's error
> at a particular design. Simulations placed at the believed optimum fix the error only locally. The recommendation
> therefore moves between such designs and ends worse than the centre of the design box in 7 of 10 runs (regret up to
> several hundred noise scales). Without the hint, a design-space component learned from the comparisons anchors the
> recommendation to designs that won actual comparisons and avoids the failure, as does preference-only BO. Replacing
> the outcome model by the true simulator in the same fitted preference model removes the failure (diagnostic only),
> which places the cause in the outcome model rather than in the preference learning.

Confidence: **high** for "ĥ overshoot in the low-area region, amplified by outcome duels on predicted profiles and left
uncorrected by the known-S model, is the root cause on TRUSS72 / TRUSS72g". This rests on per-seed z-scores, the
correlation with regret, the exact-h counterfactual, and the trajectories. **Medium** for TRUSS120 ttm, where the
mechanism (ĥ error, z ≈ 5, without a cliff) is the same but milder and the target hinge's part was not separated.
**Medium** for the explanation of *why ours_v3 recovers* (â as a design-space residual). That is inferred from â's
magnitude at the recommendations and was not tested by an intervention.
