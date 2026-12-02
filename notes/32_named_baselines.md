# 32 — Named baselines: Theiner et al. (2026) and BOAP (2024), run as themselves (2026-11-30)

**Status.** Code frozen (section 6); development on RE37 only (labelled DEVELOPMENT, not evidence); predictions written before
any validation run (NAMED_LEDGER entry 3, repeated in section 7); task files for the manager in `baselines/tasks_named/`.
Nothing has been run on any other problem. Isolation: I did not open `v5_heldout*`, `v5_breadth_knownS`, `v5_K6*`, `v5_K7*`,
`analysis_heldout*` or notes ≥ 30; logs of existing methods were read only for the reproduction check (three development /
breadth logs of RE37, compared for identity) and for the task arguments. Ledger: `baselines/NAMED_LEDGER.md`.
Sources: arXiv HTML v1 of both papers, read in full; copies and text extractions in `baselines/named_papers/`.

## 1. Theiner et al., "Efficient Controller Learning from Human Preferences and Numerical Data via Multi-Modal Surrogate Models" (arXiv 2603.24138, ECC 2026)

### 1.1 As published (verified; the earlier notes were right on every point)
- **Setting (§II, eqs. 2–3).** Latent objective G seen only through pairwise preferences; an additional numerical source Ĝ
  (simulation + an approximation of the decision maker), *known and computable*, correlated with G.
