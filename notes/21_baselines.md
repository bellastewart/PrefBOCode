# 21 — Additional baselines: protocol, reference numbers and predictions (2026-11-30)

**Status.** Written before any of these baselines was run on any frozen breadth task. What exists at the time of writing: the code, its tests, smoke runs on the development task only (RE37, `bump` a on coordinates 0–3, λ = 1 — not a breadth task), task-level reference numbers computed from the hidden functions, and task files. Nothing has been submitted; the manager runs the node jobs. All methods below are **our own implementations and adaptations**; no third-party code is used and none of them is the code of the cited papers.

**Code.** `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines/` = the reviewed snapshot `v2_584c521_suite` plus one new module `pmpbo/methods/baselines.py`, one new test file `pmpbo/tests/test_baselines.py`, 13 lines appended to `pmpbo/methods/__init__.py` that register the new names (the registration refuses a name that already exists), and one changed statement in the existing test file `pmpbo/tests/test_methods.py` (section 8). No other file differs (`diff -r`). Because the package hash covers every source file, logs from this copy carry a new `code_version` (section 8); existing methods rerun from this copy reproduce their logged queries exactly (section 8).

**What I had seen of the breadth results when fixing the settings below.** One log (`ours_v2_beta1`, task 1, seed 0), opened to read the log schema; its regret curve was printed with it. Nothing was chosen from it. No other breadth result was read, and notes/19 covers E1–E5 only.

## 1. Common rules (every method in this note)

