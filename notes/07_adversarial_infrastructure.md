# 07 — Adversarial review of the infrastructure findings (2026-11-30)

Reviewer's own checks of the claims in `notes/03_infrastructure.md`. Every number below was produced by the scripts in `code/review_checks/` on the Perlmutter login node (4 threads or fewer, each run under 2 minutes, no Slurm). Outputs are saved next to the scripts as `*.out`. Nothing under `code/pmpbo/`, `paper/` or the existing notes was modified; `pmpbo.models` was imported read-only.

| Finding | Verdict |
| --- | --- |
| F1 mean-module swap + MLL fix | CONFIRMED (math and all code paths), with three usage hazards listed below |
| F2 probit default, logit = Bradley–Terry | CONFIRMED, with a clamp caveat |
| F3 offset beats no-offset "in all 10 runs" | PARTLY: true on the PoC function, not general; the 60-comparison number does not hold up on new seeds |
| F4 BOCoDe counts and caveats | CONFIRMED, except "all trusses are single-objective" (PARTLY) |
| F5 qNParEGO absent, qLogNParEGO present | CONFIRMED |
| F6 fit times | PARTLY: I measured 2.4–4.5 s at 200 comparisons (reported 4–6 s); no GPU gain at all |
| F7 public baseline code | CONFIRMED |

## F1 — offset prior mean in `PairwiseGP` (CONFIRMED)

Source read: `botorch/models/pairwise_gp.py` and `botorch/models/likelihoods/pairwise.py` in the env.

- `PairwiseGP.__init__` has no `mean_module` argument; it sets `self.mean_module = ConstantMean()` with frozen parameters (line 257).
- The prior mean is read through `self._prior_mean(X) = self.mean_module(X)` in three places: the MAP gradient `_grad_posterior_f` (`K^-1 (f − mu) + b`), the predictive mean in `forward` (`k* K^-1 (f_map − mu(X)) + mu(X*)`), and `_prior_predict`. The Hessian and the predictive covariance do not need the mean (they depend on it only through f_map). The one place that needs it and does not use it is `PairwiseLaplaceMarginalLogLikelihood.forward`, which computes `0.5 f_map^T K^-1 f_map`.
- Correct Laplace evidence with prior mean mu, logit likelihood, W = −∇∇ log p(D|f) at the mode f̂:

  `log p(D|θ) ≈ Σ_k log σ(f̂_w(k) − f̂_l(k)) − ½ (f̂ − mu)^T K^-1 (f̂ − mu) − ½ log det(I + K W)`

  Both the PoC `OffsetMLL` and `pmpbo.models.OffsetLaplaceMLL` implement exactly this (plus the hyperpriors). The PoC's "add wrong, subtract right" form is exact: the stock `clamp(min=0)` acts on a sum of two non-negative terms, so it is never active.

Independent implementation (`f1_laplace_independent.py`): a numpy Newton solver written from the formula above in the Rasmussen–Williams form (never inverts K), compared with BoTorch at fixed hyperparameters on three data sets (n=30/60/25 points, 60/150/80 comparisons, PoC offset function).

| Quantity | Max abs difference, BoTorch vs numpy |
| --- | --- |
| Kernel matrix | 1.8e-15 |
| MAP f̂ (after swap + `_update`) | 9.8e-15 |
| Posterior mean at 40 test points | 8.0e-14 |
| Posterior variance at 40 test points | 1.2e-14 |

MLL with hyperprior terms removed:

| Data | numpy | stock MLL | PoC `OffsetMLL` | pmpbo `OffsetLaplaceMLL` |
| --- | --- | --- | --- | --- |
| seed 11, ls 0.3, os 2 | −31.640331 | −228.662283 | −31.640331 | −31.640331 |
| seed 12, ls 0.2, os 1 | −75.463315 | −132.940537 | −75.463315 | −75.463315 |
| seed 13, ls 0.5, os 4 | −39.050885 | −15651.565710 | −39.050885 | −39.050885 |

- With zero mean the stock MLL equals numpy (−37.625570 both), so the discrepancy is the mean and nothing else.
- Hyperparameter gradient of the corrected MLL (autograd, both versions) against central finite differences of the numpy MLL: d/d lengthscale (−2.63936576, −1.55827404) vs (−2.63936575, −1.55827404); d/d outputscale −0.263560 vs −0.263560. The stock MLL's gradient at the same point is (−4023.1, −2479.0) and +99.1, i.e. wrong in size and, for the output scale, in sign.
- The fix matters in practice (`f3_poc_rerun.py`): an offset model fitted with the stock MLL had centered RMSE 1.215 / 0.818 (60 / 150 comparisons, PoC function, 10 seeds) against 0.617 / 0.372 with the corrected MLL, and was worse in 10/10 seeds at both sizes.
- The reported pair "−230229.7 vs −189.9" is UNVERIFIABLE (the fit that produced it is not identified); the size of the gap is plausible given the −15651 case above.

