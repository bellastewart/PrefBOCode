# 04 — Pilot: RE37, one problem end to end (2026-11-30)

**Status of the evidence.** One problem (RE37, d = 4), one g (Chebyshev), 5 seeds (0–4) per cell, budget 60 human comparisons. This is weak evidence: differences smaller than about 2 SE below should be read as "not distinguishable". All numbers come from the logs in `results/pilot_re37/` via `code/scripts/summarize.py` (full output: `results/pilot_re37/summary.md`); nothing is typed in by hand or extrapolated except where marked. Figure: `figures/pilot_re37.png`.

## Setup

- Task: RE37 (rocket injector), outputs normalized to [0, 1], larger is better. h = outputs 1–2 (measured), a = output 3 (held back). g = smoothed augmented Chebyshev, uniform weights. U = g(h(x)) + λ·c_a·a_raw(x), c_a = 0.341 so that λ = 1 means sd(a) = sd(g∘h) = 0.0766.
- Human: Bradley–Terry, s = 0.00843 (rule: 20 % error on random pairs among the top-10 % designs by g∘h). Consequence that matters below: over the whole design space sd(U)/s is 9.1 (λ = 0) and 12.5 (λ = 1); a random pair of designs is answered wrongly only 4 % of the time.
- Budget per run: 60 human comparisons; methods with a simulator get 10 Sobol simulations + 1 per 2 comparisons = 40 in total. Two-phase methods: 30 outcome then 30 design comparisons. Recommendation every 5 comparisons; regret = U(x*) − U(x̂) in raw U units (1 s = 0.0084).
- Methods (what each may see is in `code/pmpbo/README.md`): the five requested (oracle, bope, pbo_eubo, ours_two_phase = offset model, separate_sum) plus the scope additions: ours_joint (joint additive pairwise model, two-phase), ours_joint_interleaved, sim_design_composite (joint model, no outcome comparisons), ours_two_phase_fixedhp (offset model with default kernel hyperparameters).
- Compute: 90 runs, 4 processes × 1 torch thread on the login node, **1892 s wall in total (31.5 min)**, 0 failed runs, 0 fit exceptions. No Slurm job was submitted.
- Not tuned: every setting above was fixed before the pilot ran; the pilot was run once. The only pre-pilot changes were compute knobs and a bug-level fix in the fitting call, both made on seed 0 before the pilot and listed under "Changes made before the pilot".

## Final regret at 60 comparisons (mean ± SE over 5 seeds)

| Method | N_S / N_O / N_D | λ = 0 | λ = 1 | λ = 1 median |
| --- | --- | --- | --- | --- |
| ours_joint (two-phase) | 40 / 30 / 30 | 0.0022 ± 0.0006 | 0.0278 ± 0.0149 | 0.0057 |
| ours_joint_interleaved | 40 / 30 / 30 | 0.0047 ± 0.0015 | 0.0155 ± 0.0062 | 0.0197 |
| ours_two_phase (offset) | 40 / 30 / 30 | 0.0021 ± 0.0010 | 0.0828 ± 0.0180 | 0.0967 |
| ours_two_phase_fixedhp | 40 / 30 / 30 | 0.0036 ± 0.0013 | 0.0760 ± 0.0084 | 0.0813 |
| sim_design_composite | 40 / 0 / 60 | 0.0062 ± 0.0024 | 0.0609 ± 0.0172 | 0.0628 |
| bope | 40 / 60 / 0 | 0.0016 ± 0.0010 | 0.1015 ± 0.0018 | 0.1000 |
| pbo_eubo | 0 / 0 / 60 | 0.0216 ± 0.0069 | 0.0222 ± 0.0060 | 0.0249 |
| separate_sum | 40 / 30 / 30 | 0.0093 ± 0.0031 | 0.0310 ± 0.0123 | 0.0301 |
| oracle (70 evaluations of U) | – | < 0.0001 | < 0.0001 | – |

Smallest regret at any checkpoint of any run: 2.4e-6 (never negative, so the cached optima hold).

## Does the expected pattern appear?

