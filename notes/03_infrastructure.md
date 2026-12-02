# 03 — Infrastructure check (2026-11-30)

All numbers below were measured on the Perlmutter login node on 2026-11-30 (single short runs unless stated). No Slurm jobs were submitted. Scripts are in `code/`.

## 1. Environment

- uv venv, CPython 3.12.13: `/pscratch/sd/i/istewart/envs/prefbo`. Activation and rebuild: `code/ENV.md`. Full pins: `code/requirements.lock.txt`.
- torch 2.15.0+cu132 (CUDA available: True), botorch 0.18.1, gpytorch 1.15.2, linear-operator 0.6.1, bocode 1.0.1 (+ extras `modact`: modact 1.0.1, python-fcl 0.7.0.11, trimesh 5.2.2; `truss`: slientruss3d 2.0.3), pymoo 0.6.2, numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, matplotlib 3.11.2, pytest 9.2.0. `uv pip check`: all compatible.
- bocode IS on PyPI (1.0.1, uploaded 2026-08-15, requires Python >= 3.10, homepage https://github.com/rosenyu304/BOCoDe/). Installed without problems. botorch 0.18.1 requires Python >= 3.11, hence 3.12.
- One install hiccup: broken jinja2 entry in the shared uv cache; bypassed with `--no-cache` for that one package.

## 2. BOCoDe survey (`notes/03_bocode_problems.csv`, script `code/survey_bocode.py`)

API: `bocode.list_problems(application=, num_objectives=, constrained=, input_type=, scalable=)` (keyword-only), `bocode.get_problem(name)()` , `bocode.get_metadata(name)`, `prob.evaluate(X) -> (values (n,m), constraints (n,k))`, `prob.torch_bounds` (d x 2), `prob.sample(n, seed)`.

Conventions that matter for us:
- **BOCoDe maximizes.** RE/CRE/MODAct objectives are returned negated. Constraints are feasible when `<= 0`.
- `evaluate` computes in float64 and accepts raw (unnormalized) X in the problem bounds.

Counts in bocode 1.0.1 (from its metadata) versus the proposal:

| Quantity | Proposal (arXiv 2608.15073 summary) | bocode 1.0.1 registry |
| --- | --- | --- |
| Problems | 307 | 539 registered names |
| Engineering | 159 | 223 (179 without the 44 `_PS` penalized variants) |
| Engineering, multi-objective | about 36 | 54 (33 with m >= 3) |
| Engineering, constrained | about 56 | 116 |

I did not reconcile these against the paper text; the registry counts are what the pinned package contains. Cite the package version alongside any count.

Survey scope: every Engineering/EngiBench problem with m >= 2 and/or constraints: 136 problems. 132 evaluated successfully at one random in-bounds point (seed 0), all outputs finite. Not run (4):
- `Mazda` (d=222, m=5, 54 constraints), `Mazda_SCA` (d=148, m=4, 36), `MOPTA08Car` (d=124, m=1, 68): bocode downloads a precompiled binary from a Hugging Face dataset and executes it; the checksum table entry for these files is `None`. Not run under the untrusted-code rule. Needs a decision from the user before use.
- `PowerElectronics` (d=20, m=2): needs the `engibench` extra (not installed).

Findings by suite (single-point evaluation time, median of 5 calls):

| Suite | Problems | d | m | Constraints | Time per call | Autograd through `evaluate` |
| --- | --- | --- | --- | --- | --- | --- |
| RE (Tanabe–Ishibuchi) | 16 | 2–7 | 2–9 | 0 (folded into last objective) | 0.10–0.54 ms | yes |
| CRE | 8 | 3–7 | 2–5 | 1–11 | 0.11–0.40 ms | yes |
| MODAct (CS, CT, CTS, CTSE, CTSEI x 4 levels) | 20 | 20 | 2–5 | 7–10 | 8.5–18.3 ms | no (numpy inside) |
| Standalone MO (CarSideImpact, BotorchCarSideImpact, VehicleSafety, WeldedBeam, DiscBrake, TwoBarTruss, WaterResources) | 7 | 2–7 | 2–5 | 0–10 | 0.21–0.43 ms | yes |
| Penicillin | 1 | 7 | 3 | 0 | 155 ms | no (in-place op error) |
| Trusses (slientruss3d) | 6 | 10–200 | 1 | 14–200 | 1.3–8.4 ms | no (detached) |
| CEC2020 RW-constrained | 56 | 2–158 | 1 | 1–148 | 0.06–24 ms | no (numpy inside) |
| Other single-objective constrained | 18 (MOPTA08Car not run) | 2–11 | 1 | 2–11 | 0.07–1.4 ms | mixed, see CSV |

Caveats found by actually running:
- **RE91 is stochastic**: two evaluations at the same x gave different objectives. Avoid, or it breaks exact regret.
- **RE36 and CRE25 (gear train) have zero gradient in all 4 dims** at the test point (integer rounding inside): piecewise constant. RE22, RE23, RE25 have zero gradient in some dims (2/3, 2/4, 1/3 nonzero) for the same reason. These clash with the RKHS smoothness assumption; RE35/CRE24 have one such dim.
- MODAct metadata itself warns of a piecewise-continuous response.
- **All trusses are single-objective** (weight) with many constraints. The proposal's "60-variable truss with weight and stiffness simulated" needs h built from the objective plus constraint aggregates (e.g., max stress ratio, max displacement ratio). Nearest sizes are 72, 120, 200 bars.
- No built-in manufacturability outputs anywhere; proxies must be written by us. The "geometry" column in the CSV is my annotation from the problem definitions, not a bocode field.
- MODAct, Mazda and trusses do not vectorize: a batch of 100 costs about 100x a single call (CTS1: 861 ms; Truss72D: 325 ms).

### Recommended problems

Core set (8). "Hold-back" means m >= 3, so one objective can be hidden as a(x) while h keeps >= 2 outcomes.

| Problem | What | d | m | Constraints | Hold-back | Geometry proxy | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37 | Rocket injector | 4 | 3 | 0 | yes | weak (normalized ratios) | smooth, three real objectives |
| RE32 | Welded beam | 4 | 3 | 0 | yes | yes | third objective is summed constraint violation |
| RE33 | Disc brake | 4 | 3 | 0 | yes | yes | |
| RE34 (identical outputs to VehicleSafety at 4 test points) | Crashworthiness | 5 | 3 | 0 | yes | yes (sheet gauges) | three real objectives |
| RE41 | Car side impact | 7 | 4 | 0 | yes | yes (member thicknesses) | CRE31 is the constrained form (m=3, 10 constraints) |
| CRE31 | Car side impact, constrained | 7 | 3 | 10 | yes | yes | for E6 |
| CTS1 | MODAct actuator | 20 | 3 | 7 | yes | yes (modules, tooth counts, face widths) | 8.6 ms per call, not differentiable |
| Truss72D_SingleForce | 72-bar truss | 72 | 1 | 88 | no | yes (72 bar areas) | proxy-only a(x); h from weight + constraint aggregates; 3.3 ms per call |

Extended set (to 18): RE21 (d=4, m=2), RE31 (d=3, m=3), RE35 (d=7, m=3; one rounded dim), RE42 (d=6, m=4), RE61 (d=3, m=6), CRE21 (d=3, m=2, 3 constraints), CRE22 (d=4, m=2, 4), CRE23 (d=4, m=2, 4), CTSE1 (d=20, m=4, 7), CTSEI1 (d=20, m=5, 7), Truss25D (d=25, m=1, 31), Truss120D (d=120, m=1, 121).
Reserve: Penicillin (d=7, m=3, 155 ms per call), WeldedBeam, DiscBrake, Truss10D, Truss200D, CT1/CS1.
Avoid: RE91 (stochastic), RE36/CRE25 (piecewise constant), Mazda/MOPTA08 (unverified binaries) unless approved.

Dimension sweep (E1): native d tops out at 7 for RE/CRE, 20 for MODAct, 72–200 for trusses. Padding with inactive variables is therefore needed for most of the sweep, as the proposal anticipates.

## 3. BoTorch 0.18.1 API check (`code/smoke_botorch_api.py`, all 7 tests PASS, 14 s)

| Item | Status |
| --- | --- |
| `PairwiseGP` + `PairwiseLaplaceMarginalLogLikelihood` + `fit_gpytorch_mll` | works |
| Likelihood | default is `PairwiseProbitLikelihood`; Bradley–Terry is `PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())` (sigmoid(f(v) − f(u)), scale fixed at 1, logit clamped to ±8) |
| `AnalyticExpectedUtilityOfBestOption` | works in design space and with `outcome_model=` |
| `qExpectedUtilityOfBestOption` | works |
| BOPE pipeline | works: `SingleTaskGP` outcomes → `PairwiseGP` on outcomes → EUBO-zeta via `FixedSingleSampleModel` → `qLogNoisyExpectedImprovement` with `LearnedObjective(pref_model)` |
| Multi-output GP | `SingleTaskGP` (m=3) and `ModelListGP` + `SumMarginalLogLikelihood` work |
| qNParEGO | no `qNParEGO` class; use `qLogNParEGO` (random weights) or `get_chebyshev_scalarization` + `qLogNoisyExpectedImprovement` for fixed weights. Both ran. |

Naming differences from the BOPE paper/tutorial: the one-sample outcome model is `botorch.models.deterministic.FixedSingleSampleModel` (the EUBO docstring still says `OneSamplePosteriorDrawModel`, which does not exist in the package).

### Offset pairwise GP for a(x) — the hard question

Reading `botorch/models/pairwise_gp.py`:
- `PairwiseGP.__init__` has **no `mean_module` argument**; it hardcodes `ConstantMean()` with frozen parameters.
- But every use of the prior mean goes through `self._prior_mean(X) = self.mean_module(X)`: the MAP gradient (`_grad_posterior_f` uses `utility − prior_mean`) and the predictive mean (`pred_mean + prior_mean(X_new)`). So assigning `model.mean_module = OffsetMean(fn)` after construction and calling `model._update(...)` gives latent f = U ~ GP(o, k) with o = g(h(x)), i.e. a = f − o ~ GP(0, k). The posterior is then over U directly (what EUBO needs); a_hat = posterior mean − o.
- **Bug-level catch:** `PairwiseLaplaceMarginalLogLikelihood.forward` computes the prior term as `0.5 f^T K^-1 f` without subtracting the prior mean. With a nonzero mean the stock MLL is wrong (measured on one fit: stock −230229.7 versus corrected −189.9), so hyperparameter fitting needs a small subclass (`OffsetMLL` in the PoC, 6 lines). The theoretical (fixed-kernel) variant needs no MLL at all.
- The MAP initial guess (win-count heuristic) ignores the offset; it still converged in all PoC fits. Warm-starting at the offset would be cleaner.
- `copy.deepcopy(PairwiseGP)` returns a model without its data (prior-only) — true for the stock model too. Do not deepcopy fitted pairwise models.
- The offset must be a function of x (the mean module is called on train and test inputs). In the algorithm that function is g_hat(h_hat(x)) from the other two models.

PoC (`code/poc_offset_pairwise.py`, 20 s CPU): 2-D, a(x) a smooth bump (amplitude 2), known offset o(x) = 2 sin(9x1) cos(7x2) + 3(x1 − x2)^2, Bradley–Terry labels on U = o + a, random pairs, logit likelihood, hyperparameters fitted. Metric: RMSE of a_hat against a on a 25x25 grid after removing the mean of each (comparisons identify a only up to a constant). Mean (sd) over 5 seeds:

| Method | 30 points, 60 comparisons | 60 points, 150 comparisons |
| --- | --- | --- |
| Offset-mean PairwiseGP | 0.422 (0.100) | 0.371 (0.087) |
| No-offset fit, offset subtracted afterwards | 1.231 (0.170) | 0.757 (0.087) |
| No-offset fit read directly as a | 0.564 (0.086) | 1.219 (0.256) |
| Predict a = 0 (reference) | 0.559 | 0.559 |

Extra single run (seed 0, 80 points, 400 comparisons): offset 0.325, no-offset-then-subtract 0.524; offset model with default (unfitted) hyperparameters 0.272. EUBO and qEUBO optimize on the offset model without changes.

Verdict: the fixed-offset mean works and beats the no-offset fit in every one of the 10 seeded runs (roughly 2–3x lower error). Recovery of a is still slow in absolute terms (0.37 against 0.56 for "a = 0" at 150 comparisons); this is one synthetic function, not evidence about BOCoDe problems. Open item not tested: an *uncertain* offset (g_hat∘h_hat with its confidence band), which is the crux of proof step 4.

## 4. Baseline code availability (web search by a sub-agent; nothing cloned or run)

| | POP-BO (Xu et al., ICML 2024) | MR-LPF (Kayal et al., ICML 2025) |
| --- | --- | --- |
| Repo | https://github.com/PREDICT-EPFL/POP-BO | https://github.com/ayakayal/BOHF_code_submission (footnote in the paper; algorithm named "BOHF") |
| License | none stated | none stated |
| Last commit | 2024-05-27 (2 commits) | 2025-05-22 (1 commit) |
| Dependencies | unpinned: numpy, CasADi + IPOPT (core `popbo/popbo.py`); GPy, SafeOpt, torch, scipy in helpers; `setup.py` uses distutils | 75 pins incl. botorch 0.10.0, gpytorch 1.11, torch 2.5.1, numpy 1.23.0, scipy 1.10.0, scikit-learn 1.2.0, wandb 0.19.1 |
| Runnable on our 3.12 env? | core probably (numpy + casadi only); GPy/SafeOpt helpers doubtful | not with its pins; likely with relaxed versions; wandb is called unconditionally |
| Fit to our setting | continuous domain, RBF/Matérn-5/2 only, per-iteration non-convex IPOPT solves | **finite grid only** (100 points on a 1-D interval in the released experiments); 200,000-step gradient descent per fit |

Sub-agent's effort estimates (not measured): MR-LPF port to PyTorch/BoTorch 1–2 person-days; POP-BO 1–2 days to wrap the existing CasADi code, 4–7 to port. Both are inside the proposal's "2–5 days each if missing". Risks: no license on either repo (redistribution; ask the authors); MR-LPF needs a candidate-set discretization to run in d = 10–100; POP-BO is sensitive to the norm bound and kernel hyperparameters. Unverified: a search snippet says a later paper (arXiv 2511.05163) reports POP-BO's code sets kernel hyperparameters per function from ground truth.
Related: MaxMinLCB code at https://github.com/lasgroup/MaxMinLCB (Apache-2.0, not inspected). No third-party reimplementation of either baseline found.

## 5. PairwiseGP fit wall time (`code/time_pairwise_fit.py`)

Logit likelihood, default ARD RBF kernel, construct + `fit_gpytorch_mll`. Worst-case layout: every comparison uses two new designs (points = 2 x comparisons). One run per cell, seed 0, CPU with 4 threads, GPU = the login node's A100 (shared: another process held 16–36 GB during the test). A warm-up fit preceded each series.

| Comparisons (points) | d=10 CPU | d=10 GPU | d=50 CPU | d=50 GPU |
| --- | --- | --- | --- | --- |
| 50 (100) | 0.27 s | 0.42 s | 0.56 s | 0.65 s |
| 100 (200) | 0.82 s | 0.72 s | 1.08 s | 1.10 s |
| 200 (400) | 5.67 s | 2.63 s | 4.15 s | 3.66 s |

Posterior at 1000 points: 0.04–0.06 s CPU, 0.005–0.008 s GPU.

Reading: at these sizes the GPU buys little (the MAP solve runs through scipy `fsolve` on CPU regardless); d barely matters; cost is driven by the number of distinct points. Rough budget (extrapolation, not measured): refitting one pairwise model after every comparison up to 200 comparisons integrates to about 5–6 minutes of fit time on 4 CPU cores, before acquisition optimization, which was not timed. Measure the full loop in week 2 before fixing the grid.

## Conflicts with the proposal

1. BOCoDe counts differ (table in section 2).
2. Trusses are single-objective; no multi-objective truss with d near 60. The "60-variable truss" example needs h built from constraints, or use MODAct (d=20) as the natural higher-d multi-objective case.
3. RE91 (named as a candidate) is stochastic; RE36/CRE25 are piecewise constant.
4. "PairwiseGP has no built-in offset" is confirmed, but the mean-module swap is enough; a custom likelihood is not needed. The stock Laplace MLL must be patched.
5. PairwiseGP defaults to probit; Bradley–Terry requires passing `PairwiseLogitLikelihood()` explicitly, including in the BOPE and qEUBO baselines if they are to match the simulated human.
6. `qNParEGO` no longer exists as a class in BoTorch 0.18.1 (`qLogNParEGO` does).
7. MR-LPF's public code is finite-arm on a 1-D grid; running it as a baseline in d >= 10 is an adaptation, not a reuse.
8. Mazda/MOPTA08 (the only very-high-d multi-objective problems) require executing unverified downloaded binaries.