Code paths (`f1b_code_paths.py`, each against numpy at the model's own hyperparameters):

| Path | Result |
| --- | --- |
| `posterior` (q=25 joint; batch of 25 x q=1; at training X) | mean and variance agree to 1e-15 |
| `condition_on_observations` (used by fantasies) | agrees to 4e-15; the swapped mean survives |
| `load_state_dict` with new lengthscales | agrees to 3e-15 (it re-runs `_update`) |
| Prior-only model | mean equals the offset exactly |
| `AnalyticExpectedUtilityOfBestOption` | runs, finite |
| After `fit_gpytorch_mll` with `OffsetMLL` (30 fits) | posterior mean agrees to 1.4e-12; `OffsetMLL.forward` was called 9 or more times per fit, so the dispatcher does use the subclass |
| `pmpbo.models.fit_pairwise(offset=...)` + `pairwise_mean` | agree to 7e-15 (variance 3e-15) |
| MAP from the stock win-count start with offsets up to sd 50, n up to 200 | converges to the numpy mode (1e-6 or better); starting at the offset gives the same answer |

Hazards found (none is an error in the report's math; all can silently break an implementation):

1. **Assigning `mean_module` without re-running `_update` is wrong.** The constructor has already computed a zero-mean MAP; the posterior then mixes that stale MAP with the new mean (mean error 3.60 on the test set). The PoC and pmpbo both call `_update`; any new code path that swaps or changes the offset function must too.
2. **NaN for large absolute latent values.** `PairwiseLogitLikelihood.negative_log_gradient_sum` computes `exp(f_w)` and `exp(f_l)` separately. Adding a constant to the offset should change nothing, and a_hat is unchanged to 3e-13 for shifts up to 500, but at shifts of ±800 and ±1000 the MAP, the posterior and the MLL are all NaN. The offset must be kept roughly centred and on the logit scale (|o(x)| well below 700). pmpbo's o = g_hat(h_hat(x)) is a logit-scale latent, so it is safe as long as nobody adds an unnormalized outcome term.
3. **Input transforms.** The mean module is called on transformed inputs. With a `Normalize` transform and an offset written for raw x, the offset function received inputs in [0.01, 0.99] instead of [−5, 5] and the posterior mean was off by 2.54. pmpbo does not use an input transform on the pairwise models today.
4. `copy.deepcopy` of a fitted model returns a prior-only model (confirmed: no data, mean equals the offset). As reported.
5. Minor: `log_p` clamps logits to ±8 but the MAP gradient and Hessian do not. With a 5x / 20x larger offset (30 / 52 of 60 comparisons beyond ±8) the BoTorch MLL was −4.0333 / −0.8320 against an unclamped −4.0245 / −0.8151. Negligible for fitting.

## F2 — likelihood conventions (CONFIRMED)

- A model built without a likelihood has `PairwiseProbitLikelihood`.
- `PairwiseLogitLikelihood().p` equals `sigmoid(f_w − f_l)` to machine precision for differences 1.1 and −3.4: no √2, no temperature. Its gradient matches `−D^T(1 − σ)`.
- The only deviation is the ±8 clamp: for a difference of 12 it returns 0.99966465 instead of 0.99999386.
- Probit is `Φ((f_w − f_l)/√2)` (0.78166 for a difference of 1.1; `Φ(1.1)` would be 0.86433), with z clamped to ±3. So the two likelihoods are on different scales, and a probit baseline is not comparable to a Bradley–Terry human without rescaling.

## F3 — PoC comparison (PARTLY)

Fairness audit of `code/poc_offset_pairwise.py`: same data for both models, same default kernel and hyperpriors, both fitted by `fit_gpytorch_mll`, winner-first comparison convention is right, pairs are distinct, centering removes each estimate's own grid mean, and the ground truth a(x) enters only the metric. The offset model is given the exact offset, which is the intended oracle setting. No leakage found.

What is weak:
- "Beats the no-offset fit" is the expected outcome whenever the offset is known and hard to learn; the PoC offset is rougher and larger than a (sd 1.26 vs 0.58 on my test set). The informative reference is "predict a = 0", which costs nothing.
- Five seeds per cell, one function.

Rerun (`f3_poc_rerun.py`): own data generation, seeds 100–109, 2000 random test points instead of the 25x25 grid, three functions. Centered RMSE, mean (sd) over 10 seeds.

PoC function (d=2):

| Method | 60 comparisons | 150 comparisons |
| --- | --- | --- |
| Offset mean, fitted | 0.617 (0.261) | 0.372 (0.067) |
| No offset, fitted, offset subtracted | 1.284 (0.310) | 0.761 (0.117) |
| Predict a = 0 | 0.576 | 0.576 |
| Offset mean, default hyperparameters (no fit) | 0.500 (0.166) | 0.341 (0.034) |
| No offset, default hyperparameters | 1.240 (0.173) | 1.159 (0.066) |

- Offset beats no-offset in 10/10 seeds at both sizes: that part of the claim holds.
- At 60 comparisons the fitted offset model is **not** better than a = 0 on average (0.617 vs 0.576; better in 6/10 seeds). The reported 0.422 did not reproduce on new seeds. At 150 comparisons it is better in 10/10 (0.372, matching the reported 0.371).
- Fitting hyperparameters did not help: the unfitted offset model was at least as good (fitted better in 3/10 and 4/10 seeds), and fitted output scales ranged from the 0.01 lower bound to 8.19 at 60 comparisons.

Smooth-offset function (d=2; offset linear, sd 0.60; a = sin(6x1)cos(5x2), sd 0.51):

| Method | 60 comparisons | 150 comparisons |
| --- | --- | --- |
| Offset mean, fitted | 0.555 (0.166) | 0.409 (0.066) |
| No offset, fitted, offset subtracted | 0.605 (0.226) | 0.395 (0.051) |
| Predict a = 0 | 0.506 | 0.506 |

- The advantage disappears: offset beats no-offset in 9/10 seeds at 60 comparisons but only 4/10 at 150. So the no-offset baseline in the PoC is weak mainly because of the chosen offset, not in general.

4-D function (offset sd 1.42, a sd 0.35):

| Method | 60 comparisons | 150 comparisons |
| --- | --- | --- |
| Offset mean, fitted | 0.370 (0.074) | 0.336 (0.024) |
| No offset, fitted, offset subtracted | 1.000 (0.137) | 0.715 (0.097) |
| Predict a = 0 | 0.352 | 0.352 |

- Offset beats no-offset 10/10, but it barely improves on a = 0 (better in 7/10 and 9/10 seeds, by 0.016 at 150 comparisons).

Conclusion for F3: the mechanism is correct and never hurts relative to ignoring a known rough offset, but "2–3x lower error" is specific to the PoC function, and with 60–150 comparisons the recovered a(x) is at best modestly better than assuming a = 0. Experiments should report the a = 0 reference alongside any no-offset baseline.

## F4 — BOCoDe 1.0.1 (CONFIRMED, one wording correction)

`f4_bocode_checks.py`, counted through `bocode.list_metadata()` and `bocode.list_problems()`:

- 539 registered names, all unique. Application "Engineering": 223, of which 44 end in `_PS`; 54 with m ≥ 2 (33 with m ≥ 3); 116 with constraints. A separate application "EngiBench" holds 1 more problem (so 224 / 55 / 116 if it is included, and 136 problems with m ≥ 2 or constraints, matching the survey scope).
- d / m / constraints, identical in metadata, instantiated object and `evaluate` output shape (float64): RE37 4/3/0, RE32 4/3/0, RE33 4/3/0, RE34 5/3/0, RE41 7/4/0, CRE31 7/3/10, CTS1 20/3/7, Truss72D_SingleForce 72/1/88.
- Sign convention: RE21 against my own coding of the Tanabe–Ishibuchi formula at 3 random points gives exactly the negated values (relative difference 1.6e-16). RE37 at x = 0 returns (−0.692, −0.153, −0.370), the negated constant terms. Objectives are returned negated.
- RE91: two calls at the same x differ in 8 of 9 objectives (largest difference 87.0 in objective 3; objective 1 is deterministic). The noise comes from the global torch RNG: seeding before each call makes the outputs identical. RE37, RE41, CRE31, CTS1 and Truss72D_SingleForce were identical across two calls.
- RE36 and CRE25: a step of 0.1% of the range in any single coordinate leaves all outputs unchanged at 93–96% of 200 random points; objective 2 takes only 44 distinct values over 5000 random points. Piecewise constant, as reported. Controls: RE37 never unchanged; RE35 flat only in dimension 3; RE22 flat only in dimension 1.
- **Correction:** "all trusses are single-objective" is true for the six `Truss*D` problems and `ThreeTruss` (all m = 1), but the registry also has multi-objective truss problems: `TwoBarTruss` (d=2, m=2, 5 constraints), RE21 four-bar truss (d=4, m=2), RE31 two-bar truss (d=3, m=3), CRE21 (d=3, m=2, 3 constraints). The practical point stands: there is no multi-objective truss above d = 4.

## F5 — qNParEGO (CONFIRMED)

Walking every importable `botorch.*` module in 0.18.1, the only names containing "parego" are `qLogNParEGO` (`botorch.acquisition.multi_objective.parego`) and its input constructor. `qNParEGO` does not exist. Note that `qLogNParEGO` is not re-exported from `botorch.acquisition.multi_objective`; import it from the `parego` submodule.

## F6 — fit time (PARTLY)

`f6_timing.py`: same layout as the report (two fresh points per comparison, logit, default kernel, construct + fit), 3 repeats with different seeds, one uncounted warm-up, 4 threads, login node load average about 44, shared A100 at 56% utilization.

| Cell | CPU, 3 repeats (s) | GPU, 3 repeats (s) | Reported CPU / GPU (s) |
| --- | --- | --- | --- |
| d=10, 200 comparisons | 3.49, 2.76, 3.08 | 3.83, 3.07, 3.43 | 5.67 / 2.63 |
| d=50, 200 comparisons | 2.40, 4.51, 3.02 | 2.62, 4.82, 3.53 | 4.15 / 3.66 |
| d=10, 100 comparisons | 0.48, 0.71, 0.58 | 0.81, 1.25, 1.07 | 0.82 / 0.72 |

- The original script (`code/time_pairwise_fit.py cpu 10 50 200`, its own seed 0) run three times gave 4.21, 3.81, 3.63 s for the 200-comparison cell.
- So CPU at 200 comparisons is 2.4–4.5 s here, somewhat below the reported 4–6 s, with a run-to-run spread of almost 2x driven by the data seed. The GPU was never faster than the CPU in my runs; the reported 2.63 s GPU cell did not reproduce. "GPU barely helps" is, if anything, understated: plan on CPU.

## F7 — public baseline code (CONFIRMED)

Checked through the GitHub API and by reading the files as text (nothing cloned or executed).

- `PREDICT-EPFL/POP-BO` exists; license field null and no LICENSE file; 2 commits, both 2024-05-27; `setup.py` uses `distutils`; core file `popbo/popbo.py`; README names SafeOpt, GPy, CasADi and Ipopt.
- `ayakayal/BOHF_code_submission` exists; license null, no LICENSE file; 1 commit, 2025-05-22; README says BOHF is "referred to as MR-LPF in the associated paper". `requirements.txt` has 75 lines including botorch 0.10.0, gpytorch 1.11, torch 2.5.1, numpy 1.23.0, scipy 1.10.0, scikit-learn 1.2.0, wandb 0.19.1.
- Finite grid: both synthetic scripts build the domain as `np.linspace(..., grid_size)` with `--grid_size` default 100 on a 1-D interval, evaluate f and the uncertainty on the full grid_size x grid_size table of pairs, and select by argmax over that table; `n_iterations_GD` defaults to 200000. The Yelp script indexes a fixed set of arms by precomputed embeddings. There is no continuous acquisition optimizer. One refinement to the report: the released experiments are not only the 1-D grid; the Yelp experiment is a finite arm set with feature vectors, which is the closer template for a candidate-set adaptation in higher d.

## What the implementation agent should change or guard

1. Keep the corrected MLL for every pairwise model with a non-zero mean; never pass such a model to the stock `PairwiseLaplaceMarginalLogLikelihood` (it runs without error and gives 2x worse a_hat).
2. After any change to the offset function, re-run `model._update(...)` before using the posterior.
3. Keep the offset on the logit scale and roughly centred; add an assertion such as `offset(X).abs().max() < 500`, and a finite check on `model.utility` after each fit.
4. If an input transform is ever added to a pairwise model, the offset function must accept transformed inputs.
5. Do not deepcopy fitted pairwise models.
6. Report "a = 0" (offset only) as a reference in every a(x)-recovery experiment, and consider a fixed-hyperparameter variant: in my reruns the MLL fit gave no gain at 60–150 comparisons and sometimes collapsed the output scale to its 0.01 bound.
7. Baselines that should match a Bradley–Terry human must pass `PairwiseLogitLikelihood()` explicitly.
8. Seed the torch RNG or avoid RE91; avoid RE36 / CRE25.
9. Budget PairwiseGP fits on CPU.