1. **BOPE has a regret floor at λ = 1: yes.** 0.1015 ± 0.0018, all five seeds between 0.097 and 0.108, flat from 40 comparisons on. It converges to the λ = 0 optimum (x ≈ (0.39, 0.97, 0, 0)), whose regret under λ = 1 is 0.0965.
2. **Ours ≈ BOPE at λ = 0: yes, within noise.** ours_two_phase − bope = +0.0005 ± 0.0003 (paired), ours_joint − bope = +0.0006 ± 0.0013. All three are at 0.2–0.3 s. The interleaved schedule is somewhat worse (0.0047 ± 0.0015).
3. **Ours beats BOPE at λ = 1: yes for the joint model, barely for the offset model.** ours_joint − bope = −0.074 ± 0.015 (5/5 seeds), interleaved − bope = −0.086 ± 0.005 (5/5). The requested offset two-phase method: −0.019 ± 0.018 (4/5 seeds, but four of its five runs end at 0.096–0.108, i.e. on the BOPE floor).
4. **Ours beats PBO: at λ = 0 yes; at λ = 1 NO, not at this dimension.** λ = 0: ours_two_phase − pbo = −0.0195 ± 0.0070 (5/5), ours_joint − pbo = −0.0194 ± 0.0070 (4/5). λ = 1: ours_joint − pbo = +0.0055 ± 0.0194 (3/5), interleaved − pbo = −0.0068 ± 0.0100 (4/5), **offset two-phase − pbo = +0.061 ± 0.020 (1/5): the offset method as specified loses clearly to plain PBO.** d = 4 is PBO's home turf, so a tie was the most the proposal predicted here; the offset method losing was not predicted.
5. **Naive sum:** separate_sum is worse than ours at λ = 0 (ours_two_phase − separate = −0.0072 ± 0.0028, 5/5) but *better* than the offset method at λ = 1 (0.031 against 0.083) and equal to ours_joint within noise. So this pilot does not show that the offset construction beats the naive combination.

### Do outcome comparisons help relative to sim_design_composite (equal human budget)?

Suggestive, not established. Paired differences in final regret (negative = outcome comparisons help):

| λ | ours_joint − composite | interleaved − composite |
| --- | --- | --- |
| 0 | −0.0040 ± 0.0029 (4/5 seeds) | −0.0015 ± 0.0032 (2/5) |
| 1 | −0.033 ± 0.029 (3/5) | −0.045 ± 0.020 (4/5) |

Every point estimate favours using outcome comparisons, the largest is about 2.3 SE, and with 5 seeds none of this is conclusive. A second, unexpected fact: **sim_design_composite is worse than plain PBO at λ = 1 (+0.039 ± 0.013, 0/5 seeds)**, i.e. giving a design-comparison learner the simulator and the composite kernel made it worse in this pilot. I read that as a symptom of the pair-selection problem below rather than as evidence about the composite kernel itself, but that is an interpretation, not a tested claim.

The "narrow achievable range of g, far-apart hypothetical outcome pairs" configuration was **not run**: our outcome comparisons are between predicted outcome vectors of designs (EUBO-ζ), so testing it needs a new query generator over hypothetical outcome boxes. That is a design decision, not a cheap switch.

## Is the advantage at λ = 1 from actually learning a?

Centred RMSE on 512 fixed Sobol designs, latent scale (utility / s), mean over 5 seeds, λ = 1. Reference "a = 0": RMSE of â ≡ 0 is 9.09; for the total utility the reference is the method's own ĝ(ĥ(x)) used alone.