- Same simulated engineer (`pmpbo.human.Human`, same seed stream), same noise scale s, same scoring (`Scorer`), budget 100 human comparisons, recommendation scored every 10 comparisons, seeds 0–19, one thread.
- **Simulations.** The common allowance is N_def = 2(d + 1) + 50 (the cap of the existing simulator methods at budget 100). "Generous" arms get N_gen = 4 × N_def, spent as 4 × the initial Sobol designs and then rounds of q = 4, so the number of model refits is the same as in the default arm. The factor 4 was fixed before anything was run, as a round factor that should keep a stage-1 run within tens of minutes; it was not measured at full budget (section 9). Every log reports N_S per checkpoint and in `counts`.
- **Hyperparameters.** Wherever a design-duel model is used it is the reviewed Laplace duel GP of the v2 methods (`laplace.PairModel`, plain ARD kernel on the design, the same priors and two-start fit as `pbo_v2_beta1`). Outcome GPs are the package's `fit_outcome_model`. Confidence width β = 1, the value fixed for all v2 methods in notes/13. Acquisition optimiser settings are the package defaults (4 restarts, 128 raw samples, 64 MC samples).
- **No tuning.** Every free setting was fixed by a rule stated here. Nothing was tuned on the development task: the smoke runs there were used to check that the code runs and to measure time. No setting was changed after a smoke run (section 8 lists what the smoke runs showed).
- **Arms are method names.** The log file name contains the method name but not the simulation budget, so every arm is its own registered method; no arm is expressed through `--n-init-sim` (which would also relabel the method in `suite/analyze.py`).
- **Log schema.** Same top-level fields as the v2 engine, including the audit fields (`code_version`, `outcome_ranges`, `x_opt`, `refs`, per-checkpoint `hyper`), plus `baseline_settings` (the arm's settings as used). `method.beta` is logged as 1.0.

## 2. B1 `mobo_then_pick` — multi-objective BO on the measured outcomes, then the engineer picks from the front

**Definition.** Stage 1, no human: 2(d + 1) Sobol designs (the same designs every simulator method starts from), then sequential qLogNEHVI (BoTorch `qLogNoisyExpectedHypervolumeImprovement`) on the outcome GPs until N_S simulations are used; reference point by BoTorch's `infer_reference_point` on the current non-dominated outcomes, recomputed every round. For m = 1 the acquisition is qLogNEI on the single outcome. For m ≥ 4 (RE61 only) it is BoTorch's `qLogNParEGO` with a fresh random Chebyshev scalarisation per simulation, because the hypervolume acquisition with five objectives was too slow to use (section 8). Stage 2: the candidate set F is the set of non-dominated **simulated** designs. The engineer compares whole designs of F (design comparisons, so a is felt). Model: duel GP over the designs with the comparisons asked so far. Pair: the v2 rule restricted to F — plausible-optimal set {x ∈ F : μ(x) − μ(x̂) + β·sd(x, x̂) ≥ 0}, then the pair of that set with the largest posterior variance of the difference. Recommendation at every checkpoint: the candidate with the largest posterior mean.

**Why a GP over the finite set and not a dueling-bandit rule.** With 100 noisy answers and 15–250 candidates a rule that treats candidates as unrelated arms cannot rank them; a model that shares information between nearby designs can. The GP is also the matched model of `pbo_v2_beta1`, so B1 differs from preference-only BO only in where its candidates come from. No bandit arm is run.

**Interleaving (decision).** Main arm: **front first** — all simulations before the first comparison. Reasons: stage 1 uses no human information, so delaying a simulation cannot help it; simulations need no human time; and it is the workflow as practised. This is favourable to the baseline at early checkpoints: it has all N_S simulations at comparison 10, when the existing simulator methods have used at most 2(d + 1) + 5. Declared sensitivity arm `mobo_then_pick_sched`: the same method with simulations arriving on the common schedule (2(d + 1) first, then one qLogNEHVI simulation after every second comparison; F is refreshed after each; comparisons with designs that have left the front stay in the model). It answers whether an early-checkpoint or AUC advantage of B1 comes from the timing of simulations.

**What it may see.** Simulated outcomes h(x) at its own designs; answers to design comparisons between designs of F. Never g, a, λ, s, U, and no outcome comparison.

**Arms.** `mobo_then_pick` (N_def, front first; main), `mobo_then_pick_gen` (N_gen; main, "simulations are cheap"), `mobo_then_pick_sched` (sensitivity).

**Known degenerate case.** With one measured outcome (task 4, RE21, m = 1) the front is a single design: nothing can be asked, the human budget is unused (N_D = 0 in the log; `n_human` on the checkpoints is then the slot on the common axis) and the recommendation is that design. This is what the workflow gives there and it is reported as such.

## 3. B2 `bope_then_pick` — BOPE, then a screening of its top-k by design comparisons

**Definition.** Stage 1: the existing `bope` method, unchanged (the pilot engine with kind `bope` is driven for the first n_O comparisons; its queries are identical to a `bope` run with the same seed — tested). At the hand-over the rest of the common simulation allowance is spent with BOPE's own rule (qLogNEI with the learned objective), so N_S equals BOPE's. Stage 2: k candidates = the designs with the highest posterior mean of ĝ(ĥ(x)), **made diverse by a minimum separation**: candidates are accepted greedily in decreasing order of ĝ(ĥ(x)) from a pool (the BOPE recommendation, 8,192 Sobol designs, 8,192 Sobol designs in a box of half-width 0.25 around the recommendation, all simulated designs), a design being accepted when its sup-norm distance to every accepted one is at least 0.1. The remaining 100 − n_O comparisons are design comparisons among the k candidates with the finite-set rule of B1; recommendation = candidate with the largest posterior mean (before the first design comparison: the BOPE recommendation, which is candidate 1).

**Settings and the rules that fixed them.**
- **Split 50/50** (n_O = 50, n_D = 50): the package's default share for every two-phase method (`frac_outcome = 0.5`). Declared sensitivity arm `bope_then_pick_o20`: n_O = 20, n_D = 80. Reason for that direction: in E1–E5 the joint method asked 1–16 outcome comparisons of 60, so if a split helps the baseline it is the one with fewer outcome comparisons.
- **k = 10**: with 50 design comparisons this is 5 per candidate on average (10 per candidate if each is in a pair), the least with which a 30 %-error judge can separate candidates; fixed before the reference numbers for k were computed.
- **Separation 0.1 in sup norm**: "differs by at least 10 % of the range in at least one design variable" — the smallest difference I would call a different design. Without a separation the k best designs are copies of the first and the screening is empty. The reference numbers report 0.05 and 0.2 next to it; no method arm is run for them.
- The screening model has no prior mean from BOPE: the k candidates are by construction close in ĝ∘ĥ, and a prior mean of ĝ(ĥ(x)) would turn the method into the offset model (`ours_two_phase`), which is not "a final screening step".

**What it may see.** Stage 1 as BOPE (simulations, outcome comparisons). Stage 2: answers to design comparisons among its k candidates.

## 4. B3 `residual_two_phase` — numeric proxy plus a preference-learned residual, in two phases (our adaptation)

**Sources (methods sections read on arXiv).** Theiner et al., arXiv 2603.24138: two "fidelities" — numerical observations of a low-fidelity objective, and pairwise comparisons. Their favoured model (AR1): a GP g_lf is fitted to the numerical data first; the preference model is g_hf = g_lf + δ with δ a zero-mean GP (the AR1 scale ρ is dropped as redundant with δ's kernel scale); probit likelihood whose variance adds the predictive variance of g_lf; inference by MCMC (NUTS). Phases: 100 numerical evaluations (80 chosen by integrated posterior variance, 20 by expected improvement), then comparisons chosen by EUBO; recommendation = maximiser of the surrogate's posterior mean. Kernel, hyperparameter priors and the number of comparisons are not stated. Cercola et al., arXiv 2511.04751: GLISp (RBF surrogate fitted by a QP on preference constraints) with a penalty pulling the surrogate at the sampled points towards a hypothesis f_hp(x) = Σ w_r J_r(x) of computable descriptors J_r, **with the weights w learned jointly**; candidate against incumbent; hyperparameters by cross-validation; noise-free synthetic user.

**Our analogue.** Phase 1, no human: all N_def simulations — 80 % Sobol designs (the first 2(d + 1) are the common initial designs), then 20 % by qLogNEI on the proxy through the outcome GPs. Phase 2: 100 design comparisons. Latent utility f(x) = c·p(ĥ(x)) + δ(x): p a **given** scalar proxy of the measured outcomes, ĥ the outcome-GP mean, δ a zero-mean duel GP on the design (ARD, v2 priors), c > 0 a scale fitted with δ's hyperparameters on the Laplace evidence. Recommendation: maximiser of the posterior mean over the design space (as in the paper), with the v2 engine's candidate sets.

**Every place where our setting forces an adaptation.**
1. **Unknown g.** Both papers assume the numeric objective is known or computable. Ours is not: the engineer's trade-off g is hidden. Two versions, as asked: (i) a fixed guessed scalarisation; (ii) the **true g** as proxy (`…_trueg`), which no real user has — the arm most favourable to the baseline, labelled `proxy_uses_true_g` in its logs.
2. **Which guess.** Main guess: equal-weight **linear** (`…_lin`, p(y) = mean of the normalised outcomes). The equal-weight Chebyshev guess (`…_cheb`) is a sensitivity arm, because on the 8 chebyshev tasks the hidden g *is* the equal-weight augmented Chebyshev function (up to its smoothing), so there the "guess" is the truth and the arm is a second true-g arm.
3. **Scale between proxy and preferences.** The papers' proxy and preference model live on one scale (Theiner: a noise parameter; Cercola: learned weights). Our methods never see s, so the proxy enters as c·p with c learned. Prior on c: the proxy component gets the amplitude prior of every other latent component, (c·sd_p)² ~ LogNormal(log 4, 1.5) with sd_p the standard deviation of the proxy over the method's own simulations. A proxy that disagrees with the answers is scaled down by the fit, though not removed: the residual can absorb it (tested: a wrong-sign proxy ends below the prior median of c).
4. **Proxy model.** The papers fit a GP to scalar numeric values. We model the outcomes (one GP each, as every simulator method here) and apply p to the GP mean: more accurate for a Chebyshev-type p and the same outcome model as ours.
5. **Likelihood and inference.** Logit likelihood (the simulated engineer is logistic; the matched likelihood) and Laplace with MAP hyperparameters, as every v2 method, instead of probit + NUTS. The proxy GP's predictive variance is not added to the likelihood; it enters the plausible set as the simulation-variance term, as in the v2 engine.
6. **Pair rule.** Main arms use the v2 rule (plausible set, β = 1, max-variance pair), because notes/13 found that EUBO under this likelihood keeps asking decided pairs and notes/12/15 warn against comparing methods across unequal query rules. The papers' EUBO is run as declared sensitivity arms (`…_lin_eubo`, `…_trueg_eubo`; EUBO over the same candidate sets).
7. **Exploration in phase 1.** Sobol designs stand in for the integrated-posterior-variance design.
8. **Budget.** All simulations up front (as in the paper); same N_def as the other simulator methods; all 100 comparisons are design comparisons.

**How it differs from what the codebase already has.** `ours_v2_offset` / `ours_two_phase` learn ĝ from outcome comparisons in phase 1 (already on the latent scale), freeze it, and learn a residual with ĝ(ĥ(x)) as prior mean. B3 asks no outcome comparison, is *given* its proxy, learns one scale for it throughout phase 2, and runs all simulations first. The joint method learns g and a together from both comparison types with simulations chosen adaptively.

**What it may see.** Simulations; design comparisons; the formula of p (for `…_trueg`: the hidden g itself).

**Arms.** Main: `residual_two_phase_lin`, `residual_two_phase_trueg`. Sensitivity: `residual_two_phase_cheb`, `residual_two_phase_lin_eubo`, `residual_two_phase_trueg_eubo`. No generous-simulation arm.

## 5. Reference baselines requested by the manager

**R1 `random_then_pick`.** N Sobol designs (`sobol(N, d, seed)`; N_def, and N_gen as `random_then_pick_gen`) are simulated; the engineer picks among **all** of them with the finite-set rule of B1. The only difference from B1 is the candidate set (random designs against the front), so B1 − R1 is what the multi-objective search contributes. The simulated outcomes are counted but not used.

**R2 `fixed_weight_mobo`.** No human. BO of a fixed equal-weight scalarisation of the outcomes (qLogNEI on the outcome GPs with the scalarisation as objective; augmented Chebyshev with ideal point 1, the ParEGO form), N_def simulations; recommends the best simulated design under the scalarisation. Its regret is written at every checkpoint as a flat reference (human cost zero; N_O = N_D = 0). I chose the fixed equal-weight scalarisation over qLogNParEGO because ParEGO's random weights approximate the whole front and would still need a rule to pick one design, which is again a fixed scalarisation. Arms: `fixed_weight_mobo` (Chebyshev), `fixed_weight_mobo_lin` (linear), `fixed_weight_mobo_gen` (Chebyshev, N_gen). **On the 8 chebyshev tasks the Chebyshev arm optimises the true g∘h** (see B3, item 2), i.e. it is BOPE's limit without a single question; read it with the linear arm.

**Not implemented (related work only; manager's decision).**
- *Preferential multi-objective BO (Astudillo et al. 2024).* There every objective is latent and observed only through pairwise preferences, and the goal is the Pareto front of those latent objectives. In our setting the outcomes are measured by the simulator and one design is wanted, so the method would have to ignore the simulator and has no counterpart of the unmeasured part; it answers a different question.
- *BOAP (objective measured; preferences assist the surrogate).* There the objective itself is evaluated numerically and expert preferences about unmeasured abstract properties only shape the surrogate of that measured objective. In our setting the quantity to optimise, U, is never measured — the preferences *are* the objective signal — so BOAP has no target to regress on.

## 6. Task-level reference numbers (hidden functions only; computed before any run)

Scripts and outputs: `baselines/reference_numbers.py` (first pass), `baselines/reference_refine.py` (second pass), `baselines/stage1_fronts.py` (fronts produced by the stage-1 code; simulations only, no comparison), `baselines/reference_numbers.{json,csv,md}`. All numbers are regrets in noise scales s. N_def = 2(d + 1) + 50 (58–66), N_gen = 4 N_def (232–264).

**Definitions.**
- **BOPE floor, corner**: the existing numbers of the logs (`refs`).
- **r1, Pareto floor of B1**: U* − max U over designs on the front of the measured outcomes. Four estimates, because "on the front" is not a sharp notion at these budgets:
  - *x\* dom.*: the largest amount by which some design improves **every** measured outcome over the optimum x* of U, in normalised outcome units (maximisation of the smallest improvement from x* and from the best points of a 2¹⁵ Sobol sample). 0 means x* is on the front and the floor is 0.
  - *r1 sample*: best U in the non-dominated subset of 2¹⁷ Sobol designs plus x*. A sampled "front" is a thick shell around the true one, so this is **optimistic** (too low); it is 0.0 where the sample could not show that x* is dominated.
  - *r1 proj.*: best U among designs obtained by moving x* and the 20 best sampled designs onto the front (maximise the smallest outcome improvement). These designs are on the front, so this is an **upper bound** on the true-front floor.
  - *r1 MOBO N_def*: floor of the front the stage-1 code actually produces with N_def simulations (seed 0; **9 of 24 tasks only**: RE37, RE61, RE41 — compute limit). No stage-1 front was computed for N_gen.
  - *r1 Sobol front*: floor of the non-dominated subset of the N Sobol designs `sobol(N, d, seed)`, mean over seeds 0–19 (a front made of random designs).
- **R1, floor of `random_then_pick`**: U* − max U over all N Sobol designs of the seed — the designs the method will use, so this is exact per seed; mean (and worst seed) over seeds 0–19.
- **r2, top-k floor of B2**: U* − max U over the k best designs by the **true** g∘h, diversified exactly as B2 does it, from the pool B2 builds (the maximiser of g∘h in the place of the BOPE recommendation; x* is not in the pool). k ∈ {5, 10, 20} at separation 0.1; k = 10 at separations 0.05 and 0.2.
- **r3**: regret under U of the proxy's own optimum: equal-weight linear, equal-weight Chebyshev (also the reference for R2), true g (= BOPE floor). For B3 this is where the method starts, not a floor: its residual can represent any utility.

| # | task | d | m | BOPE floor | corner | x* dom. | r1 sample | r1 proj. | r1 MOBO N_def | r1 Sobol front def / gen | R1 N_def mean; worst seed | R1 N_gen mean | r2 k = 5 / 10 / 20 | r2 k = 10, sep 0.05 / 0.2 | r3 lin / cheb |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | RE37 cheb bump | 4 | 2 | 10.0 | 20.1 | 0.076 | 4.8 | 7.1 | 6.8 | 3.6 / 3.9 | 2.2; 4.0 | 1.1 | 6.8 / 5.4 / 5.4 | 6.1 / 5.6 | 20.6 / 5.8 |
| 2 | RE37 ttm bump | 4 | 2 | 10.0 | 16.0 | 0.068 | 4.3 | 5.9 | 5.9 | 3.1 / 3.2 | 2.3; 5.6 | 1.4 | 9.2 / 8.9 / 6.2 | 9.1 / 4.9 | 16.5 / 5.3 |
| 3 | RE37 prio bump | 4 | 2 | 10.0 | 10.0 | 0.129 | 4.4 | 7.1 | 6.7 | 2.3 / 2.2 | 1.1; 2.3 | 0.6 | 10.0 / 7.7 / 6.5 | 8.7 / 5.2 | 10.1 / 5.6 |
| 4 | RE21 cheb bump | 4 | 1 | 10.0 | 5.6 | 0.299 | 10.0 | 10.0 | – | 9.0 / 8.2 | 1.4; 2.7 | 0.9 | 7.5 / 5.8 / 3.8 | 7.8 / 3.9 | 10.0 / 10.0 |
| 5 | RE35 cheb bump | 7 | 2 | 10.3 | 3.9 | 0.003 | 1.0 | 1.3 | – | 2.5 / 2.6 | 2.1; 3.2 | 1.4 | 10.2 / 10.2 / 7.6 | 10.3 / 5.8 | 10.3 / 10.3 |
| 6 | RE35 ttm bump | 7 | 2 | 10.3 | 4.3 | 0.138 | 1.4 | 2.1 | – | 2.3 / 2.4 | 1.7; 2.9 | 1.1 | 10.3 / 10.2 / 7.5 | 10.3 / 10.0 | 10.7 / 9.6 |
| 7 | RE35 prio bump | 7 | 2 | 10.1 | 3.9 | 0.004 | 1.0 | 1.2 | – | 2.5 / 2.4 | 2.1; 2.8 | 1.5 | 10.3 / 10.0 / 7.4 | 10.0 / 5.5 | 10.1 / 10.1 |
| 8 | RE61 cheb bump | 3 | 5 | 10.0 | 17.8 | 0.014 | 1.3 | 2.9 | 3.4 | 0.9 / 0.4 | 0.9; 1.8 | 0.4 | 6.8 / 5.9 / 3.8 | 7.7 / 0.9 | 11.3 / 8.9 |
| 9 | RE61 ttm bump | 3 | 5 | 10.0 | 22.2 | 0.020 | 1.5 | 2.5 | 2.6 | 0.9 / 0.5 | 0.9; 1.7 | 0.5 | 5.6 / 5.6 / 3.2 | 7.3 / 1.7 | 8.7 / 6.7 |
| 10 | RE61 prio bump | 3 | 5 | 10.0 | 7.7 | 0.010 | 0.2 | 0.9 | 1.0 | 0.6 / 0.2 | 0.6; 0.9 | 0.2 | 6.2 / 4.9 / 3.9 | 6.6 / 1.6 | 4.6 / 3.6 |
| 11 | RE33 cheb bump | 4 | 2 | 10.0 | 10.0 | 0.317 | 7.3 | 8.1 | – | 3.5 / 4.5 | 0.6; 0.9 | 0.3 | 8.6 / 7.5 / 6.1 | 8.6 / 5.1 | 10.0 / 10.0 |
| 12 | RE33 ttm bump | 4 | 2 | 10.0 | 9.5 | 0.300 | 8.2 | 9.0 | – | 3.5 / 4.3 | 0.6; 1.1 | 0.3 | 7.1 / 4.1 / 3.9 | 6.5 / 4.1 | 10.0 / 10.0 |
| 13 | RE33 prio bump | 4 | 2 | 10.0 | 8.1 | 0.360 | 7.6 | 9.7 | – | 3.4 / 4.3 | 0.7; 1.1 | 0.4 | 7.0 / 7.0 / 5.8 | 7.7 / 4.5 | 10.0 / 10.0 |
| 14 | RE41 cheb bump | 7 | 3 | 10.0 | 15.3 | 0.053 | 1.4 | 4.5 | 4.9 | 5.0 / 3.7 | 4.9; 7.7 | 3.4 | 8.6 / 6.3 / 6.2 | 8.3 / 8.3 | 53.1 / 10.0 |
| 15 | RE41 ttm bump | 7 | 3 | 10.0 | 10.2 | 0.051 | 0.0 | 3.1 | 3.4 | 5.2 / 3.2 | 5.1; 9.2 | 3.2 | 7.7 / 7.4 / 5.2 | 7.7 / 4.4 | 30.8 / 10.0 |
| 16 | RE41 prio bump | 7 | 3 | 10.0 | 5.1 | 0.015 | 0.0 | 1.0 | 3.2 | 3.1 / 2.2 | 2.9; 4.0 | 2.1 | 10.0 / 10.0 / 7.4 | 10.0 / 5.4 | 29.2 / 3.4 |
| 17 | RE34 cheb bump | 5 | 2 | 10.0 | 10.0 | 0.117 | 3.2 | 6.6 | – | 5.9 / 4.6 | 4.1; 6.6 | 3.1 | 7.8 / 5.6 / 4.4 | 7.1 / 3.5 | 10.0 / 10.0 |
| 18 | RE34 ttm bump | 5 | 2 | 10.0 | 4.2 | 0.100 | 0.9 | 2.0 | – | 3.0 / 2.5 | 2.5; 4.2 | 1.9 | 5.8 / 4.5 / 4.5 | 5.8 / 2.0 | 4.2 / 3.9 |
| 19 | RE34 prio bump | 5 | 2 | 10.0 | 10.8 | 0.114 | 4.3 | 6.6 | – | 5.8 / 4.8 | 4.2; 6.6 | 3.2 | 5.7 / 4.6 / 3.4 | 6.5 / 3.6 | 10.8 / 10.0 |
| 20 | RE42 cheb hb | 6 | 3 | 10.0 | 4.6 | 0.012 | 1.6 | 7.0 | – | 5.4 / 3.5 | 4.3; 6.4 | 2.9 | 7.1 / 6.4 / 3.7 | 7.3 / 4.1 | 32.8 / 10.0 |
| 21 | RE42 ttm hb | 6 | 3 | 10.0 | 8.2 | 0.012 | 0.0 | 12.3 | – | 7.6 / 5.5 | 5.7; 8.1 | 4.3 | 9.5 / 2.9 / 2.1 | 8.6 / 0.2 | 45.7 / 3.9 |
| 22 | RE42 prio hb | 6 | 3 | 10.0 | 3.9 | 0.009 | 0.0 | 4.7 | – | 4.7 / 3.2 | 4.4; 6.7 | 3.1 | 7.8 / 5.7 / 5.6 | 7.7 / 5.7 | 10.0 / 2.1 |
| 23 | RE42 ttm bump | 6 | 3 | 10.0 | 15.9 | 0.016 | 0.0 | 31.8 | – | 9.8 / 6.0 | 6.4; 8.7 | 4.7 | 7.3 / 6.0 / 4.4 | 7.3 / 2.1 | 39.8 / 6.1 |
| 24 | RE42 prio bump | 6 | 3 | 10.0 | 6.4 | 0.016 | 0.0 | 11.8 | – | 5.2 / 3.0 | 4.6; 6.3 | 2.9 | 9.3 / 7.9 / 7.0 | 8.9 / 5.0 | 10.0 / 2.5 |

**Number of tasks by floor class.**

| reference | < 1 s | 1–3 s | ≥ 3 s |
| --- | --- | --- | --- |
| BOPE floor; best corner | 0 | 0 | 24 |
| B1: r1 sample front (optimistic) | 9 | 6 | 9 |
| B1: r1 projected front (upper bound) | 2 | 6 | 16 |
| B1: r1 of the stage-1 front, N_def (9 tasks, 1 seed) | 0 | 2 | 7 |
| B1: r1 Sobol front, N_def / N_gen | 3 / 3 | 5 / 6 | 16 / 15 |
| R1: best of N_def / N_gen Sobol designs | 6 / 8 | 9 / 9 | 9 / 7 |
| B2: r2, k = 5 / 10 / 20 (separation 0.1) | 0 / 0 / 0 | 0 / 1 / 1 | 24 / 23 / 23 |
| B2: r2, k = 10, separation 0.05 / 0.2 | 0 / 2 | 0 / 4 | 24 / 18 |
| B3, R2: proxy's own optimum, lin / cheb / true g | 0 / 0 / 0 | 0 / 2 / 0 | 24 / 22 / 24 |

**What the numbers say.**
1. **The measured front does not contain the optimum on most tasks.** x* is dominated by 5–36 % of the outcome range on 13 tasks (RE37, RE21, RE33, RE34, RE35-ttm, RE41 cheb/ttm) and by 0.3–2 % on 11 (RE35 cheb/prio, RE61, RE41-prio, RE42). Where measured, the front produced by stage 1 has a floor close to the projected-front bound (RE37: 6.8, 5.9, 6.7 against 7.1, 5.9, 7.1; RE41: 4.9, 3.4, 3.2 against 4.5, 3.1, 1.0; RE61: 3.4, 2.6, 1.0 against 2.9, 2.5, 0.9), not to the optimistic sample value. I therefore use *r1 proj.* as the working floor of B1.
2. **The better stage 1 finds the front, the higher the floor.** A front made of 60 random designs has a lower floor than the front qLogNEHVI finds on RE37 (2.3–3.6 against 5.9–6.8), because off-front designs can have a good a. More simulations move B1 towards the true front, not towards the optimum.
3. **Random designs have a lower floor than front designs on 18 of 24 tasks** (R1 N_def mean against r1 proj.; the exceptions are tasks 5, 7, 14, 15, 16, 18). On RE33 the best of 60 random designs is within 1 s of the optimum while the front's floor is 8–10 s.
4. **RE42 (5 tasks) is undetermined for B1**: x* is dominated by only 1–2 % of the outcome range, the sample estimate is 0–1.6 s and the projected bound 4.7–31.8 s. Whether B1 gets close depends on how exactly stage 1 resolves the front; no stage-1 front was computed there.
5. **B2's top-k keeps most of the BOPE floor.** With separation 0.1 the k = 10 best designs by g∘h lie within 0.1–1.0 s of the best in g∘h and 3–10 s from the optimum in U on 23 tasks. The floor is sensitive to the separation (0.2 with k = 20: below 1 s on 6 tasks); 0.1 was fixed before these numbers were computed and is not changed.
6. **m = 1 (task 4)**: the front is one design; r1 = BOPE floor.

**An artefact in the first pass, found and removed.** The first pass had x* in the dense pool. In a finite sample a point is "non-dominated" unless a sample point dominates it, so x* counted as on the front on six m = 3 tasks (r1 = 0.0); and in d = 6–7 the polished x* out-ranked every sampled design outside the separation radius and entered the top-k (r2 = 0.0 on four RE42 tasks). The second pass tests dominance by optimisation and builds the r2 pool as B2 does. The first-pass values are kept in the JSON (`r1_true_2e15/2e17`, `r2_firstpass_*`). A dominance test with a candidate cap (`r1_eps*` in the JSON) is superseded by the projection and is not used: where no candidate passed it says nothing.

## 7. Predictions, written before any run, and what would refute them

"Ours" = `ours_v2_beta1` on the breadth block. I do not know its breadth results (see the top of this note); on RE37 in E1 it ended at 0.2–0.4 s. "Wins" = paired difference on R100 (same seeds, per task) below zero by at least 2 SE; "ties" = within 2 SE and |mean difference| < 1 s. Every `then_pick` log carries `candidate_floor` per checkpoint (the regret of its best candidate; ground truth, never fed back), so "limited by the candidate set" and "limited by the comparisons" can be told apart in every run.

**Hard checks (a violation is a bug, not a result).** For B1, R1 and stage 2 of B2: regret ≥ `candidate_floor` at every checkpoint. For R1: `candidate_floor` equals the per-seed best-of-N number of section 6. For R2: N_O = N_D = 0 and one regret value per run.

| | prediction | refuted if |
| --- | --- | --- |
| **B1-a** | `mobo_then_pick` stays at or above 3 s (mean R100) on the 16 tasks with r1 proj. ≥ 3 s (tasks 1–4, 11–15, 17, 19–24) and ours wins on them. It can tie ours only on tasks 10 and 16 (r1 proj. < 1 s; task 16 doubtful, its seed-0 front has floor 3.2 s). On tasks 5–9 and 18 (1–3 s) ours is ahead by 1–3 s. | B1 ties or beats ours on more than 3 of the 16 tasks; or B1's mean R100 is below r1 proj. − 1 s on more than 4 tasks outside RE42 (then the working floor is wrong). On the five RE42 tasks a mean R100 below 3 s refutes only my guess, not the floor (section 6, item 4). |
| **B1-b** | The multi-objective search does not help the pick: `random_then_pick` has lower or equal mean R100 than `mobo_then_pick` on at least 15 of 24 tasks. | B1 has the lower mean R100 on more than 12 tasks. |
| **B1-c** | More simulations do not rescue B1: `mobo_then_pick_gen` is not better than `mobo_then_pick` by more than 1 s (mean R100) on the 13 tasks where x* is dominated by ≥ 5 % (tasks 1–4, 6, 11–15, 17–19). | It is better by more than 1 s on 4 or more of those 13. |
| **B1-d** | Timing of simulations is not what drives B1: `mobo_then_pick_sched` differs from `mobo_then_pick` on R100 by less than 2 SE on at least 20 tasks; on AUC the front-first arm is equal or better. | The schedule arm is better on R100 by 2 SE on more than 4 tasks. |
| **R1** | `random_then_pick` reaches its floor: mean R100 within 1 s of the mean `candidate_floor` on at least 18 tasks (the picker found the best of 60 candidates by comparison 40 in the smoke run). Hence it can tie ours on tasks 8–13 (floor < 1 s) and ours wins on the 9 tasks with floor ≥ 3 s (14, 15, 17, 19, 20–24). With N_gen: can tie on tasks 3, 4, 8–13; ours wins on 14, 15, 17, 19, 21, 22, 23. Because all its simulations and candidates exist at comparison 10, it may be ahead of ours at R20 on the low-floor tasks. | Ours fails to win on 3 or more of the 9 (7) tasks; or R1's mean R100 exceeds its mean floor by more than 2 s on more than 6 tasks (then the comparison stage, not the candidate set, limits it, and B1-b loses its meaning). |
| **B2-a** | `bope_then_pick` improves on `bope` (mean R100 lower by ≥ 2 s on at least 12 tasks) but stays at or above 3 s on at least 20 tasks; ours wins on at least 20. The 20/80 split does not change this (same k, same separation). | B2 ties or beats ours on more than 4 tasks, or its mean R100 is below 3 s on more than 6 tasks — then a final screening step suffices and joint modelling is not needed for the result. |
| **B2-b** | The method's own candidates are more spread than the true top-k (ĝ∘ĥ is imprecise), so its `candidate_floor` can be below r2; I expect the mean `candidate_floor` within 3 s of r2 (k = 10) on most tasks. | Not a refutation criterion; reported so that B2-a is read against the right floor. |
| **B3-a** | `residual_two_phase_trueg` ties ours on R100 on at least 20 tasks. It may be ahead on AUC (g is given, all simulations are done before the first comparison). | It is worse than ours by 2 SE on R100 on more than 4 tasks — I would then first suspect the adaptation (scale prior, fixed two-phase schedule), and say so, before reading it as evidence for joint modelling. |
| **B3-b** | `residual_two_phase_lin` (a guessed trade-off) ties ours on R100 on the tasks where the guess is not far off (r3 lin ≤ 11.3 s: the 16 tasks 3–13, 17–19, 22, 24) and is worse on AUC by 2 SE on at least 4 of the 8 tasks where the guess is badly wrong (r3 lin ≥ 16 s: tasks 1, 2, 14, 15, 16, 20, 21, 23). In the smoke run on the development task it reached 0.01–0.1 s from comparison 40 (one seed), as good as ours there: **this is the new baseline I expect to be closest to ours.** | `_lin` is within 2 SE of ours on AUC on 6 or more of the 8 badly-guessed tasks: a wrong proxy then costs nothing, and "a known proxy + residual" is as good as learning g — which would agree with notes/19 (outcome comparisons add almost nothing). |
| **B3-c** | EUBO pairs are worse than the matched rule: `_lin_eubo` and `_trueg_eubo` have higher AUC than their matched arms by 2 SE on at least half of the tasks. | They are not worse on more than half: then the pair rule matters less here than in notes/13. |
| **R2** | `fixed_weight_mobo` is flat at about r3 cheb or above (≥ 3 s on 22 tasks); ours wins on all 24 at R100. Its generous arm does not change this. | Ours fails to win on any task where r3 cheb ≥ 3 s. |

**What the set of predictions amounts to.** If they hold: picking from a finite set fails where the set misses the optimum (B1, B2), not because the engineer cannot pick; a random set is a better set than the front; and the baseline that models "proxy + residual on the design" (B3) is the one that matches ours — so the paper's claim should be about modelling the unmeasured part on the design space with design comparisons, not about joint learning of g. If B3-b's refutation criterion is met the paper should say that directly.

## 8. Implementation checks

- **Diff against the reviewed snapshot** (`diff -rq`, caches excluded): new `pmpbo/methods/baselines.py`, new `pmpbo/tests/test_baselines.py`; `pmpbo/methods/__init__.py` has 13 appended lines; `pmpbo/tests/test_methods.py` has one changed statement — its parametrisation "every registered name without v2 in it is a pilot-engine method" now also leaves out the new names (they fail its 50/50-split assertion by design; the same-seed and budget assertions are repeated for all 15 new names in `test_baselines.py`). No method file was edited.
- **Existing methods are unchanged** (`baselines/verify_unchanged.py`, output `baselines/smoke/verify_unchanged.out`): rerun from the copy at budget 100 on breadth task 1 and compared with the logged run in `suite_breadth/` — `pbo_v2_beta1` seed 0 (100 queries), `ours_v2_beta1` seed 3 (124 queries), `oracle` seed 1 (110 queries): every query and every checkpoint (x_rec, regret) identical. `bope` was not rerun at budget 100 (about 8 min); its engine file is byte-identical, and the B2 test checks that stage 1 of `bope_then_pick` equals a `bope` run query by query. The reruns were written to the session scratch directory; no results directory was written to.
- **Code hash.** `code_version` of the copy is `86f912d7d92840dd` (reviewed snapshot: `584c521550c7dbea`): the hash covers every source file, so adding a module changes it. The health column "code hash must be one value" of `suite/analyze.py` will show two values when baselines and breadth runs are analysed together; that is expected, and the three reruns above are the evidence that the old methods are the same.
- **Tests.** `test_baselines.py`: registry (old names untouched, no collision), separation rule, scalarisations, the finite-set picker (asks only candidates, never a self-pair, finds a candidate within 1 s of the best under noise), the scaled-proxy model (equals the reviewed model with a fixed prior mean at equal parameters, to 1e-9; evidence gradient exact against finite differences; recovers the scale; scales a wrong-sign proxy down), budgets / candidate sets / schedules / schema for every family, stage 1 of B2 identical to `bope`, ParEGO path for m = 5, the m = 1 case, and same-seed determinism for all 15 names. Results: the full suite on the final method code ran 104 tests, 90 passed and 14 failed — all 14 were the new names inside the old pilot-engine parametrisation described above (`baselines/smoke/pytest_full.out`). After that one statement was changed and the same-seed test for the new names added, the two affected files were rerun: 40 passed, 0 failed (`pytest_changed_files.out`). The five other test files were not rerun after that; they and the method code are unchanged since the full run, in which they passed.
- **Smoke runs, development task only** (RE37, bump on coordinates 0–3, λ = 1; seed 0; budget 100; `baselines/smoke/`), regret in s at comparisons 10, 20, …, 100:

| method | regret / s | N_S, N_O, N_D | candidates; their floor | seconds (login node) |
| --- | --- | --- | --- | --- |
| `random_then_pick` | 10.1, 2.4, 4.4, 0.94 from 40 on | 60, 0, 100 | 60; 0.94 | 11 |
| `mobo_then_pick` | 8.6, 8.6, 6.18 from 30 on | 60, 0, 100 | 41; 6.18 | 109 |
| `residual_two_phase_lin` | 6.1, 0.09, 2.7, 0.13, 0.03, 0.06, 0.03, 0.01, 0.01, 0.01 | 60, 0, 100 | – | 31 |
| `bope_then_pick` | 15.0, 11.1, 10.8, 9.7, 9.0 (stage 1); 3.97 from 60 on | 60, 50, 50 | 10; 3.97 | 215 |

  One seed each; these runs were made to check the code and to measure time. No setting was changed after them. Three code changes came later (the `candidate_floor` diagnostic, the m ≥ 4 path, the initial simulations in B2's `schedule` string); by construction none alters the queries of these m = 2 runs, but the runs were not repeated, so their logs carry an earlier code hash. 0 failed fits, 0 acquisition failures. In all three finite-set methods the recommendation is the best candidate from the fourth or sixth checkpoint on: on this task the comparison stage is not what limits them.
- **Changes made during development, all before any smoke run of the method concerned or forced by a failure:** (1) for m ≥ 4 stage 1 uses qLogNParEGO (a fresh random Chebyshev scalarisation per simulation, pending points passed on) instead of qLogNEHVI: with m = 5 the hypervolume acquisition did not finish 50 rounds in 6 CPU-minutes at N_def and is not safe in memory at N_gen (notes/15 issue 2: killed runs leave no record). This affects the three RE61 tasks only and is logged per simulation (`how`). (2) A test threshold for the wrong-sign proxy was mine and too strict (the residual absorbs a wrong proxy, so the fitted scale drops below its prior median but not to zero); the test now asserts what the model does.
- **Compute used on the login node:** about 60 CPU-minutes against a guideline of about 45 (reference numbers 20, tests 11, smoke and stage-1 runs 18, reproduction check 2, and about 9 lost to a file-system stall during which importing torch took 1–5 minutes). Never more than two single-thread processes.

## 9. Task files for the manager

`baselines/make_baseline_tasks.py` → `baselines/tasks/*.tasks` (+ `estimates.json`); one `pmpbo.run` argument line per run; 24 frozen tasks × seeds 0–19 × budget 100 × checkpoints every 10; outputs under `/pscratch/sd/i/istewart/prefbo_runs/suite_baselines/`. The ground-truth caches of the 24 tasks are in the copy's `pmpbo/data/`.

```
/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh \
    /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines  <TAG>  /global/u2/i/istewart/prefBO/baselines/tasks/<file>
```

| file | methods | runs | core-hours | one node, 126 parallel | basis of the estimate |
| --- | --- | --- | --- | --- | --- |
| `B_main_fast.tasks` | `random_then_pick`, `residual_two_phase_lin`, `residual_two_phase_trueg` | 1,440 | 11 | about 11 min; allow 30 | measured (11 s, 31 s at d = 4, m = 2); suite's dimension factor |
| `B_main_mobo.tasks` | `mobo_then_pick`, `fixed_weight_mobo` | 960 | 38 | about 28 min; allow 1 h | `mobo_then_pick` measured at RE37 (109 s), stage 1 measured at RE41 (293 s) and RE61 (64 s), other problems interpolated; `fixed_weight_mobo` **not measured** at budget 100 (taken as 100 s) |
| `B_main_bope_then_pick.tasks` | `bope_then_pick` | 480 | 36 | about 27 min; allow 1 h | measured 215 s at RE37; dependence on m **not measured** (RE61, m = 5, may take longer) |
| `B_generous.tasks` | `mobo_then_pick_gen`, `random_then_pick_gen`, `fixed_weight_mobo_gen` | 1,440 | 242 | about 2 h 30; allow 4 h | **extrapolated**: 6 × the default arm for the two BoTorch methods (longest single run about 33 min, RE41); never run at budget 100 |
| `B_sens_fast.tasks` | `residual_two_phase_cheb`, `…_lin_eubo`, `…_trueg_eubo` | 1,440 | 14 | about 13 min; allow 30 | as `residual_two_phase_lin` |
| `B_sens_slow.tasks` | `mobo_then_pick_sched`, `fixed_weight_mobo_lin`, `bope_then_pick_o20` | 1,440 | 75 | about 50 min; allow 1 h 30 | taken as their main arms; none measured at budget 100 |
| total | 15 arms | 7,200 | 416 | | |

All times are login-node times; in the three reruns of section 8 the node was 1.2–2 times faster, so these should be upper estimates where they are measured. The per-method basis is in `baselines/smoke/timing_model.json`. **`B_generous.tasks` is the file to watch:** its two BoTorch arms hold 4 × the simulations in the outcome GPs and in the acquisition, were never run at full budget, and a killed run leaves no `.failed` record (notes/15) — count the logs (480 per method) before analysing, and rerun missing lines with fewer parallel processes. The six files are independent; the three `B_main_*` files give every main comparison.

**For the analysis.** `suite/analyze.py` labels a run by `method.name`, so every arm is its own label. Three things it will report that are intended: two code hashes (section 8); N_O + N_D < budget for `fixed_weight_mobo*` (0) and for `mobo_then_pick*` on task 4 (m = 1, nothing to ask); N_S of 232–264 for the generous arms. The `schedule` string of the new methods lists every simulation, including the initial ones (the v2 engine lists only those of the loop).

## 10. Limitations

1. **Reference numbers.** The stage-1 front floor exists for 9 of 24 tasks, one seed, N_def only; for N_gen there is none. The true-front floor is a bracket (optimistic sample value, projected upper bound), wide on RE42. B1's predictions rest on the projected bound; the per-run `candidate_floor` in the logs will show whether that was right.
2. **Floors are best cases under the hidden functions.** r2 uses the true g∘h; the method's candidates come from ĝ∘ĥ and can be more spread, which can lower its floor (B2-b). r2 is sensitive to the separation.
3. **Nothing was tuned, so nothing is known to be well tuned.** k = 10, separation 0.1, the 50/50 split, the factor 4, the 80/20 exploration share and the prior of the proxy scale are rules, checked by one smoke seed each on one task. A referee could ask for other values; the declared sensitivity arms cover the split, the simulation schedule, the proxy and the pair rule only.
4. **Front first favours the two-stage methods early.** B1, R1 and B3 hold all their simulations at comparison 10; the existing simulator methods do not. Only B1 has a matched-schedule arm. Comparisons on AUC and at R20 must be read with this; R100 is unaffected.
5. **B3 is an adaptation, not the authors' method**: Laplace and a logit likelihood instead of MCMC and probit; the proxy through outcome GPs instead of a GP on the scalar; Sobol instead of an integrated-variance design; the matched pair rule in the main arms; a learned scale. Cercola et al.'s QP surrogate is not implemented; only their idea of a learned proxy weight is used. Kernel, priors and budgets are not stated in Theiner et al. and were set by the common rules here.
6. **The Chebyshev guess is nearly the truth on 8 tasks** (the chebyshev tasks), so `residual_two_phase_cheb` and `fixed_weight_mobo` are not "guessed trade-off" arms there.
7. **The picker uses the designs only**: the measured outcomes of the candidates are known but not used by the duel GP (a kernel on (y, x) would be our joint model). No dueling-bandit arm.
8. **m = 5 uses ParEGO, not hypervolume improvement** (RE61 only), and m = 1 gives B1 nothing to ask (task 4).
9. **Outcome GPs see 232–264 simulations in the generous arms**; no memory or time measurement exists for them at full budget.
10. **One existing test file was edited** (one statement, section 8). The audit harness's rule "human comparisons equal the budget" will flag `fixed_weight_mobo*` and task 4 of `mobo_then_pick*` by design.

## 11. Lower-priority candidates (assessment for the manager; facts checked on the arXiv pages and the POP-BO repository page today)

- **Astudillo & Frazier 2020** (multi-attribute BO with interactive preference learning): a GP per attribute, a **parametric** utility U(f(x); θ) with a prior on θ (linear, quadratic, exponential in their experiments), pairwise comparisons between attribute vectors of evaluated designs, EI under utility uncertainty. The utility acts on the measured attributes only, so in our setting it never sees a and has the BOPE floor (10 s on all 24 tasks by construction); with our g families (smoothed Chebyshev, target-then-min, priority) its parametric class is misspecified unless we hand it the right one. It is BOPE with a parametric g — not materially different here. Effort about a day (no BoTorch implementation of EI-UU). Not worth running; cite it as BOPE's predecessor and say the BOPE floor applies to it.
- **POP-BO** (Xu et al., ICML 2024): preference-only; each round compares a new design with the previous one, the new design maximising an optimistic difference over a likelihood-ratio confidence set; needs an RKHS-norm bound (or a doubling scheme) and, as far as the paper states, a given kernel; a convex MLE and a bi-level problem per round, solved with CasADi/IPOPT with a grid outer search in low d. The repository has no licence file, so its code cannot be copied or redistributed; a reimplementation from the paper is 2–4 days plus a new dependency. It would add a third preference-only method with guarantees and a different query rule, but with fixed kernel hyperparameters against our fitted ARD ones — the unequal-tuning situation notes/12 and 15 warn about — and it uses no simulator, so it cannot change the P1/P2 conclusions that `pbo_v2_beta1` and `pbo_eubo` already carry.
- **MR-LPF** (Kayal et al., 2025): rounds of comparisons between the most uncertain pairs of a maximiser set, elimination by confidence intervals between rounds, kernel assumed known (fixed lengthscale in their experiments; 1-D synthetic functions and a finite set of 275 items). Our `pbo_v2_beta1` pair rule is that rule on a per-round finite candidate set with fitted hyperparameters (notes/13, 2A), and the finite-set picker of `random_then_pick` is its closest finite-domain form. I did not open their code repository. A literal grid version is feasible only at d = 3 (RE61).
- **Recommendation.** None of the three in the main experiments. If a referee asks for a "principled PBO" comparison, a small appendix on the ten tasks with d ≤ 4 (RE61, RE37, RE33, RE21) with POP-BO reimplemented and its kernel fixed to the hyperparameters `pbo_v2_beta1` fits would be the most informative of the three, at about 3–4 days; MR-LPF on a grid would largely repeat `pbo_v2_beta1`, and Astudillo & Frazier would repeat BOPE.

---

# Round 2 — strongest good-faith variants (2026-11-30, after the review in notes/27)

**Status.** Written before any round-2 method was run on a frozen task. The round-1 arms above are kept and are to be reported as the **frozen-set** versions: notes/27 showed that B1, B2 and R1 land on the floor of a candidate set fixed before the first comparison, so "ours wins" against them restates that floor. Round-1 sections 6 and 7 stand as written; their floor predictions should be reported as floor checks, not as tests of the approaches. Round 2 gives every approach a variant that can keep using the engineer. Development runs: development task only (RE37, bump a on coordinates 0–3, λ = 1), every run in the append-only ledger `baselines/DEV_LEDGER.md`. I read no round-1 regret from the frozen tasks; I read `counts` and query types of existing logs for the parity table (`baselines/parity_counts.py`), and the manager's message told me that the proxy-plus-residual baseline is ahead of ours at 20 comparisons.

**Code.** `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines2/` = the round-1 copy plus `pmpbo/methods/baselines2.py` and `pmpbo/tests/test_baselines2.py`, 7 more registration lines in `methods/__init__.py`, one more exclusion in `tests/test_methods.py`, and these edits to `methods/baselines.py`: options on the finite-set picker and on B2 (defaults = round 1), the residual engine's `run` split into steps (same operations in the same order), and the rewritten schedule arm. Code hash `10a46bf5a1de6943`. The round-1 copy is untouched.

## R2.1 Definitions

**`mobo_pick_refine` (B1, strongest).** Stage 1 as `mobo_then_pick`: N_def simulations, qLogNEHVI (qLogNParEGO for m ≥ 4), all before the first comparison. Pick phase, 20 comparisons: the engineer compares front designs; pair = the optimistic challenger against the current best; recommendation = best front design by the duel GP. Refine phase, 80 comparisons: the same duel GP (all duels kept, hyperparameters warm) continues exactly as `pbo_v2_beta1` does — 256 fresh Sobol candidates per round plus every compared design, the continuous maximiser and 64 local perturbations; max-variance pair in the plausible set, β = 1; continuous recommendation. No simulation after stage 1: the whole allowance is already spent, and the duel model does not use outcomes. With one measured outcome (task 4) there is nothing to pick from; the single front design is a standing candidate and all 100 comparisons refine. It differs from `pbo_v2_beta1` only by its first 20 comparisons.

**`bope_then_pick_k30` (B2, strongest frozen-set form).** `bope_then_pick` with k = 30 candidates, separation 0.2, and the challenger-against-incumbent pair. Split 50/50 as before. Still a frozen set: its floor is that of its 30 candidates.

**`bope_then_refine` (B2, strongest).** BOPE unchanged for 20 outcome comparisons (identical to a `bope` run with the same seed, tested), then the rest of the simulation allowance by BOPE's own rule, then 80 design comparisons with the residual engine: latent = c·ĝ(ĥ(x)) + δ(x), ĝ = BOPE's posterior-mean trade-off (frozen), c learned, δ a GP on the design; v2 candidate sets, pair rule and continuous recommendation.
*How it differs from our methods (for the paper).* It is a two-phase instance of our own framework — measured part from simulator and outcome comparisons, unmeasured part on the design space from design comparisons. Against `ours_v2_beta1`: (1) g is learned by BoTorch's BOPE (its model and EUBO-ζ pairs), not by our joint model and pair rule; (2) g is frozen after 20 comparisons and enters as a fixed function with one learned scale, whereas the joint model keeps updating g from both comparison types; (3) the split 20/80 and the order are fixed, where ours chooses simulate / outcome / design by expected variance reduction; (4) all simulations are run before the first design comparison. Against the ablation `ours_v2_offset` it differs by (1), by the learned scale, and by the 20/80 split (the ablation uses 50/50). If it ties ours, what is supported is the framework, not joint learning or the adaptive rule.

**`residual_two_phase_wlin` (B3, strongest as specified by the review).** The residual engine with proxy Σ_j w_j ĥ_j(x), w_j > 0 learned with the residual's hyperparameters (the hypothesis of Cercola et al.); prior log w_j ~ N(log(2 / (√m·sd_j)), 0.75), sd_j the spread of outcome j over the method's simulations. No hidden information. `_wlin_sched`, `_lin_sched`, `_trueg_sched`: the same engines with the **matched simulation schedule** — 2(d + 1) Sobol simulations first, then before each comparison the engine's own simulate-or-ask rule (expected variance reduction per unit cost, c_S = 0.5, cap N_def; the rule of `sim_design_composite_v2`) — so that the model can be separated from "all simulations up front".

**`ours_v2_beta1_simsfirst`, `sim_design_composite_v2_beta1_simsfirst`.** Our methods, unchanged, by configuration only (`n_init_sim` = N_def, no later simulation): N_def Sobol designs before the first comparison, the count B3 gets. Difference from B3's phase 1: B3 spends its last 20 % by expected improvement on its proxy; ours has no proxy before the first comparison, so all are Sobol. The frozen defaults are untouched (`pbo_v2_beta1` reproduces its logged run from this copy).

**`random_then_pick_chal` (R1 sensitivity).** `random_then_pick` with the challenger pair.

**Fixes.** (a) `mobo_then_pick_sched`: a comparison is now counted only when asked; while the front has fewer than two designs the next simulations of the same allowance are run early; if nothing can be asked at all the run stops asking and logs `comparisons_asked`, `human_budget_unspent`, and `n_asked` per checkpoint. Round 1 asked 0–100 (mean 92.6 on seeds 0–4). (b) Finite picker, option `unstick` (on for the rerun schedule arm): when the plausible set has at most two designs and their pair has been asked three times, the excluded candidate with the largest upper bound is tested against the best, so no candidate stays excluded on early answers. The challenger rule of the new arms tests the most optimistic candidate every round by construction. Round-1 names keep the round-1 picker and reproduce round-1 queries from the new copy (R2.5).

## R2.2 Settings and how they were fixed (ledger entries in brackets)

| setting | value | how fixed | tries on the development task |
| --- | --- | --- | --- |
| `mobo_pick_refine`: pick pair rule | challenger | rule stated first: adopt over the prototype's max-variance pair only if mean AUC is lower by > 1 SE (paired, 5 seeds). Result −0.60 ± 0.18 [2, 2b] | 2 |
| `mobo_pick_refine`: pick length | 20 | same rule against the prototype's 30. Result −0.37 ± 0.14 on AUC; R100 0.21 against 0.10 — the rule was on AUC and was applied as written [9] | 2 |
| `bope_then_pick_k30`: k, separation, pair rule | 30, 0.2, challenger | fixed by the manager from the reviewer's runs | reviewer: 2 values of k × 2 separations (3 seeds); pair rule compared on R1's candidate sets (10 seeds). Mine: 0 |
| `bope_then_refine`: outcome comparisons | 20 | fixed by the manager | 0 |
| `_wlin`: centre of the weight prior | the reviewer's formula | a second centre (equal raw weights = the `_lin` guess) was tried under the same rule: −0.09 ± 0.36, not adopted [10] | 2 |
| matched-schedule arms, `_simsfirst`, `random_then_pick_chal`, picker fix (3 repeats) | – | no free setting / stated constant, not varied | 0 |

Ours' corresponding settings: confidence width 3 tries, action rule 2 (notes/13). No baseline setting had more than 2.

## R2.3 Development-task results (DEVELOPMENT task; regret in s; mean ± SE over the seeds given; not evidence about the frozen tasks)

| method | seeds | R20 | R100 | AUC | simulations (before 1st comparison) |
| --- | --- | --- | --- | --- | --- |
| `ours_v2_beta1` (reviewer's runs) | 0–4 | 0.94 | 0.12 ± 0.04 | 0.62 ± 0.13 | 17–36 (10) |
| `pbo_v2_beta1` (reviewer's runs) | 0–4 | – | 0.34 ± 0.19 | 1.33 ± 0.27 | 0 |
| `mobo_then_pick` (round 1; reviewer's runs) | 0–4 | – | 7.01 ± 0.51 | 7.33 | 60 (60) |
| **`mobo_pick_refine`** | 0–4 | 6.17 | 0.21 ± 0.07 | 1.93 ± 0.12 | 60 (60) |
| `bope_then_pick` (round 1; reviewer's runs) | 0–2 | – | 3.72 | – | 60 (10) |
| **`bope_then_pick_k30`** | 0 | 11.05 | 0.66 | 5.20 | 60 (10) |
| **`bope_then_refine`** | 0–2 | 9.59 | 0.07 ± 0.03 | 1.86 ± 0.23 | 60 (10) |
| `residual_two_phase_lin` | 0–2 | 2.16 | 0.06 ± 0.05 | 0.85 ± 0.06 | 60 (60) |
| `residual_two_phase_lin_sched` | 0–2 | 1.77 | 0.84 ± 0.58 | 1.30 ± 0.44 | 55–60 (11–12) |
| `residual_two_phase_trueg` | 0–2 | 0.21 | 0.25 ± 0.16 | 0.24 ± 0.05 | 60 (60) |
| `residual_two_phase_trueg_sched` | 0–2 | 0.04 | 0.10 ± 0.06 | 0.15 ± 0.07 | 57–60 (11–12) |
| **`residual_two_phase_wlin`** | 0–2 | 4.77 | 2.25 ± 1.91 | 2.97 ± 1.58 | 60 (60) |
| `residual_two_phase_wlin_sched` | 0–2 | 1.87 | 0.43 ± 0.04 | 0.88 ± 0.16 | 36–40 (11) |
| `ours_v2_beta1_simsfirst` | 0–2 | 2.45 | 0.28 ± 0.08 | 0.84 ± 0.15 | 60 (60) |
| `sim_design_composite_v2_beta1_simsfirst` | 0 | 1.67 | 0.18 | 0.43 | 60 (60) |
| `random_then_pick_chal` | 0–2 | at its floor from comparison 10 (0.94, 2.00, 1.75) | | | 60 (60) |
| `mobo_then_pick_sched` (fixed) | 0 | 4.63 | 6.18 (= its floor) | 6.56 | 60 (10); 100 comparisons asked |

What these runs show, with their limits (one task, 1–5 seeds):
- **B1 and B2 are no longer fixed by a floor.** `mobo_pick_refine` and `bope_then_refine` end within about 0.1 s of ours; their cost is in the early comparisons (AUC 1.9 against 0.6).
- **Learned weights did not help here.** `_wlin` is worse than the fixed equal-weight `_lin` on all three seeds and on one seed never leaves 6.08 s: the first duels are explained by a linear trend in the outcomes and the recommendation goes to a cube corner. The second prior centre has the same stuck seed. It is run as specified; I do not expect it to be the strongest B3 arm.
- **Unexplained:** `_lin_sched` stays near 2.0 s for 60 comparisons on one seed and for all 100 on another; `_trueg_sched` does not. Not diagnosed (compute). Until it is, a deficit of `_lin_sched` on the frozen tasks cannot be attributed cleanly to "fewer simulations early".
- **Up-front simulations did not make ours faster here**: AUC 0.84 against 0.78 on the same three seeds, R20 2.45 against 1.07.

## R2.4 Parity table

Counts for existing methods are from the logs of the 24 frozen tasks, seeds 0–4 (mean [min–max]); round-2 arms are by construction and from the development runs. All simulator methods start from `sobol(2(d + 1), d, seed)` and see outcomes normalised by the package ranges (percentiles of 65,536 true simulations; a convenience no real user has; the preference-only methods do not use it). Nobody sees a, λ, s or U. All duel models are Laplace/logit GPs with ARD kernels and the v2 priors, fitted by two-start MAP, except the two BoTorch reference models (PairwiseGP, same output-scale prior). N_def = 2(d + 1) + 50 = 58–66.

| method | comparisons asked (outcome / design) | simulations: total; before 1st comparison | sees g? | pair rule | recommendation | settings fixed on the development task (tries) |
| --- | --- | --- | --- | --- | --- | --- |
| `ours_v2_beta1` | 100 (3.3 [0–41] / 96.7) | 28.0 [13–64]; 12.3 | no | max variance in plausible set, β = 1; action by variance reduction per cost | continuous maximiser | β (3), action rule (2) |
| `sim_design_composite_v2_beta1` | 100 (0 / 100) | 29.9 [13–66]; 12.3 | no | same | same | β (3) |
| `pbo_v2_beta1` | 100 (0 / 100) | 0 | no | same, designs only | same | β (3) |
| `pbo_eubo` | 100 (0 / 100) | 0 | no | BoTorch EUBO | same | none |
| `bope` | 100 (100 / 0) | N_def; 12.3 | no | BoTorch EUBO-ζ | maximiser of ĝ(ĥ(x)) | none |
| `ours_v2_beta1_simsfirst`, `sim_design_…_simsfirst` | 100 | N_def; N_def | no | as ours | as ours | none new |
| `mobo_then_pick` (round 1) | 95.8 [0–100]: 0 on task 4 / all design | N_def; N_def | no | max variance, frozen front | best front design | none |
| `mobo_then_pick_sched` (round 1 → fixed) | 92.6 [0–100] → 100 (task 4: 0, logged) | N_def; 14.5 [8–60] | no | same + unstick | best front design | none |
| **`mobo_pick_refine`** | 100 (0 / 100) | N_def; N_def | no | 20 × challenger on the front, then as `pbo_v2_beta1` | best front design to 20, then continuous maximiser | pick rule (2), pick length (2) |
| `random_then_pick` / `_chal` | 100 (0 / 100) | N_def; N_def (outcomes unused) | no | max variance / challenger, frozen set | best of the N designs | none |
| `fixed_weight_mobo` | 0 | N_def; – | no (the Chebyshev arm equals g on 8 tasks) | – | best simulated design | none |
| `bope_then_pick` (round 1) | 100 (50 / 50) | N_def; 12.3 | no | max variance, 10 frozen designs | best of 10 | none |
| **`bope_then_pick_k30`** | 100 (50 / 50) | N_def; 2(d+1) | no | challenger, 30 frozen designs | best of 30 | k, separation (2 × 2, reviewer) |
| **`bope_then_refine`** | 100 (20 / 80) | N_def; 2(d+1), all before the 1st design comparison | no | BOPE, then max variance in plausible set | continuous maximiser | none |
| `residual_two_phase_lin` / `_cheb` | 100 (0 / 100) | N_def; N_def | no (`_cheb` ≈ g on 8 tasks) | max variance in plausible set | continuous maximiser | none |
| `residual_two_phase_trueg` | 100 (0 / 100) | N_def; N_def | **yes** | same | same | none |
| **`residual_two_phase_wlin`** | 100 (0 / 100) | N_def; N_def | no | same | same | prior centre (2) |
| `…_lin_sched`, `_trueg_sched`, `_wlin_sched` | 100 (0 / 100) | ≤ N_def by the engine's rule (development task: 55–60, 57–60, 36–40); 2(d+1) | `_trueg`: yes | same; simulate-or-ask as `sim_design` | same | none |

Two asymmetries remain and are not removable by configuration: ours decides its simulations itself and used about half of N_def; and `mobo_then_pick` cannot ask anything on task 4.

## R2.5 Checks

- Tests: `test_baselines2.py` (18 tests: registry; default picker = round-1 picker, challenger rule, unstick; weighted-proxy model equals the scaled-proxy model with one feature, exact gradient, weights positive; every new name: same seed → same log, whole human budget asked, simulation allowance, schema; pick and refine phases, cached stage 1 = computed stage 1, m = 1; stage 1 of `bope_then_refine` = `bope`; k = 30 / separation / challenger; the fixed schedule arm on the development task and with m = 1). Full suite of the final code: 122 passed, 0 failed, in one run after the last code change (`baselines/dev2/pytest_full2.out`).
- Nothing that existed changed (`baselines/verify_unchanged2.py`, `dev2/verify_unchanged2.out`): `pbo_v2_beta1` seed 0 on breadth task 1 from the new copy = its logged run; `random_then_pick`, `residual_two_phase_lin`, `mobo_then_pick`, `bope_then_pick` at budget 6 from the round-1 and round-2 copies in separate processes = identical queries, checkpoints and settings; `residual_two_phase_lin` at budget 100 = my round-1 smoke log. `mobo_pick_refine` with the prototype's settings reproduces the reviewer's five curves to the printed precision [ledger 1].
- Compute on the login node for round 2: about 45 CPU-minutes (development runs 33, tests 10, checks 2); never more than two processes.

## R2.6 Predictions with margins (written before any round-2 run on a frozen task)

Unit and margin. As in notes/18 the unit is the problem (8): D_p = mean over the problem's tasks of the per-task mean paired difference, ours − baseline, in s (negative = ours better). "Ours better / worse by m" = D_p beyond ∓m. A statement "on ≥ k of 8 problems" is the test; the exact Wilcoxon over the 8 problems is reported next to it. Per-task 2-SE counts are descriptive only. Every statement below can fail in either direction; after each I say what I expect and how sure I am.

| | statement | I expect | refuted if |
| --- | --- | --- | --- |
| **Q1** | **R100, ours vs `mobo_pick_refine`:** \|D_p\| < 0.3 s on ≥ 6 of 8 problems (a tie at the end). | Holds. Development: 0.12 against 0.21. Moderately sure; the risk is problems where 80 comparisons do not suffice for preference BO from a front start (large d, RE35/RE41). | ours better by ≥ 0.3 s on ≥ 3 problems, or worse by ≥ 0.3 s on ≥ 3. |
| **Q2** | **AUC, ours vs `mobo_pick_refine`:** ours better by ≥ 0.5 s on ≥ 6 of 8. | Holds; the 20 front comparisons are paid at the front's regret (development: 0.62 against 1.93). Fairly sure. It is the price of the workflow's first stage, and should be reported as that. | fewer than 6; in particular if the baseline is within 0.5 s on RE35 and RE61, where the front is close to the optimum. |
| **Q3** | **Does the front help preference BO?** `mobo_pick_refine` has higher AUC than `pbo_v2_beta1` on ≥ 5 of 8 problems (the multi-objective stage costs more comparisons than it saves). | Holds on problems with a high front floor (RE37, RE33, RE34, RE21); may fail on RE35, RE61. Not sure: 5 of 8 is my guess. | `mobo_pick_refine` has the lower AUC on ≥ 4 problems — then the measured front is a useful start and the paper should say so. |
| **Q4** | **R100, ours vs `bope_then_refine`:** \|D_p\| < 0.3 s on ≥ 6 of 8. **AUC:** ours better by ≥ 0.5 s on ≥ 6 of 8. | Both hold (development: R100 0.12 against 0.07; AUC 0.62 against 1.86, the first two checkpoints are BOPE's). If Q4's R100 part holds, the paper cannot claim that joint modelling is needed for the final result; it can claim fewer comparisons along the way. | R100: ours better by ≥ 0.3 s on ≥ 3 problems (then freezing ĝ after 20 comparisons costs something) or worse on ≥ 3. AUC: fewer than 6. |
| **Q5** | **R100, ours vs `bope_then_pick_k30`:** ours better by ≥ 0.3 s on ≥ 5 of 8. | Holds, but this arm is still a frozen set: where it loses, check `candidate_floor` first. Development: 0.66 on a floor of 0.59. The reviewer's true-g floors for k = 30 are 0.2–3.9 s on four tasks, so I expect its R100 between 0.3 and 4 s by problem. | fewer than 5 — a 30-design screening then suffices on half the problems. |
| **Q6** | **Is B3's early lead the up-front simulations?** `ours_v2_beta1_simsfirst` − `ours_v2_beta1` at R20: \|D_p\| < 0.5 s on ≥ 5 of 8 (no systematic gain from simulating first). | Holds: on the development task simulating first did not help ours (R20 2.45 against 1.07, three seeds, noisy). Not sure; the frozen tasks have larger d. | `_simsfirst` better at R20 by ≥ 0.5 s on ≥ 5 problems: then the early lead of B3 is, at least in part, its simulation budget, and ours should be compared with B3 through `_simsfirst`. |
| **Q7** | **…or the proxy?** `residual_two_phase_trueg` better than ours at R20 by ≥ 0.5 s on ≥ 5 of 8, and `_trueg_sched` within 0.3 s of `_trueg` on AUC on ≥ 6 of 8. | Both hold: being given g is worth the early comparisons, with or without simulations up front (development: R20 0.21 and 0.04 against ours 1.07). Fairly sure. | first part: fewer than 5. Second part: `_trueg_sched` worse by ≥ 0.3 s on ≥ 3 problems. |
| **Q8** | **A guessed proxy needs its simulations early:** `_lin_sched` worse than `_lin` on AUC by ≥ 0.3 s on ≥ 5 of 8. | Holds on the development evidence (1.30 against 0.85), but that evidence includes two stuck runs I have not explained (R2.3), so a confirmation would not identify the cause. Low confidence. | fewer than 5. |
| **Q9** | **Learned weights:** the review expects `_wlin` to beat `_lin` where the guess is badly wrong. Stated as a test: on the 8 badly guessed tasks (r3 lin ≥ 16 s: 1, 2, 14, 15, 16, 20, 21, 23) `_wlin` has lower AUC than `_lin` by ≥ 0.5 s on ≥ 5. | **I expect this to fail**, and `_wlin` to have runs that never leave the proxy's corner (R100 > 3 s in at least 5 % of its 480 runs), as on the development task. If it holds, `_wlin` replaces `_lin` as the B3 arm compared with ours. | (of my expectation) `_wlin` better by ≥ 0.5 s on ≥ 5 of those 8 tasks and fewer than 5 % stuck runs. |
| **Q10** | **R1 with the faster pair:** `random_then_pick_chal` is within 0.3 s of its `candidate_floor` at comparison 20 on ≥ 20 of 24 tasks (mean over seeds), and its R100 differs from round-1 R1 by less than 0.2 s on ≥ 20 tasks. | Holds (development: on the floor from comparison 10, three seeds). It stays a floor reference; no claim against ours is attached. | fewer than 20 in either part. |

**The comparison the paper should lead with**, if these hold: ours against `mobo_pick_refine`, `bope_then_refine` and the best non-oracle B3 arm on AUC and comparisons-to-target, with R100 reported as a tie where it is one; the frozen-set arms as floors; `_trueg` as "what knowing the trade-off is worth".

## R2.7 Task files (round 2)

`baselines/make_baseline_tasks2.py` → `baselines/tasks2/` (+ `estimates.json`); 24 frozen tasks × seeds 0–19, budget 100, checkpoints every 10; outputs `/pscratch/sd/i/istewart/prefbo_runs/suite_baselines2/`; code directory `…/code_snapshots/v2_584c521_baselines2`. `B_generous.tasks` is not part of round 2.

| file | methods | runs | core-hours | one node, 126 parallel | basis |
| --- | --- | --- | --- | --- | --- |
| `R2_fast.tasks` | `residual_two_phase_wlin`, `_wlin_sched`, `_lin_sched`, `_trueg_sched`, `random_then_pick_chal`, `ours_v2_beta1_simsfirst`, `sim_design_composite_v2_beta1_simsfirst` | 3,360 | 33 | about 25 min; allow 45 | all measured on the development task (8–45 s) |
| `R2_mobo.tasks` | `mobo_pick_refine`, `mobo_then_pick_sched` | 960 | 34 | about 25 min; allow 1 h | measured 80 s each; problem factors of round 1 (measured at RE37, RE41, RE61) |
| `R2_bope.tasks` | `bope_then_pick_k30`, `bope_then_refine` | 960 | 61 | about 41 min; allow 1 h 15 | measured 236 s and 117–134 s; dependence on m not measured |
| total | 11 arms (10 new, 1 rerun) | 5,280 | 128 | | |

Times are login-node times at d = 4, m = 2 (`baselines/dev2/timing_model2.json`). For the analysis: the two `_simsfirst` arms carry `n_init_sim` in their method configuration, so `suite/analyze.py` labels them `…_simsfirst+NS`; three code hashes will appear across breadth, round 1 and round 2; `mobo_then_pick_sched` exists in both result directories under one name with different behaviour (round 1 has the budget bug) — keep the directories apart.

## R2.8 Limitations of round 2

1. Development evidence is one task and 1–5 seeds; `bope_then_pick_k30` and the fixed schedule arm have one seed.
2. The two unexpected results (stuck `_wlin`, stuck `_lin_sched`) are reported, not explained. Both look like the same failure — the model commits to the proxy's optimum and stops exploring — and may be a property of proxy-plus-residual with a wrong proxy or a defect of my adaptation. Until diagnosed, a poor result of these two arms should not be read as evidence against the approach.
3. `mobo_pick_refine`'s pick length was chosen on AUC and its final regret on the development task rose (0.10 → 0.21); the rule was fixed before the runs and applied as written.
4. `mobo_pick_refine` and `bope_then_refine` hold all N_def simulations before their first design comparison; ours holds about half as many in total. `_simsfirst` equalises the count for ours, not the choice of designs.
5. `bope_then_refine`'s ĝ is frozen and its scale prior is the round-1 rule; no alternative (e.g. scale centred on 1, since ĝ is already on the latent scale) was tried.
6. The parity counts for existing methods are from seeds 0–4 only.
7. The unstick rule spends the leftover budget of a settled frozen-set pick on re-testing excluded designs (75 of 100 rounds in the one development run); that is its purpose, and it means the schedule arm's later pairs differ in kind from round 1's.

---

# Round 3 — simpler simulator-based approaches told S (2026-11-30)

**Status.** Written before the held-out run of these arms. **Outcome after the repair round (R3.7): one arm, `bope_then_refine_knownS`, is repaired, validated and frozen for K6 (code hash `a7c52214b133bf5b`); every other round-3 arm is excluded. Sections R3.1–R3.6 below are the pre-repair record; where they conflict with R3.7, R3.7 holds.** Question from the manager: once the set S of design coordinates the unmeasured part depends on is known, do simpler simulator-based approaches do as well as `ours_v3_knownS` at high d? Development and checks: RE37 only (lifted d = 50; and the native round-2 development task for the diagnosis); ledger entries 12–15 of `baselines/DEV_LEDGER.md`. Nothing was run on RE33, RE34, RE35, RE41, RE42, RE61, and no held-out result was read.

**Code.** `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines3/` is **a copy of `v5_R3` with my baseline modules ported into it** (not a copy of the round-2 copy): the known-S option, the v3 continuous search and the regret split exist only in v5. Added: `methods/baselines.py`, `methods/baselines2.py` (as in round 2, one key renamed: round 1's `bope_then_pick` is `bope_then_pick_k10` here because v5 has its own `bope_then_pick`; the residual engine's log also carries the regret split), new `methods/baselines3.py`, the three test files, registration lines in `methods/__init__.py`, the exclusion in `tests/test_methods.py`. No v5 method file is edited; `v5_R3` and the earlier copies are untouched. Code hash `e21d70f0ccbfa51d` (v5_R3: `e450d3c649c72ddc`). `pbo_v3_knownS` on lifted RE37 d = 20, seed 0, run from this copy reproduces its `v5_R3_dev` log query by query (`baselines/dev3/verify_unchanged3.out`).

## R3.1 The stuck runs of round 2: diagnosis and fix

**Diagnosis (from the round-2 logs, entry 12).** In both stuck runs the proxy's fitted amplitude is far too small and does not grow, the plausible set is 10–50 candidates within 0.02–0.05 of the recommendation, the answers to the pairs asked there are coin flips, and the recommendation does not move. Cause: rounds 1–2 fitted the proxy's scale (or weights) as a point estimate inside the prior mean, so its uncertainty was not in the posterior variance. The plausible set then excluded, as if with certainty, every design the current proxy estimate ranked below its own optimum; when that estimate was wrong early, the set collapsed onto the proxy's optimum and only near-ties were asked, whose answers kept the amplitudes small. A defect of my adaptation — both source papers infer the proxy's weight with its uncertainty — not of the approach.

**Fix (`baselines3.py`).** The weights are marginalised: latent = Σ_j w_j φ_j(x) + δ(x), w_j = scale_j·(2 + u_j), u_j ~ N(0, s²_p), so the proxy enters the GP kernel as a linear term with one variance hyperparameter s²_p (the amplitude prior of every other component) and the prior mean is the round-2 prior centre. No new constant. Consequence to state: the weights are centred on positive values but their sign is not hard-constrained.

**Check (entry 13; round-2 development task, v2 candidate sets so that only the model differs).** The hard-stuck states are gone (`_wlin` seed 2: 6.08 → 1.12 s; `_lin_sched` seed 2: 1.97 → 0.25 s). But my stated expectation — no run above 1 s after comparison 50 — is **not met**: two of six runs end on a plateau above 1 s (`_wlin` seed 2 at 1.1–1.4; `_lin_sched` seed 0 at 1.7) and the early comparisons are slower than round 2's on three. The diagnosis explains the hard-stuck runs and is incomplete beyond that.

**Decision, by the rule written before the check.** The marginalised model is used for all round-3 arms. **`_wlin` is not cleared and is excluded from the round-3 task files** (`residual_two_phase_wlin_knownS` and `_wlin_v3` are registered and tested, not scheduled). The matched-schedule arms are not part of round 3. The round-2 runs of `_wlin`, `_wlin_sched` and `_lin_sched` now on the nodes use the point-estimate model and should be reported with this defect named.

## R3.2 Arms

All use the v3 engine's search exactly as `v5_R3` configures it (per-round continuous maximiser of the posterior mean, 16 optimistic challengers, the pool; max-variance pair in the plausible set, β = 1; the common continuous recommendation), the v2/v3 priors, and the baseline's own simulation schedule: all N_def = 2(d + 1) + 50 simulations before the first design comparison (152 at d = 50).

| arm | proxy | residual GP on | told |
| --- | --- | --- | --- |
| `residual_two_phase_lin_knownS` | equal-weight linear guess, weight marginalised | x_S | S |
| `residual_two_phase_trueg_knownS` | the true g (bound favourable to the baseline), weight marginalised | x_S | S and g |
| `bope_then_refine_knownS` | BOPE's ĝ after 20 outcome comparisons (frozen), weight marginalised; then 80 design comparisons | x_S | S |
| `residual_two_phase_lin_v3`, `_trueg_v3`, `bope_then_refine_v3` | as above | all of x | (`_trueg`: g) |

The `_v3` arms are the references without S on the same engine, so that the only difference from the known-S arm is the residual's input. (`K5` runs the round-1 `residual_two_phase_lin` / `_trueg` — v2 search, point-estimate scale — from the round-1 copy; those are a different engine.)

**`mobo_pick_refine_knownS`: not built.** It is well-defined (the refinement model would be `pbo_v3_knownS`'s additive kernel) but adds nothing to the question: after its 20 front comparisons it *is* `pbo_v3_knownS`, which is already in K1, started from a front design; its duel model has no outcome model, so it faces the same 50-dimensional g∘h that leaves `pbo_v3_knownS` at 3.7 s. Its stage 1 at d = 50 (50 rounds of qLogNEHVI on 152 simulations) could not be timed within my compute. The simulator-based "known S" question is answered by the three arms above.

## R3.3 Development results — lifted RE37, d = 50 (DEVELOPMENT; regret in s; not evidence)

Reference on the same task (notes/26, 10 seeds): `ours_v3_knownS` 0.30 ± 0.07, `sim_design_composite_v3_knownS` 0.16 ± 0.03, `pbo_v3_knownS` 3.65 ± 0.37.

| arm | seed | regret/s at 10, 20, …, 100 | R100 = g∘h part + a part | N_S / N_O / N_D | s; peak GB |
| --- | --- | --- | --- | --- | --- |
| `residual_two_phase_lin_knownS` | 0 | 10.33, 11.10, 7.89, 2.97, 2.75, 2.79, 2.77, 2.80, 2.81, 2.78 | 2.78 = 2.50 + 0.29 | 152 / 0 / 100 | 220; 0.83 |
| | 1 | 12.82, 8.08, 2.39, 2.35, 2.59, 2.55, 2.60, 2.54, 2.53, 2.53 | 2.53 = 2.33 + 0.20 | 152 / 0 / 100 | 250; 0.69 |
| `residual_two_phase_trueg_knownS` | 0 | 9.30, 5.22, 0.42, 0.32, 0.36, 0.39, 0.31, 0.41, 0.28, 0.25 | 0.25 = 0.20 + 0.04 | 152 / 0 / 100 | 253; 0.81 |
| | 1 | **22.06, 22.03, 22.01, 22.00, 21.99, 21.98, 21.98, 21.98, 21.97, 21.96** | **21.96 = 0.58 + 21.38 — never moves (defect, see below)** | 152 / 0 / 100 | 225; 0.66 |
| `bope_then_refine_knownS` | 0 | 5.84, 6.56, 3.68, 1.68, 0.26, 0.17, 0.08, 0.15, 0.09, 0.11 | 0.11 = 0.05 + 0.06 | 152 / 20 / 80 | 489; 2.5 |
| | 1 | 12.85, 11.51, 2.95, 6.47, 1.41, 1.02, 1.10, 1.36, 1.20, 1.15 | 1.15 = 1.00 + 0.15 | 152 / 20 / 80 | 546; 2.5 |
| `residual_two_phase_lin_v3` (no S) | 0 | 18.98, 18.81, 19.03, 17.32, 14.74, 13.36, 13.04, 7.60, 7.34, 5.98 | 5.98 = 1.19 + 4.80 | 152 / 0 / 100 | 261; 0.85 |

**A second defect, found on the last development run, and its consequence: THE ROUND-3 ARMS ARE NOT READY FOR THE HELD-OUT RUN.** `residual_two_phase_trueg_knownS`, seed 1, never moves from 22 s. In its log every one of the 100 pairs is the proxy's optimum against a design more than 0.9 away, the plausible set is the whole candidate set at every round (≈ 500 of 530), and the largest pair uncertainty stays at 11.0 from the 5th comparison to the last. Cause: with the weights marginalised, the pair with the largest posterior variance is the pair with the largest *proxy difference* (its variance is the weight's uncertainty times that difference). Its answer is a foregone conclusion, a saturated logistic answer has almost no curvature, so under the Laplace approximation it does not reduce the weight's variance; the weight's uncertainty also keeps every design "plausible" (the upper bound grows with the same proxy difference as the mean falls). The same pair type is then asked forever and the residual on x_S learns nothing (correlation of its a part with the truth 0.06). This is the decided-pairs pathology that notes/13 found for EUBO, reintroduced by my fix through the pair rule. It appeared in 1 of the 7 d = 50 runs; the other six show normal traces (plausible set 30–100 of ≈ 550 from comparison 20, uncertainty falling to 0.2–0.6), but the defect is in the shared model, so every round-3 arm is exposed to it.

I had used my compute when this appeared, so it is **not repaired**. The task files are generated but parked in `baselines/tasks3/NOT_READY/` so that they cannot be launched by path. What I would do next, and what it needs (about 25 CPU-minutes on RE37): keep the marginalised weight in the *plausible set* but form the pair rule's variance from the residual GP plus the proxy term **after the weight is conditioned on the duels with a finite-curvature floor**, or simply return to the round-2 point-estimate scale for the two proxies where it never failed (`_trueg`: 9 of 9 native development runs clean across rounds 1–2; `bope_then_refine`: 3 of 3) and keep the marginalised weight only where the point estimate failed (guessed proxies); then three seeds of each arm at d = 50 with the trace check above (share of pairs > 0.9 apart, size of the plausible set) as an acceptance test written first. Until then the numbers in this table are illustrations of what the arms do when the defect does not strike, nothing more.

## R3.4 Predictions for the held-out run (d = 50 cells of RE34, RE35, RE41, RE42, RE61; written before it)

Δ = regret(baseline) − regret(`ours_v3_knownS`) at 100 comparisons, mean over the 10 seeds of a cell; "on k of 5" counts problems.

| | statement | I expect | refuted if |
| --- | --- | --- | --- |
| **K-a** | `residual_two_phase_trueg_knownS` ties ours: \|Δ\| < 0.5 s on ≥ 4 of 5. | Holds. Given g, the simulator and S it is ours without having to learn g. | \|Δ\| ≥ 0.5 s on 2 or more problems. |
| **K-b** | **`bope_then_refine_knownS` ties ours: \|Δ\| < 0.5 s on ≥ 4 of 5.** | **Holds** (development: 0.11 and 1.15 on two seeds against 0.30). Less sure on RE42 (g = target-then-min, a sharper trade-off for 20 outcome comparisons) and RE61 (five outcomes). | Δ ≥ 0.5 s on 2 or more problems — then freezing ĝ after 20 comparisons costs something that the joint model recovers. |
| **K-c** | `residual_two_phase_lin_knownS` is worse than ours by ≥ 1 s on ≥ 4 of 5, and the deficit is in the g∘h part (its a part < 1 s). | Holds (development: 2.78 and 2.53, g∘h part 2.5 and 2.3). A guessed trade-off leaves an error in all d coordinates that a residual on x_S cannot absorb. | Δ < 1 s on 2 or more problems: the linear guess is then good enough there, and "some model of g" is not needed on those problems. |
| **K-d** | S is what the simulator-based arms need at d = 50: each `_v3` reference is worse than its known-S version by ≥ 1 s on ≥ 4 of 5 for `_trueg` and `bope_then_refine`. For `_lin` I make no directional prediction (without S the residual can absorb the proxy's error but must find 3 of 50 coordinates; development: 5.98 against 2.78 and 2.53). | Holds for the two. | fewer than 4. |
| **K-e** | The known-S arms with a usable g (`_trueg_knownS`, `bope_then_refine_knownS`) are flat in d: regret at d = 50 within 0.5 s of the native cell on ≥ 4 of 5. | Holds. | fewer than 4. |

**What this comparison decides, and what I expect.** If K-b holds, `ours_v3_knownS` adds nothing at 100 comparisons beyond "simulator + known S + a trade-off learned from 20 outcome comparisons, then design comparisons on x_S": a two-phase method with a frozen ĝ does as well. I expect that outcome. What would remain for the paper is the framework (measured part through the simulator, unmeasured part by design comparisons on the coordinates it depends on) and the K-c result that a *guessed* trade-off is not enough; not joint learning, not outcome comparisons beyond a first block, not the adaptive rule. notes/26 already reports that `sim_design_composite_v3_knownS`, which asks no outcome comparison at all, matches ours; K-b would add that learning g separately and first is also sufficient.

## R3.5 Task files

**Superseded by R3.7.** (These pre-repair files are now `baselines/tasks3/superseded_marginalised_not_validated/*.superseded_do_not_run`.) `baselines/make_baseline_tasks3.py` → `baselines/tasks3/` (+ `estimates.json`): exactly the 23 cells of `results_v5/tasks/K1_heldout_core.tasks` (argument lines parsed from that file), seeds 0–9, budget 100, checkpoints every 10, output `/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/`, code directory `…/code_snapshots/v2_584c521_baselines3`. The copy's caches are v5_R3's, so `u_opt` and the reference levels are those of K1's logs.

| file | arms | runs | core-hours | NPAR | node wall | measured |
| --- | --- | --- | --- | --- | --- | --- |
| `K6_baselines_knownS.tasks` | `residual_two_phase_lin_knownS`, `_trueg_knownS`, `_lin_v3`, `_trueg_v3` | 920 | 36 | 126 | about 27 min; allow 45 | d = 50: 220–261 s per run, peak 0.81–0.85 GB (login node) |
| `K6_baselines_knownS_bope.tasks` | `bope_then_refine_knownS`, `bope_then_refine_v3` | 460 | 35 | **96** | about 32 min; allow 1 h | d = 50: 489 s per run, peak **2.5 GB** (m = 2) |

Only d = 50 on RE37 (m = 2) was measured; other d are scaled by the measured times of `sim_design_composite_v3_knownS`; `_trueg_v3` and `bope_then_refine_v3` were not run at d = 50 and are taken as their siblings; the dependence on the number of outcomes (RE61: m = 5; RE41, RE42: m = 3) is not measured for either time or memory — hence NPAR = 96 for the BOPE file, and fewer if any run is killed (a killed run leaves no `.failed` record: count 230 logs per arm).

## R3.6 Limitations of round 3

0. **The shared model of the round-3 arms has an unrepaired defect (R3.3).** Everything below is secondary to that.
1. One or two seeds per arm at d = 50 on one problem; no d = 20 run; two reference arms not run at all at d = 50.
2. The fix was not fully validated (R3.1): plateaus of 0.8–1.7 s remain in some native-task runs with a guessed or learned-weights proxy. `lin_knownS`'s predicted deficit (K-c) could therefore be partly my adaptation; its regret split (g∘h part against a part) is the check — a proxy-error deficit sits in the g∘h part.
3. The round-3 arms differ from the round-1/2 residual arms in two ways at once (v3 search; marginalised weights). They are comparable with each other and with the v3 known-S methods, not with K5.
4. Tests: `test_baselines3.py` passes (10 tests, incl. every round-3 arm on lifted RE37 d = 10: same seed → same log, budgets, residual on x_S only when told S). The ported round-1/2 test files and v5's own suite were **not** rerun in this copy (compute); run `python -m pytest pmpbo/tests -q` from the copy on a node before relying on the ported round-1/2 names. The round-3 arms do not depend on them.
5. All simulations are up front for these arms (152 at d = 50); `ours_v3_knownS` also ends at 152 there (paced), so the count is equal at d = 50, the timing is not.
6. Compute used on the login node for round 3: about 45 CPU-minutes; never more than two processes.

## R3.7 Repair round, validation and freeze (after the manager's decision; ledger entries 16–20)

**Repair.** The registered round-3 arms now use the round-2 **point-estimate scale**: latent = c·p(ĥ(x)) + δ(x_S), one scale c fitted on the Laplace evidence with the residual's hyperparameters, posterior variance from the residual GP alone (`baselines3.py`: `_PProxy`, `PResidual`, `PBopeRefine`). The marginalised-weights classes of R3.1 remain in the file, registered under no name. Why this and not the marginalised model: the defect of R3.3 was confirmed by replaying the 100 recorded duels of the failed run through both models — with marginalised weights the pair rule keeps choosing a pair spanning 97 % of the proxy range with posterior sd 11.6 after 3 and after 100 answers, and 48 of 49 candidates stay plausible; with the point-estimate scale it chooses a pair with no proxy gap and sd 0.85. Those recorded duels are the regression test (`tests/fixture_decided_pairs.json`, `test_defect_of_marginalised_weights_…`). The point-estimate scale is the model whose own failure (R3.1) appeared only with guessed or learned proxies; for BOPE's ĝ and the true g it showed none in rounds 1–2.

**Acceptance test, written before the validation runs** (`baselines/dev3/acceptance.py`; ledger entry 16): T1 share of design duels between designs > 0.9 apart ≤ 0.40; T2 longest run of such duels sharing a design with the previous one ≤ 5; T3 plausible set ≤ 50 % of the candidates at the 50th and the last design duel; T4 largest pair uncertainty at the end ≤ ½ of its value at the 5th duel; T5 regret at 70–100 never > 1 s above its value at 60; T6 unmeasured part of the final regret ≤ 3 s. All four runs must pass all six; failing arms are excluded, not iterated. On the pre-repair logs the failed run fails five of the six; the six healthy known-S runs pass all six.

**Scope.** Three seeds at d = 50 plus one at d = 20 costs about 33 CPU-minutes for the BOPE arm and about 15 for each residual arm; the authorised budget covered one arm. I validated **`bope_then_refine_knownS`**, the arm that decides the question (no oracle information). **Excluded from K6, for lack of validation, not for a known failure:** `residual_two_phase_trueg_knownS`, `residual_two_phase_lin_knownS`, the `_v3` references without S; `_wlin` also for its own unresolved plateaus (R3.1). They are registered and unit-tested in the frozen copy and can be validated and run later by the same procedure.

**Validation — DEVELOPMENT, lifted RE37 (regret in s; R100 = g∘h part + a part; all six criteria passed in all four runs):**

| d | seed | regret at 10, 20, …, 100 | R100 | CPU s; peak GB |
| --- | --- | --- | --- | --- |
| 50 | 0 | 5.84, 6.56, 8.13, 1.23, 0.48, 0.14, 0.13, 0.11, 0.06, 0.08 | 0.08 = 0.01 + 0.08 | 542; 2.5 |
| 50 | 1 | 12.85, 11.51, 3.63, 1.44, 1.40, 1.29, 1.35, 1.57, 1.40, 1.35 | 1.35 = 0.93 + 0.41 | 573; 2.5 |
| 50 | 2 | 9.51, 11.22, 3.34, 0.60, 0.25, 0.27, 0.30, 0.28, 0.36, 0.38 | 0.38 = 0.18 + 0.20 | 657; 2.5 |
| 20 | 0 | 6.54, 7.99, 9.05, 2.70, 0.35, 0.09, 0.06, 0.02, 0.08, 0.07 | 0.07 = −0.01 + 0.07 | 253; 1.3 |

d = 50 mean 0.60 s (ours_v3_knownS on this task: 0.30 ± 0.07 over 10 seeds). Seed 1's 1.35 s sits mostly in the measured part (0.93): the ĝ frozen after 20 outcome comparisons, not a trace defect.

**Checks.** Full test suite of the frozen copy: 155 passed, 0 failed (v5's suite, the ported round-1/2 files, round 3). Existing methods reproduce their `v5_R3_dev` logs query by query and checkpoint by checkpoint from this copy: `ours_v3_knownS` (native RE37, seed 0, 152 queries), `pbo_v3_knownS` (native seed 0 and lifted d = 20 seed 0). The first full-suite run found one port bug in my round-2 code (`mobo_pick_refine`'s pick-phase checkpoints lacked v5's regret split); fixed by one line, which `bope_then_refine_knownS` does not reach — the validation runs were at the pre-fix hash `d02af252920b8944`, which differs from the frozen code by that line only.

**Freeze.** `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines3`, code hash **`a7c52214b133bf5b`** (a copy of `v5_R3` with the baseline modules ported in).

**Predictions (R3.4), unchanged.** K-b (`bope_then_refine_knownS` ties ours: |Δ| < 0.5 s on ≥ 4 of 5 problems at d = 50) and K-e for that arm (flat in d: d = 50 within 0.5 s of the native cell on ≥ 4 of 5) are the predictions this run tests. K-a, K-c, K-d and K-e for `_trueg` concern excluded arms and are **void** for this run.

**K6 task file.** `baselines/tasks3/K6_baselines_knownS_bope.tasks`: `bope_then_refine_knownS` on the 23 cells of `results_v5/tasks/K1_heldout_core.tasks` (argument lines parsed from it) × seeds 0–9 = **230 runs**, output `/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/`, code directory above. **NPAR = 96.** Estimate 19 core-hours, about 20 min wall on one node at 96 parallel (allow 45 min); longest single run about 10 min (d = 50). Measured on RE37 (m = 2): 542–657 s and 2.5 GB at d = 50, 253 s and 1.3 GB at d = 20; d = 4 and 10 are scaled, not measured; time and memory for m = 3 (RE41, RE42) and m = 5 (RE61) are not measured — 96 × 2.5 GB leaves headroom for about twice the measured memory per run on a 488 GB node. A killed run leaves no `.failed` record: count 230 logs. There is no fast residual file in K6 (its arms are excluded).

## R3.8 Validation of the two residual known-S arms and K7 (after K6 was launched; ledger entries 21–22)

`residual_two_phase_lin_knownS` and `residual_two_phase_trueg_knownS` were validated in the frozen copy **without any code change** (same copy and hash as K6: `v2_584c521_baselines3`, `a7c52214b133bf5b`), with the six criteria of ledger entry 16 unmodified, on lifted RE37 only. Both pass in all four runs each; no repair attempt was needed. Nothing under the held-out or K6 directories was read.

DEVELOPMENT, lifted RE37 (regret in s at 100 comparisons = g∘h part + a part):

| arm | d = 50, seeds 0 / 1 / 2 | d = 20, seed 0 |
| --- | --- | --- |
| `residual_two_phase_trueg_knownS` | 0.25 / 0.24 / 0.24 (g∘h 0.13–0.22) | 0.09 |
| `residual_two_phase_lin_knownS` | 2.72 / 2.53 / 2.47 (g∘h 2.33–2.64; a ≤ 0.18) | 1.91 (g∘h 1.67) |

For reference on the same task: `ours_v3_knownS` 0.30 ± 0.07, `bope_then_refine_knownS` 0.60 (three seeds). The seed on which the marginalised model sat at 21.96 s now ends at 0.24 s. `lin_knownS` has a healthy trace and is limited by its guessed proxy: its deficit is entirely in the measured part.

**Predictions:** K-a (`trueg_knownS` ties ours within 0.5 s on ≥ 4 of 5 problems at d = 50), K-c (`lin_knownS` ≥ 1 s worse on ≥ 4 of 5, deficit in the g∘h part, a part < 1 s) and K-e for `_trueg` (flat in d) are reinstated exactly as written in R3.4 and are tested by K7. K-d stays void (the references without S are not validated and not run).

**K7.** `baselines/tasks3/K7_residual_knownS.tasks`: the two arms × the 23 cells of K1 × seeds 0–9 = **460 runs**, output `/pscratch/sd/i/istewart/prefbo_runs/v5_K7_residual_knownS/`, code directory as K6. **NPAR = 126.** About 19 core-hours, about 17 min wall on one node (allow 40); longest run about 5 min. Measured on RE37 (m = 2): 221–300 s and 0.67–0.79 GB at d = 50, 100–122 s and 0.5 GB at d = 20; native d and d = 10 are taken as the d = 20 time (not measured); m = 3 and m = 5 not measured. Count 230 logs per arm afterwards.

## R3.9 Sensitivity arm `bope_then_refine_knownS_o40` (K6b; added after the independent reviewer's caveat; ledger entries 23–24)

The reviewer found `bope_then_refine_knownS` fair with one caveat that favours ours: ĝ is frozen after 20 outcome comparisons, possibly too few on RE42 (target-then-min) and RE41. Declared before any run of it: the same arm with **40 outcome comparisons, then 60 design comparisons**, nothing else changed; one value only; all 23 cells, so no cell is chosen after the fact. The frozen copy could not express this by an option, so it lives in a new copy, `…/code_snapshots/v2_584c521_baselines4` (hash `74a8875478106ae5`): the factory gets a share argument whose default is the old constant, plus one registry line. From that copy the K6 arm reproduces my lifted-RE37 validation log query by query; the new arm asks 40 + 60 at budget 100 (test) and 12 + 18 at budget 30 (smoke run on lifted RE37 d = 20). It was not put through the six-criteria validation (one smoke run only) and was not timed at full budget on a lifted task. Task file `baselines/tasks3/K6b_btr_knownS_o40.tasks`, 230 runs, output `/pscratch/sd/i/istewart/prefbo_runs/v5_K6b_btr_o40/`, NPAR 96, about 19 core-hours by the K6 arm's times (allow 1 h). To be reported as a sensitivity arm next to K6, whichever way it comes out.