- **Model (§IV-B, AR1).** g_lf: a standard GP conditioned on the numerical low-fidelity data. High fidelity
  **g_hf(ξ) = g_lf(ξ) + δ(ξ)** (eq. 23), δ a zero-mean preference GP. The AR1 coupling ρ of eq. (16) is **omitted by the
  authors** ("the scale of g_hf is negligible when conditioned only on comparative data, making ρ redundant with the scaling
  parameter of the δ-GP kernel").
- **Likelihood (eqs. 25–26).** Probit with the low-fidelity predictive uncertainty of the difference inside the noise:
  P(ξ_i ≻ ξ_j) = Φ((δ_i + E g_lf(ξ_i) − δ_j − E g_lf(ξ_j)) / √(Cov[g_lf(ξ_j) − g_lf(ξ_i)] + 2σ_n²)), σ_n a hyperparameter.
- **Inference (§III-A2, §V).** NUTS (Pyro) over the latent δ values and the hyperparameters (eq. 24); posterior predictive by
  resampling. Laplace is named in §III-A2 as the alternative.
- **Schedule and acquisitions (§III-D, §V).** Two phases: low-fidelity phase first — integrated predictive variance (IPV) for
  the first 80 low-fidelity episodes, then 20 episodes of expected improvement — then the high-fidelity phase with **EUBO**.
- **Recommendation (Fig. 3).** Maximiser of the surrogate's posterior mean.
- **Not stated:** kernel, hyperparameter priors, number of high-fidelity comparisons, initial design, IPV integration points.
- The paper also proposes an ICM variant (§IV-A); its own experiment finds AR1 "more consistent"; only AR1 is implemented.

### 1.2 Our implementation (`pmpbo/methods/theiner.py`, `named_common.py`)
| element | paper | ours | forced? |
| --- | --- | --- | --- |
| numerical source Ĝ | known | **p(h(x)) from the simulator**, p = equal-weight linear (`_lin`, no hidden information) or the hidden g (`_trueg`, oracle bound) | forced: our g is unknown |
| low-fidelity model | GP on the scalar numerical values | GP on the scalar p(h(x_i)) at the simulated designs (BoTorch SingleTaskGP with the package's outcome-GP defaults) | as paper; the existing residual baseline instead used per-outcome GPs |
| coupling | g_hf = g_lf + δ, no ρ | same; reparametrised exactly: c = 1/(√2 σ_n), δ~ = cδ ⇒ Φ((c Δμ_lf + Δδ~)/√(1 + c² v_lf)) | exact |
| likelihood | probit, eq. (26) | same (unit test: equality with eq. 26) | — |
| kernel / priors | not stated | δ~: ARD RBF with the priors of every preference model here (amplitude LogNormal(log 4, 1.5), dimension-scaled lengthscales); c: (c·sd_p)² ~ LogNormal(log 4, 1.5) as for the residual baseline | rule: our defaults |
| inference | NUTS | hyperparameters MAP (Laplace evidence + priors); latent posterior by **Expectation Propagation** at those hyperparameters | simplification (section 1.3) |
| low-fidelity phase | 100 episodes: 80 IPV + 20 EI | N_def = 2(D+1) + 50 simulations (our methods' cap): 2(D+1) common Sobol designs, IPV (BoTorch qNIPV, 512 Sobol integration points) to 80 % of N_def, LogEI for the last 20 % | count matched to ours; split as paper |
| high-fidelity phase | EUBO | all 100 comparisons by analytic EUBO over all pairs of the v2 candidate set, best 4 pairs refined by L-BFGS-B over [0,1]^(2D) | as paper |
| recommendation | argmax posterior mean | continuous argmax of c μ_lf + μ_δ~ (same optimiser settings as our methods) | as paper |
| known-S arm | — | δ~ kernel on x_S only (`theiner_ar1_knownS_*`) | for the high-d comparison |

### 1.3 Departures and their likely direction
1. **Proxy instead of a known Ĝ** (forced). `_lin`: a wrong trade-off; against the baseline where the guess is far from g.
   `_trueg`: the hidden g itself; favours the baseline beyond anything a user has.
2. **Laplace-MAP hyperparameters instead of NUTS.** Ignores hyperparameter uncertainty (narrower posterior, less exploration):
   likely against the baseline, size unknown.
3. **EP latent posterior instead of NUTS.** The first version used Laplace and failed the acceptance test on both development
   runs: under Laplace, decided answers (gap ≫ noise) carry no curvature, the tail of the difference is never truncated, and
   EUBO asked one pair 58 times (NAMED_LEDGER entries 3–4). The exact posterior (what NUTS samples) is truncated by such answers;
   EP moment-matches each probit factor and reproduces that (unit tests). Direction relative to the paper: closer to it than
   Laplace; residual difference from NUTS unknown.
4. **Simulation count** N_def instead of 100 (58–152 here); at d ≤ 7 fewer, at d = 50 more than the paper's 100.
5. **Our priors** where the paper states none (neutral by construction: identical to every method in the comparison).
6. **Number of comparisons** 100 (paper: not stated).

## 2. BOAP — "Enhanced Bayesian Optimization via Preferential Modeling of Abstract Properties" (arXiv 2402.17343, ECML PKDD 2024)

### 2.1 As published
- **Objective (§3, eq. 1; Alg. 1).** A MEASURED noisy scalar f, evaluated once per iteration (line 12); t' = d + 3 initial
  observations, budget T = 10d + 5 (A.4.1). Recommendation: best observed y (line 14).
- **Abstract properties (§3.1).** m properties ω_i, each seen only through expert pairwise preferences, each modelled by a
  rank GP (Chu & Ghahramani): prior N(0, K + σ̃²I), probit Φ((ω(x) − ω(x'))/√(2σ̃²)) (eq. 3), MAP by Newton (eq. 4), Laplace;
  hyperparameters by maximising L̄ = −½ ω_MAPᵀ(K + σ̃²I)⁻¹ω_MAP − ½ log|K + σ̃²I| − n/2 log 2π (eq. 5, "in contrast to the
  evidence maximisation of Chu & Ghahramani"); σ̃² = 0.1 (A.4.1). Preferences start with all C(t', 2) pairs of the initial
  designs and are updated each iteration "with respect to x_t".
- **Augmented GP, arm h (§3.2).** GP on x̃ = [x, μ_ω1(x), …] with μ normalised to [0, 1]; ARD SE on x; on each augmented
  dimension a spatially varying lengthscale l(x) = α σ̃_ω(x) through the Gibbs kernel (eq. 6). Signal variance 1 (outputs
  standardised), noise variance 0.1, lengthscales in [0.1, 1], α ∈ (0, 2] (§5, A.4.1).
- **Model selection (§3.3, A.4.1).** Arm f = plain GP on x. Hyperparameters by marginal likelihood on a subset of the data; the
  arm with the larger predictive likelihood on the held-out rest is used for the iteration.
- **Query rule.** Thompson sample of the chosen arm, maximised.
- **Convergence (§4).** Informal remarks only (no theorem).

### 2.2 Adaptation (`pmpbo/methods/boap.py`) — stated plainly
- **There is no measured scalar objective in our setting.** The "measured objective" is the proxy p(h(x)) of the simulated
  outcomes (`_lin`: equal-weight linear; `_trueg`: the hidden g, favourable bound), one simulation per iteration. The method
  never observes U. **Consequence (structural, not an implementation choice): a is not part of BOAP's objective.** BOAP uses
  the abstract property only as a feature of a surrogate of the measured objective, and nothing in BOAP can trade a off against
  the measured part (it would need λ and a scale for a). Its target is therefore the proxy's optimum, whose regret under U is
  the proxy-optimum floor (about 10 s for `_trueg` by construction of the tasks — the "BOPE floor").
- **The abstract property is the unmeasured quality a.** The simulated engineer answers PROPERTY comparisons — "which of these
  two designs is better on this quality alone?" — as Bernoulli(sigmoid((a(x) − a(x'))/s)), same s, same RNG stream. This is a
  **different feedback type** from our whole-design comparisons and an **easier** one for learning a (a is isolated, no g
  confound). It is the "direct elicitation" alternative a referee will raise; section 8 says what it does and does not show.
- **Budget.** 100 property comparisons. Initial block min(C(t', 2), 50): all pairs of the initial designs when they fit in half
  the budget (as the paper), else a random 50; the rest spread evenly over the iterations, each new design compared with
  randomly chosen earlier designs. Simulations: N_def = 2(D+1) + 50, the first t' = D + 3 being the first rows of the common
  Sobol design.
- **As published:** rank GP (likelihood, nugget, Newton MAP, Laplace, eq. 5 objective), Gibbs-kernel arm h, plain arm f,
  fixed signal / noise variances, bounds, model selection by held-out predictive likelihood, Thompson sampling,
  best-observed recommendation.
- **Free choices fixed by a rule (paper silent):** held-out share 20 % (random split each iteration); predictive likelihood =
  Σ log N(y_i; μ_i, σ_i² + 0.1); TS over 1,024 fresh Sobol + 256 local perturbations of the incumbent (joint sample, argmax —
  no continuous maximisation of the sample); μ_ω normalised by min/max over compared designs and a fixed 1,024-point Sobol set;
  σ̃ = posterior sd / prior sd.
- **Known-S arm** (`boap_knownS_*`): rank GP on x_S.
- **Recommendation rule.** The paper's (best observed objective). No continuous-argmax sensitivity arm: the limit is the target
  (the proxy), not the rule; an argmax of the posterior of the proxy would aim at the same proxy optimum.

### 2.3 Departures and likely direction
1. Proxy as "measured objective" (forced): fixes the floor described above; against the baseline by construction, and the
   reason it cannot be a competitive method here. With `_trueg` it is "BO on the true g∘h + a-features".
2. Property comparisons instead of design comparisons (forced by BOAP's feedback model): favours the baseline's knowledge of a.
3. Expert budget 100 instead of all pairs every iteration (the paper's simulated expert is free): against the baseline.
4. t' = d + 3 as the paper; N_def simulations instead of T = 10d + 5 (60 vs 45 at d = 4; 152 vs 505 at d = 50).
5. Lengthscale bounds [0.1, 1] kept at d = 20–50 (paper's experiments d ≤ 12): against the baseline in high d.
6. eq. (5) objective kept: with sparse comparisons it drives the rank-GP lengthscales to the upper bound 1 (unit test; seen in
   the development runs). Against the baseline's model of a; small, since a is tracked at r ≈ 0.9 on development anyway.

## 3. What each method may see
| | simulations | proxy | human answers | hidden information |
| --- | --- | --- | --- | --- |
| `theiner_ar1_lin` | h(x) at its own designs, N_def | p = mean of normalised outcomes | 100 design comparisons (U) | none |
| `theiner_ar1_trueg` | same | **the hidden g** | same | g (oracle) |
| `boap_lin` | same, N_def | as `_lin` | 100 property comparisons (a only) | none |
| `boap_trueg` | same | **the hidden g** | same | g (oracle) |
| `*_knownS_*` | same | same | same | S (the coordinates of a), as `ours_v3_knownS` |
No method sees U, s, λ or a directly (unit test with instrumented U / g / a); BOAP never asks a design or outcome comparison.

## 4. Validation on RE37 — DEVELOPMENT, selected, not evidence
Code hash 2def10121bfe58ae (frozen) unless stated; budget 100; regret in s at 100 comparisons = g∘h part + a part;
acceptance test `baselines/named_dev/acceptance_named.py`, written before the first validation run (NAMED_LEDGER entry 3).

| arm | task | seed(s) | R100 (per seed) | acceptance |
| --- | --- | --- | --- | --- |
| `theiner_ar1_trueg` | native (bump 0–3, λ 1) | 0, 1, 2 | 0.88, 0.08, 1.10 (mean 0.69) | PASS 3/3 |
| `theiner_ar1_lin` | native | 0, 1, 2 | 2.20, 0.89, 0.26 (mean 1.12) | PASS 3/3 |
| `theiner_ar1_knownS_lin` | lifted d = 20 | 0 | 2.28 = 2.09 + 0.19 | PASS |
| `theiner_ar1_knownS_trueg` | lifted d = 50 | 0, 1 | 0.98 = 0.57 + 0.41; 0.39 = 0.34 + 0.05 | **FAIL** (A1, A3 / A1) |
| `theiner_ar1_lin` (no S) | lifted d = 50 | 0 | 18.34 = 1.86 + 16.49 | **FAIL** (A1, A2) |
| `boap_trueg` | native | 0, 1 | 9.52, 7.67 (a part 10.0, 8.2) | PASS 2/2 |
| `boap_lin` | native | 0, 1 | 8.75, 8.57 | PASS 2/2 |
| `boap_knownS_trueg` | lifted d = 50 | 0 | 6.25 = 3.18 + 3.07 | PASS |
| `boap_lin` | lifted d = 50 | 0 | 14.45 = 3.20 + 11.25 | PASS |
| `theiner_ar1_trueg`, Laplace version | native | 0, 1 | 2.38, 1.08 | FAIL (repaired, section 1.3 item 3) |

Reference only (read from DEV_LEDGER entry 7b / notes/26, not rerun): on the native task `ours_v2_beta1` 0.12, `pbo_v2_beta1`
0.34 (seeds 0–4); at d = 50 `ours_v3_knownS` 0.30 ± 0.07 (10 seeds).

**Reading.** (1) Theiner's AR1 with EP is healthy on the native task and close to our methods' level with the true g (0.69 s
vs 0.12 s, 3 seeds), slower with the linear guess. (2) At d = 50 with S known and the true g it reached 0.98 / 0.39 s — near
`ours_v3_knownS`'s 0.30 — but its traces fail the pre-written test: EUBO spends many comparisons on single-coordinate pairs, and
in one run ≈ 50 comparisons on one pair whose uncertainty is pure low-fidelity variance, which eq. (26) makes irreducible by
comparisons. That is the published model at a setting the paper did not test (152 simulations in 50 dimensions), not a coding
defect; the repair allowance was already spent; criteria and code are unchanged. Without S at d = 50 the 50-lengthscale residual
never moves x_S (a part 16.5 s). (3) BOAP behaves as its structure dictates: the rank GP learns a well from property comparisons
(test-set correlation 0.83–0.94; 0.55 at d = 50 without S), and the method still converges to the optimum of its measured
objective, which does not contain a — regret 6–14 s, rising during the run as the optimiser homes in on the proxy optimum.
(4) Compute: Theiner 118–309 CPU-s per run (the low-fidelity IPV phase dominates at d = 4), ≤ 0.92 GB at d = 20–50 (1.2–1.8 GB
in the first native run of a process); BOAP 11–30 s, ≤ 0.57 GB.

**Health of the acceptance criteria themselves.** A1/A2 (sup-norm > 0.9) were inherited from DEV_LEDGER entry 16, where they
caught extreme pairs of the plausible-set engines; under EUBO at d = 50 they also fire on pairs that differ in one coordinate
flipped 0 ↔ 1. I did not change them after seeing this. A reader who judges the d = 50 Theiner traces acceptable on the
diagnosis (NAMED_LEDGER entry 7) can run the separate Theiner held-out file; the decision is the manager's.

## 5. Settings fixed by a rule, and tries
| setting | value | rule | tries on development |
| --- | --- | --- | --- |
| Theiner: IPV share | 0.8 | paper (80 of 100) | 0 |
| Theiner: N_def, initial design | 2(D+1) + 50, common Sobol | our methods' cap / initial design | 0 |
| Theiner: IPV integration points | 512 Sobol | a priori | 0 |
| Theiner: EUBO candidate set / refined pairs | v2 set / 4 pairs, 50 L-BFGS iterations | package acquisition defaults | 0 |
| Theiner: priors of δ~, c | our defaults; residual baseline's c prior | stated rule | 0 |
| Theiner: latent posterior | Laplace → **EP** | one repair of a trace defect (entries 3–4) | 2 (Laplace, EP) |
| BOAP: σ̃², noise, bounds, t' | 0.1, 0.1, [0.1, 1], (0, 2], d + 3 | paper | 0 |
| BOAP: initial pairs, partners | min(C(t',2), 50), random earlier designs | a priori | 0 |
| BOAP: held-out share, TS set, normalisation | 20 %, 1,024 + 256, min/max on compared + 1,024 Sobol | a priori | 0 |
Nothing was tuned on regret. The only change made after a run is the EP repair, triggered by the acceptance test.

## 6. Code, tests, freeze
- `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named` = `v5_R3` + `pmpbo/methods/{named_common,theiner,boap}.py`, an
  appended registration block in `methods/__init__.py` (8 names; refuses collisions), `pmpbo/tests/test_named.py`, and one
  statement of `tests/test_methods.py` (its pilot-engine parametrisation also leaves out the new names). Nothing else differs
  (`diff -rq`). **Code hash `2def10121bfe58ae`** (v5_R3: e450d3c649c72ddc); write permission removed.
- Existing methods unchanged: `ours_v3_knownS` (152 queries), `pbo_v3_knownS` (100) and `ours_v2_beta1` (133) rerun from the copy
  reproduce their logged runs (`v5_R3_dev`, `suite_breadth`; RE37 native, seed 0) query by query and checkpoint by checkpoint.
- Tests: full suite 126 passed (27 new: likelihood = eq. 26, AR1 coupling without ρ, evidence gradient, EP exactness and the
  recorded failure, EUBO, rank-GP recovery and label orientation, property comparisons depend on a alone, Gibbs kernel,
  recommendation rule, budgets, determinism, information access with instrumented U / g / a).

## 7. Predictions (written in NAMED_LEDGER entry 3 before any validation run; not revised)
"Ours" = `ours_v2_beta1` on native tasks, `ours_v3_knownS` on held-out cells; D_p = per-problem mean paired difference
(baseline − ours), problems as units.
- **N1** `theiner_ar1_trueg`, native, R100: |D_p| < 0.3 on ≥ 5 of 8 problems; R20: D_p ≤ −0.5 (baseline ahead) on ≥ 5 of 8.
- **N2** `theiner_ar1_lin`, native, R100: behind ours by ≥ 0.3 on ≥ 4 of 8 problems.
- **N3** `boap_*`: mean R100 ≥ 5 s on ≥ 20 of 24 native tasks; ours better by ≥ 3 s on ≥ 7 of 8 problems; known-S − plain
  |difference| < 1 s pooled.
- **H1** held-out d = 50: `theiner_ar1_knownS_trueg` − ours ≥ +1 s pooled over the five dimension-test problems; `_knownS_lin`
  − ours ≥ +2 s. (Development, written after the runs: H1 for `_trueg` looks doubtful — 0.98 / 0.39 vs ours 0.30.)
- **H2** held-out, every cell: `boap*` − ours ≥ +5 s pooled at each d.
- What would count against our method: N1 failing with Theiner ahead at R100 on ≥ 4 problems, or H1 with Theiner-trueg within
  0.5 s of ours at d = 50.
- Development check of N2's companion bound (native dev R100 ≤ 1.0 trueg / ≤ 2.0 lin): `_trueg` 0.69 holds; `_lin` 1.12 holds.

## 8. What these baselines do and do not show (for the paper)
- **Theiner (`_trueg`)** is the strongest form of "known numerical proxy + preference-learned residual" as its authors define it;
  with the true g it is a favourable bound no user has. If it ties ours, what is supported is the additive measured +
  unmeasured structure (credited to Theiner et al.), not learning g. `_lin` shows the cost of a guessed trade-off.
- **BOAP / direct elicitation.** BOAP elicits a cleanly (r ≈ 0.9 on development) and still cannot use it, because its target is
  the measured objective. That answers "why not ask the engineer about a directly?" only for BOAP's way of using the answers. A
  method that elicits a by property comparisons AND learns the trade-off between a and the measured part would need
  comparisons of whole designs (or λ); that is not BOAP and is not run here. Say this in the paper rather than claiming that
  direct elicitation is useless.
- Both are simplified: Laplace-MAP hyperparameters + EP instead of NUTS (Theiner); a fixed proxy instead of a measured
  objective (BOAP). Section 1.3 and 2.3 list each departure with its likely direction.

## 9. Task files (for the manager)
Driver: `/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named TAG FILE`.
Files in `baselines/tasks_named/` (generator `make_named_tasks.py`, estimates `estimates.json`). Engineering problems only.

| file | content | runs | core-h (est.) | wall at NPAR = 126 | output |
| --- | --- | --- | --- | --- | --- |
| `N_native.tasks` | `theiner_ar1_{lin,trueg}`, `boap_{lin,trueg}` × 24 frozen native breadth tasks × seeds 0–19 | 1,920 | 58 | ≈ 28 min; allow 45 | `prefbo_runs/suite_named/` |
| `N_heldout.tasks` | `boap_{lin,trueg}`, `boap_knownS_{lin,trueg}` × 23 held-out cells × seeds 0–9 | 920 | 10 | ≈ 5 min; allow 15 | `prefbo_runs/v5_named/` |
| `N_heldout_theiner_FAILED_ACCEPTANCE.tasks` | `theiner_ar1{,_knownS}_{lin,trueg}` × 23 cells × seeds 0–9 — **only on the manager's decision** (section 4) | 920 | 82 | ≈ 39 min; allow 60 | `prefbo_runs/v5_named/` |

Measured per run (RE37, one thread, login node): Theiner 118–187 CPU-s at d = 4, 160 at d = 20, 147–309 at d = 50; peak
0.84–0.92 GB at d = 20–50 and 1.2–1.8 GB at d = 4; BOAP 11–14 s (d = 4), 28–30 s (d = 50), ≤ 0.57 GB. Not measured: other
problems, m > 2, d = 10. NPAR = 126 is safe in memory (≤ 2 GB × 126). The known-S arms need a = bump (all 23 held-out cells);
the 3 held-back native tasks get only the plain arms. The `knownS` BOAP arms and `boap_knownS_lin`, `theiner_ar1_trueg` (no S)
and `theiner_ar1_knownS_lin` at d = 50 were not run on development (compute) — limitation.

## 10. Limitations
1. Few development seeds (2–3 per arm and cell; one at d = 20); the d = 50 Theiner verdict rests on three runs.
2. Theiner's inference is not NUTS; the EP repair was made after seeing a failing trace (one try, for a defect, not on regret).
3. BOAP's floor is structural; its result says little about the quality of the implementation beyond the health checks.
4. The acceptance criteria A1/A2 are partly mis-specified for EUBO at d = 50 (section 4); they were kept as written.
5. Login-node timings; no measurement on other problems.