| Method | comparisons | RMSE â | a = 0 reference | corr(â, a) | RMSE Û | Û with a = 0 | sd(U/s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 40 (10 design) | 8.61 | 9.09 | 0.66 | 10.79 | 11.12 | 12.46 |
| ours_joint | 60 (30 design) | 8.57 | 9.09 | 0.72 | 10.72 | 11.11 | 12.46 |
| ours_joint_interleaved | 20 (10 design) | 8.35 | 9.09 | 0.75 | 10.52 | 11.08 | 12.46 |
| ours_joint_interleaved | 60 (30 design) | 8.07 | 9.09 | 0.84 | 10.35 | 11.10 | 12.46 |
| ours_two_phase (offset) | 40 | 8.66 | 9.09 | 0.24 | 10.81 | 11.05 | 12.46 |
| ours_two_phase (offset) | 60 | 8.64 | 9.09 | 0.39 | 10.85 | 11.10 | 12.46 |
| ours_two_phase_fixedhp | 60 | 8.91 | 9.09 | 0.64 | 10.98 | 11.10 | 12.46 |
| sim_design_composite | 60 (60 design) | 8.48 | 9.09 | 0.71 | 10.86 | 11.40 | 12.46 |

Reading:
- **In RMSE terms a is barely learned**: 5–11 % below the a = 0 reference after 30 design comparisons, for both models. This agrees with the reviewer's warning in `notes/07`.
- **What is learned is the shape, not the size.** The joint model's â correlates 0.7–0.84 with a, but its amplitude is far too small; the same holds for g: corr(ĝĥ, g∘h) ≈ 0.9 with a regression slope of only 0.24–0.26 (the estimate has a quarter of the true amplitude on the latent scale). The fitted relative variance ρ of the a-kernel is 0.09–0.29 at λ = 1, where equal variances would be about 1.
- The regret gain over BOPE at λ = 1 therefore comes from getting the *direction* of a roughly right (enough to move the argmax from x1 ≈ 0.39 to x1 ≈ 1), which the joint model does after about 10–15 design comparisons (regret drops between 30 and 45 comparisons for two-phase, by 20 for interleaved). It does not come from an accurate â. The offset model's â has correlation 0.24–0.39 and mostly fails to move the argmax.
- Fixed hyperparameters for the offset a-model: no clear difference in regret (fixedhp − fitted = −0.007 ± 0.024 at λ = 1, +0.0015 ± 0.0014 at λ = 0); higher corr(â, a) (0.64 against 0.39) but worse RMSE.

## Diagnosis

**D1. Pair selection: almost every EUBO comparison has a predetermined answer.** Recomputing the true utility gap of every EUBO-chosen pair from the logs: the median gap is 33–49 s and 93–99 % of pairs have a gap above 3 s (answer ≥ 95 % determined) for every method and both query types (outcome pairs of BOPE: 94 %; design pairs of PBO: 93–95 %; of the offset model: 99 %; exception: joint-model design pairs at λ = 0, 72–75 %). The typical pair is "current best versus a far-away design" (mean distance between the two designs 1.0–1.5 in the unit 4-cube). Mechanism, seen in the seed-0 query logs: with a logit likelihood and the Laplace approximation, a comparison that is already saturated adds almost no curvature, so the loser keeps close to its prior variance while its mean sits only a few units below the winner; E[max] of that pair stays large and EUBO asks essentially the same question again (in sim_design_composite, λ = 1, seed 0, the corner (0, 1, 1, 1) is one side of 26 of the 60 design comparisons and the incumbent near (1, 0.9, 0, 0) of 51). This is the common cause of: amplitudes shrunk to a quarter, RMSE barely moving after 20 comparisons, methods freezing on a recommendation early (most curves are flat after 20–40 comparisons), and the composite baseline losing to PBO. It affects baselines and our methods alike, so it distorts the whole comparison, not only ours.

**D2. The offset model inherits a shrunk, frozen ĝ.** The offset is ĝ(ĥ(x)) with a quarter of the true amplitude, frozen after phase 1. The a-model then has to explain the missing three quarters of g∘h as well as a, over the full design space, with 30 comparisons that (D1) are 99 % predetermined duels against the BOPE optimum. Result: corr(â, a) ≤ 0.39 and four of five runs stay on the BOPE floor. The joint model avoids the frozen offset and does better (offset − joint = +0.055 ± 0.017 at λ = 1, joint better in 5/5 seeds).

**D3. Noise regime.** The noise rule (20 % error among top-10 % designs) makes the human nearly noise-free over the space as a whole (sd(U)/s = 9–12). That is what makes far-apart pairs uninformative. The rule was fixed in advance and I did not change it; it is an experimental-design choice that the conclusions depend on.

**D4. Hyperparameter fitting is not clean.** Of the pairwise hyperparameter fits, 2619 ended with L-BFGS-B "ABNORMAL" (line-search failure) and 1 at the 50-iteration limit: 17–46 per run of roughly 60–90 fits. Hyperparameters are kept at the last iterate, no exception occurred, but this means the Laplace evidence is not being optimized reliably (inexact gradients through the scipy MAP solve is the likely cause; not verified). BoTorch's stock `fit_gpytorch_mll` hides this by retrying from prior draws and then raising; on seed 0 it raised in 17–30 fits per run before I replaced the call.

**D5. High variance across seeds at λ = 1.** ours_joint per-seed final regret: 0.063, 0.065, 0.003, 0.002, 0.006 (two runs stuck at x1 = 1 but the wrong x3, three near-optimal). PBO: 0.025 in three seeds (same local corner), 0.0001, 0.036. Means over 5 seeds are dominated by which runs get stuck.

**Not the cause, as far as the logs show:** the outcome GP (RMSE of ĥ on the test designs 0.02–0.06, mean 0.03, on the unit outcome scale), the scoring (no negative regret), fit exceptions (none), or the offset machinery itself (unit tests plus the reviewer's independent solver).

One more observation, single runs only (timing runs, seed 0, λ = 1, `results/timing_padded/`): with padding, ours_joint ended at regret 0.093 (D = 20) and 0.096 (D = 50), i.e. on the BOPE floor, while pbo_eubo at D = 50 ended at 0.050. One seed each, so not evidence, but it is the opposite of the headline claim and should be checked first in the dimension sweep.

## Candidate fixes, ranked by how principled they are

1. **Replace EUBO pair selection by the proposal's own rule** (optimistic maximizer versus pessimistic best under confidence bounds), or by an information-based rule (expected information about the argmax / BALD), which gives no credit to pairs whose answer is already determined. Directly targets D1, is what the theory analyses, and applies to both query types. Baselines keep EUBO (their published form), which then needs to be said plainly in the paper.
2. **Make the joint model the method; keep the offset model as an ablation.** Supported by this pilot (5/5 seeds at λ = 1) and by the theory note that motivated it; not a tuning choice.
3. **Decide the noise regime before more experiments, and report a sweep over s** (e.g. target error 0.2 / 0.3 / 0.4 or s as a fraction of sd(U)). Legitimate only if fixed in advance for all methods; the current rule may simply be too quiet to be realistic for near-ties.
4. **Fix or bypass hyperparameter fitting** (tighter MAP tolerance so the evidence gradient is consistent; or the fixed-kernel "theoretical" variant, which the fixed-hyperparameter run suggests costs little here). Targets D4.
5. **Phase split / schedule** (interleaving, or fewer outcome comparisons). Interleaved had the lowest mean regret at λ = 1 and the worst of ours at λ = 0; differences are within noise. Least principled: easy to over-fit to one problem.

I did not apply any of these and re-run; the table above is the first and only pilot run.

## Wall time per run (seconds; mean over 10 runs per method; 1 torch thread, 4 runs in parallel)

| Method | total (max) | model fitting | acquisition optimisation | recommendation | other |
| --- | --- | --- | --- | --- | --- |
| bope | 128 (156) | 25 | 101 | 1.4 | 0.4 |
| ours_joint | 110 (152) | 32 | 76 | 1.8 | 0.8 |
| sim_design_composite | 97 (129) | 26 | 69 | 1.3 | 0.4 |
| ours_joint_interleaved | 91 (97) | 27 | 63 | 1.2 | 0.3 |
| separate_sum | 81 (90) | 20 | 60 | 1.4 | 0.3 |
| ours_two_phase | 78 (92) | 17 | 59 | 1.1 | 0.3 |
| ours_two_phase_fixedhp | 77 (83) | 15 | 61 | 1.2 | 0.3 |
| oracle | 20 (23) | 13 | 7 | 0.0 | 0.1 |
| pbo_eubo | 19 (25) | 11 | 8 | 0.1 | 0.1 |

Acquisition optimisation is 65–80 % of the time for simulator methods; most of it is the qLogNEI simulation step (about 1.4–2 s each, 30 per run), not EUBO. Padded dimension, one timing run each (ours_joint, seed 0): D = 20: 126 s; D = 50: 187 s (N_S grows to 72 and 132 because the initial design is 2(D+1)); pbo_eubo at D = 50: 20 s. D = 100 was not measured.

## Changes made before the pilot (on seed 0 only)

- `fit_gpytorch_mll` replaced by a single warm-started L-BFGS-B run for pairwise models (see D4): the stock call retried from prior draws and raised in 17–30 fits per run and took 2–4× longer.
- Compute knobs for the simulation step: 64 outcome samples × 8 preference samples (BoTorch's `LearnedObjective` default is 16 preference samples), 4 restarts, 128 raw samples.
- torch default dtype set to float64: bocode 1.0.1's RE problems allocate outputs in the default dtype, which silently rounded objectives to float32.
- Guards from `notes/07` (offset swap always re-runs the MAP, |offset| < 500, finite MAP check, no input transform on offset models, stock Laplace MLL refused) with tests.

## Other problems through the wrapper

RE32, RE33, RE34, RE41: ranges, statistics and optimum compute in 0.1–2 s each (autograd works); RE33 is in the test suite. CTS1 runs mechanically (statistics 34 s, optimum 142 s with finite differences) but is **not validated**: constraints are ignored, the "optimum" (U = 2.36) is far above the best of 2048 Sobol points (0.81), which means the search left the percentile-normalized range, and no method was run on it.

## Open items

- Three-action main algorithm: not started (this note covers the two-phase fallback and the joint variants only).
- POP-BO, MR-LPF, fixed-weight MOBO baselines: not implemented.
- Robustness options (ties, flips, simulation noise) are implemented and unit-tested but were not used in the pilot.

## Appendix: full summarizer output

logs: ../results/pilot_re37; 90 runs; noise scale s = 0.00843; std(g∘h) = 0.0766

### λ = 0  (u_opt = -0.18999)

| Method | seeds | N_S / N_O / N_D | regret @20 | regret @40 | final regret @60 (mean ± SE) | median | final regret / s | min over seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0015 | 0.0022 ± 0.0012 | 0.0022 ± 0.0006 | 0.0023 | 0.3 | 0.0005 |
| ours_joint_interleaved | 5 (0–4) | 40 / 30 / 30 | 0.0094 ± 0.0030 | 0.0056 ± 0.0018 | 0.0047 ± 0.0015 | 0.0059 | 0.6 | 0.0007 |
| ours_two_phase | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0022 | 0.0020 ± 0.0010 | 0.0021 ± 0.0010 | 0.0013 | 0.2 | 0.0003 |
| ours_two_phase_fixedhp | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0022 | 0.0060 ± 0.0021 | 0.0036 ± 0.0013 | 0.0050 | 0.4 | 0.0004 |
| sim_design_composite | 5 (0–4) | 40 / 0 / 60 | 0.0102 ± 0.0068 | 0.0086 ± 0.0040 | 0.0062 ± 0.0024 | 0.0041 | 0.7 | 0.0003 |
| bope | 5 (0–4) | 40 / 60 / 0 | 0.0035 ± 0.0022 | 0.0016 ± 0.0010 | 0.0016 ± 0.0010 | 0.0010 | 0.2 | 0.0001 |
| pbo_eubo | 5 (0–4) | 0 / 0 / 60 | 0.0231 ± 0.0064 | 0.0219 ± 0.0070 | 0.0216 ± 0.0069 | 0.0295 | 2.6 | 0.0014 |
| separate_sum | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0022 | 0.0100 ± 0.0034 | 0.0093 ± 0.0031 | 0.0069 | 1.1 | 0.0030 |
| oracle | 5 (0–4) | 70 / 0 / 0 | 0.0011 ± 0.0006 | 0.0001 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 | 0.0 | 0.0000 |

### λ = 1  (u_opt = 0.13477)

| Method | seeds | N_S / N_O / N_D | regret @20 | regret @40 | final regret @60 (mean ± SE) | median | final regret / s | min over seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 5 (0–4) | 40 / 30 / 30 | 0.1031 ± 0.0073 | 0.0454 ± 0.0176 | 0.0278 ± 0.0149 | 0.0057 | 3.3 | 0.0019 |
| ours_joint_interleaved | 5 (0–4) | 40 / 30 / 30 | 0.0230 ± 0.0093 | 0.0167 ± 0.0063 | 0.0155 ± 0.0062 | 0.0197 | 1.8 | 0.0003 |
| ours_two_phase | 5 (0–4) | 40 / 30 / 30 | 0.1405 ± 0.0379 | 0.0819 ± 0.0202 | 0.0828 ± 0.0180 | 0.0967 | 9.8 | 0.0114 |
| ours_two_phase_fixedhp | 5 (0–4) | 40 / 30 / 30 | 0.1405 ± 0.0379 | 0.0882 ± 0.0073 | 0.0760 ± 0.0084 | 0.0813 | 9.0 | 0.0454 |
| sim_design_composite | 5 (0–4) | 40 / 0 / 60 | 0.1120 ± 0.0370 | 0.0640 ± 0.0175 | 0.0609 ± 0.0172 | 0.0628 | 7.2 | 0.0027 |
| bope | 5 (0–4) | 40 / 60 / 0 | 0.1405 ± 0.0379 | 0.1010 ± 0.0019 | 0.1015 ± 0.0018 | 0.1000 | 12.0 | 0.0969 |
| pbo_eubo | 5 (0–4) | 0 / 0 / 60 | 0.0571 ± 0.0361 | 0.0222 ± 0.0060 | 0.0222 ± 0.0060 | 0.0249 | 2.6 | 0.0001 |
| separate_sum | 5 (0–4) | 40 / 30 / 30 | 0.1405 ± 0.0379 | 0.0497 ± 0.0152 | 0.0310 ± 0.0123 | 0.0301 | 3.7 | 0.0001 |
| oracle | 5 (0–4) | 70 / 0 / 0 | 0.0002 ± 0.0002 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 | 0.0 | 0.0000 |

### Paired differences in final regret (same seeds; negative = first method better)

| λ | comparison | mean diff ± SE | seeds where first is better |
| --- | --- | --- | --- |
| 0 | ours_joint − bope | 0.0006 ± 0.0013 | 2/5 |
| 0 | ours_joint − pbo_eubo | -0.0194 ± 0.0070 | 4/5 |
| 0 | ours_joint − sim_design_composite | -0.0040 ± 0.0029 | 4/5 |
| 0 | ours_joint_interleaved − sim_design_composite | -0.0015 ± 0.0032 | 2/5 |
| 0 | ours_two_phase − bope | 0.0005 ± 0.0003 | 1/5 |
| 0 | ours_two_phase − pbo_eubo | -0.0195 ± 0.0070 | 5/5 |
| 0 | ours_two_phase − ours_joint | -0.0001 ± 0.0014 | 3/5 |
| 0 | ours_two_phase − separate_sum | -0.0072 ± 0.0028 | 5/5 |
| 0 | ours_two_phase_fixedhp − ours_two_phase | 0.0015 ± 0.0014 | 2/5 |
| 0 | sim_design_composite − pbo_eubo | -0.0154 ± 0.0079 | 3/5 |
| 0 | sim_design_composite − bope | 0.0046 ± 0.0018 | 0/5 |
| 1 | ours_joint − bope | -0.0737 ± 0.0146 | 5/5 |
| 1 | ours_joint − pbo_eubo | 0.0055 ± 0.0194 | 3/5 |
| 1 | ours_joint − sim_design_composite | -0.0331 ± 0.0294 | 3/5 |
| 1 | ours_joint_interleaved − sim_design_composite | -0.0454 ± 0.0200 | 4/5 |
| 1 | ours_two_phase − bope | -0.0187 ± 0.0175 | 4/5 |
| 1 | ours_two_phase − pbo_eubo | 0.0606 ± 0.0200 | 1/5 |
| 1 | ours_two_phase − ours_joint | 0.0551 ± 0.0174 | 0/5 |
| 1 | ours_two_phase − separate_sum | 0.0519 ± 0.0291 | 1/5 |
| 1 | ours_two_phase_fixedhp − ours_two_phase | -0.0068 ± 0.0240 | 4/5 |
| 1 | sim_design_composite − pbo_eubo | 0.0387 ± 0.0134 | 0/5 |
| 1 | sim_design_composite − bope | -0.0406 ± 0.0185 | 4/5 |

### Wall time per run, seconds (mean over seeds and λ; 1 torch thread, 4 runs in parallel)

| Method | runs | total | model fitting | acquisition optimisation | recommendation | other | fits not converged in 50 iters / run | fit exceptions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 10 | 110 (max 152) | 32 | 76 | 1.8 | 0.8 | 43.1 | 0 |
| ours_joint_interleaved | 10 | 91 (max 97) | 27 | 63 | 1.2 | 0.3 | 38.8 | 0 |
| ours_two_phase | 10 | 78 (max 92) | 17 | 59 | 1.1 | 0.3 | 19.8 | 0 |
| ours_two_phase_fixedhp | 10 | 77 (max 83) | 15 | 61 | 1.2 | 0.3 | 17.4 | 0 |
| sim_design_composite | 10 | 97 (max 129) | 26 | 69 | 1.3 | 0.4 | 39.1 | 0 |
| bope | 10 | 128 (max 156) | 25 | 101 | 1.4 | 0.4 | 45.8 | 0 |
| pbo_eubo | 10 | 19 (max 25) | 11 | 8 | 0.1 | 0.1 | 32.8 | 0 |
| separate_sum | 10 | 81 (max 90) | 20 | 60 | 1.4 | 0.3 | 25.2 | 0 |
| oracle | 10 | 20 (max 23) | 13 | 7 | 0.0 | 0.1 | 0.0 | 0 |

### Model-quality diagnostics (ground truth, 512 Sobol test designs, latent scale = utility / s, centred RMSE)

λ = 0

| Method | n_human | RMSE Û | RMSE of own ĝ(ĥ) alone as Û ("a = 0") | sd of U/s | RMSE â | RMSE of a = 0 | corr(â, a) | corr(ĝĥ, g∘h) | slope ĝĥ | corr(Û, U) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 20 | 6.98 | 6.98 | 9.11 | – | – | – | 0.87 | 0.24 | 0.87 |
| ours_joint | 40 | 7.00 | 7.02 | 9.11 | – | – | – | 0.87 | 0.24 | 0.87 |
| ours_joint | 60 | 7.21 | 7.28 | 9.11 | – | – | – | 0.76 | 0.21 | 0.76 |
| ours_joint_interleaved | 20 | 6.66 | 6.71 | 9.11 | – | – | – | 0.86 | 0.28 | 0.86 |
| ours_joint_interleaved | 40 | 6.67 | 6.70 | 9.11 | – | – | – | 0.86 | 0.28 | 0.86 |
| ours_joint_interleaved | 60 | 6.64 | 6.67 | 9.11 | – | – | – | 0.86 | 0.29 | 0.86 |
| ours_two_phase | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| ours_two_phase | 40 | 6.84 | 6.84 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| ours_two_phase | 60 | 6.89 | 6.90 | 9.11 | – | – | – | 0.90 | 0.25 | 0.90 |
| ours_two_phase_fixedhp | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| ours_two_phase_fixedhp | 40 | 6.82 | 6.84 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| ours_two_phase_fixedhp | 60 | 6.84 | 6.86 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| sim_design_composite | 20 | 7.49 | 7.58 | 9.11 | – | – | – | 0.76 | 0.18 | 0.77 |
| sim_design_composite | 40 | 7.43 | 7.52 | 9.11 | – | – | – | 0.77 | 0.19 | 0.77 |
| sim_design_composite | 60 | 7.43 | 7.53 | 9.11 | – | – | – | 0.77 | 0.19 | 0.77 |
| bope | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| bope | 40 | 6.78 | 6.78 | 9.11 | – | – | – | 0.91 | 0.26 | 0.91 |
| bope | 60 | 6.79 | 6.79 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| pbo_eubo | 20 | 8.03 | – | 9.11 | – | – | – | – | – | 0.64 |
| pbo_eubo | 40 | 8.01 | – | 9.11 | – | – | – | – | – | 0.58 |
| pbo_eubo | 60 | 8.01 | – | 9.11 | – | – | – | – | – | 0.57 |
| separate_sum | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| separate_sum | 40 | 6.35 | 6.86 | 9.11 | – | – | – | 0.90 | 0.26 | 0.88 |
| separate_sum | 60 | 5.74 | 6.89 | 9.11 | – | – | – | 0.89 | 0.25 | 0.86 |

λ = 1

| Method | n_human | RMSE Û | RMSE of own ĝ(ĥ) alone as Û ("a = 0") | sd of U/s | RMSE â | RMSE of a = 0 | corr(â, a) | corr(ĝĥ, g∘h) | slope ĝĥ | corr(Û, U) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 20 | 11.09 | 11.09 | 12.46 | – | – | – | 0.87 | 0.24 | 0.60 |
| ours_joint | 40 | 10.79 | 11.12 | 12.46 | 8.61 | 9.09 | 0.66 | 0.87 | 0.24 | 0.71 |
| ours_joint | 60 | 10.72 | 11.11 | 12.46 | 8.57 | 9.09 | 0.72 | 0.86 | 0.24 | 0.72 |
| ours_joint_interleaved | 20 | 10.52 | 11.08 | 12.46 | 8.35 | 9.09 | 0.75 | 0.84 | 0.23 | 0.75 |
| ours_joint_interleaved | 40 | 10.39 | 10.99 | 12.46 | 8.32 | 9.09 | 0.81 | 0.81 | 0.26 | 0.73 |
| ours_joint_interleaved | 60 | 10.35 | 11.10 | 12.46 | 8.07 | 9.09 | 0.84 | 0.84 | 0.24 | 0.77 |
| ours_two_phase | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| ours_two_phase | 40 | 10.81 | 11.05 | 12.46 | 8.66 | 9.09 | 0.24 | 0.90 | 0.26 | 0.66 |
| ours_two_phase | 60 | 10.85 | 11.10 | 12.46 | 8.64 | 9.09 | 0.39 | 0.90 | 0.25 | 0.65 |
| ours_two_phase_fixedhp | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| ours_two_phase_fixedhp | 40 | 10.98 | 11.06 | 12.46 | 8.98 | 9.09 | 0.57 | 0.90 | 0.26 | 0.64 |
| ours_two_phase_fixedhp | 60 | 10.98 | 11.10 | 12.46 | 8.91 | 9.09 | 0.64 | 0.90 | 0.25 | 0.65 |
| sim_design_composite | 20 | 11.24 | 11.68 | 12.46 | 8.63 | 9.09 | 0.67 | 0.60 | 0.14 | 0.55 |
| sim_design_composite | 40 | 10.90 | 11.41 | 12.46 | 8.51 | 9.09 | 0.71 | 0.77 | 0.19 | 0.67 |
| sim_design_composite | 60 | 10.86 | 11.40 | 12.46 | 8.48 | 9.09 | 0.71 | 0.76 | 0.19 | 0.67 |
| bope | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| bope | 40 | 11.02 | 11.02 | 12.46 | – | – | – | 0.91 | 0.26 | 0.62 |
| bope | 60 | 11.03 | 11.03 | 12.46 | – | – | – | 0.90 | 0.26 | 0.61 |
| pbo_eubo | 20 | 11.24 | – | 12.46 | – | – | – | – | – | 0.55 |
| pbo_eubo | 40 | 11.00 | – | 12.46 | – | – | – | – | – | 0.62 |
| pbo_eubo | 60 | 10.99 | – | 12.46 | – | – | – | – | – | 0.62 |
| separate_sum | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| separate_sum | 40 | 10.28 | 11.06 | 12.46 | – | – | – | 0.90 | 0.26 | 0.76 |
| separate_sum | 60 | 9.82 | 11.08 | 12.46 | – | – | – | 0.89 | 0.25 | 0.81 |

### How informative were the EUBO-chosen comparisons? (true utility gap of each asked pair, recomputed from the logged queries)

| λ | Method | type | pairs | median true gap / s | share with gap > 3 s (answer ≥ 95 % predetermined) | mean distance between the two designs |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | ours_joint | O | 135 | 34.8 | 0.98 | 1.25 |
| 0 | ours_joint | D | 150 | 32.8 | 0.75 | 1.18 |
| 0 | ours_joint_interleaved | O | 135 | 33.3 | 0.93 | 1.25 |
| 0 | ours_joint_interleaved | D | 145 | 34.5 | 0.72 | 1.07 |
| 0 | ours_two_phase | O | 135 | 33.3 | 0.94 | 1.24 |
| 0 | ours_two_phase | D | 135 | 19.2 | 0.99 | 1.03 |
| 0 | ours_two_phase_fixedhp | O | 135 | 33.3 | 0.94 | 1.24 |
| 0 | ours_two_phase_fixedhp | D | 135 | 1.2 | 0.37 | 0.69 |
| 0 | sim_design_composite | D | 285 | 42.7 | 0.97 | 1.27 |
| 0 | bope | O | 285 | 33.4 | 0.94 | 1.24 |
| 0 | pbo_eubo | D | 285 | 26.6 | 0.95 | 1.49 |
| 0 | separate_sum | O | 135 | 33.3 | 0.94 | 1.24 |
| 0 | separate_sum | D | 135 | 20.0 | 0.84 | 1.18 |
| 1 | ours_joint | O | 135 | 34.8 | 0.98 | 1.25 |
| 1 | ours_joint | D | 150 | 36.8 | 0.96 | 1.17 |
| 1 | ours_joint_interleaved | O | 135 | 33.0 | 0.96 | 1.09 |
| 1 | ours_joint_interleaved | D | 145 | 39.9 | 0.93 | 1.02 |
| 1 | ours_two_phase | O | 135 | 33.3 | 0.94 | 1.24 |
| 1 | ours_two_phase | D | 135 | 34.5 | 0.99 | 1.05 |
| 1 | ours_two_phase_fixedhp | O | 135 | 33.3 | 0.94 | 1.24 |
| 1 | ours_two_phase_fixedhp | D | 135 | 19.3 | 0.88 | 0.72 |
| 1 | sim_design_composite | D | 285 | 40.4 | 0.95 | 1.26 |
| 1 | bope | O | 285 | 33.4 | 0.94 | 1.24 |
| 1 | pbo_eubo | D | 285 | 49.2 | 0.93 | 1.46 |
| 1 | separate_sum | O | 135 | 33.3 | 0.94 | 1.24 |
| 1 | separate_sum | D | 135 | 43.9 | 0.93 | 1.42 |
