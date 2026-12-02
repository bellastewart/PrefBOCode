# pmpbo — experiment package (v3: hard constraints)

**v3 (notes/16_constraints.md).** Copy of the frozen v2 snapshot `v2_584c521` plus constrained tasks; unconstrained tasks, their cache keys and their trajectories are unchanged. `--constrained` switches on the BOCoDe constraints of the problem (c ≤ 0 = satisfied), `--human penalised|u_only` chooses what design duels are answered with, `--pen-margin` the rejection margin (5 noise scales), `--all-outcomes` measures every objective (for `--a bump`).

| Piece | Where | What |
| --- | --- | --- |
| Normalised constraints, feasibility (tolerance 1e-6), violation | `problems.py`, `task.py` | scale_j = 0.5th–99.5th percentile range of c_j over the box (`data/constraint_scales.json`) |
| Penalised utility `U_c`, rejection step Δ = (max_box U − max_feasible U) + margin·s | `task.py::U_c, pen_delta` | what the human of setting (i) answers with and what every method is scored by |
| Statistics (s, c_a) over **feasible** designs of a 2¹⁸ Sobol sample | `task.py::_stats` | constrained tasks only |
| Feasible optimum (Sobol + SLSQP + polish), box optimum, reference levels | `scoring.py::find_optimum_constrained, find_refs_constrained` | regret = u_opt(feasible) − U_c(x̂) |
| Constraint GPs, PoF, constrained argmax, thresholds 0.5 / 0.95, audit annotation | `constraints.py` | shared by ours, sim+design, BOPE |
| Engine changes | `methods/v2.py` (docstring), `methods/core.py` (BOPE), `methods/oracle.py` | see notes/16 §0.2(c) and §3 |
| New methods | `methods/__init__.py` | `pbo_v2_beta1_feasoracle` (true feasibility: a simulator-using ablation), `ours_v2_beta1_noverify`, `ours_v2_beta1_nocon` |
| Scripts | `scripts/task_table_v3.py`, `scripts/summarize_v3.py`, `../figures/plot_v3_constraints.py` | screening, per-task tables, figure |
| Tests | `tests/test_constraints.py` | sign convention, penalised human, regret, PoF model, audit fields of every method, spy test that PBO never touches the simulator |

Log fields added on constrained tasks: per query `feas` / `feas1`, `feas2`, `viol1`, `viol2`; per checkpoint `feasible`, `violation`, `regret_feas`, `hyper.c_lengthscale`, `hyper.rec_admissible`; top level `constraints` (Δ, shares of comparisons with an infeasible design, simulations feasible), `feas_mode`, `feas_sims`.

# pmpbo — experiment package (v2)

**v2 (notes/13_method_v2.md).** Additions: `laplace.py` (Laplace duel GP in difference space, exact Newton MAP, smooth priors), `methods/v2.py` (the paper's algorithm with tuned widths + three-action rule), lifted problems (`--lift-d`), an interior-optimum unmeasured part (`--a bump`), noise rule default `--target-err 0.3` (pilot: 0.2), reference numbers in every log (`refs`: best cube corner, BOPE floor), failure records (`*.failed`), `scripts/run_batch.py`, `scripts/check_runs.py`, `scripts/summarize_v2.py`, `scripts/rescore_bope.py`. All runs use ONE thread. Every log carries `code_version`, `outcome_ranges`, `x_opt`, `refs` and per-checkpoint `hyper` (fitted output scale, ρ, lengthscales). The pilot engine (`methods/core.py`) is kept for the BoTorch reference baselines (`bope`, `pbo_eubo`) and the pilot methods, with the review fixes of notes/12 (smooth output-scale prior, crash guards).

### v2 methods (what differs between them — nothing else does)

| Method | Simulator | Outcome duels | Design duels | Model | Query rule |
| --- | --- | --- | --- | --- | --- |
| `ours_v2_beta1` (main) | yes, at most 2(d+1) + budget/2 | chosen by the three-action rule | chosen by the three-action rule | joint additive Laplace duel GP over (y, x, s) | plausible-optimal set with β = 1; max-variance pair of the set; action = largest expected variance reduction per unit cost |
| `sim_design_composite_v2_beta1` | same cap | **none** | all | same joint model | same rules, actions simulate / design duel |
| `pbo_v2_beta1` | **none** | none | all | same Laplace duel GP, plain ARD kernel on x, same priors | same plausible set and max-variance pair |
| `pbo_eubo` | none | none | all | BoTorch PairwiseGP (ARD, v2 output-scale prior) | BoTorch analytic EUBO (reference "standard PBO") |
| `bope` | 2(d+1) + budget/2 | all | none | BoTorch reference: PairwiseGP for g, EUBO-ζ, qLogNEI with LearnedObjective | BoTorch |

Ablations of `ours_v2` (same engine): `ours_v2` (β = 2, the pre-registered width), `_beta05`, `_maxsd` (literal largest-uncertainty action rule), `_opt` (optimistic maximiser vs best), `_eubo`, `_twophase`, `_interleaved` (fixed 30/30 schedules, one simulation per two comparisons), `_offset` (offset model, two-phase), `_hyp` (hypothetical non-dominated outcome vectors), `_hrel` (k_a lengthscale prior centred on the outcome GP's lengthscales).

Preferential BO with partially measurable preferences: `U(x) = g(h(x)) + λ·a(x)`.

```bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
cd /global/u2/i/istewart/prefBO/code
python -m pytest pmpbo/tests -q                      # test suite
python -W ignore -m pmpbo.run --problem RE37 --lam 1 --method ours_joint --seed 0 --budget 60 --out ../results/demo
python -W ignore -m pmpbo.launch --methods oracle bope --lams 0 1 --seeds 0 1 2 3 4 --procs 4 --out ../results/pilot_re37
python ../figures/plot_regret.py --logs ../results/pilot_re37 --out ../figures/pilot_re37.png
```

## Conventions

| Item | Convention | Where |
| --- | --- | --- |
| Designs | unit cube `[0,1]^D`; first `d_native` coordinates are the BOCoDe variables, the rest inactive padding | `problems.py`, `task.py` |
| Sign | BOCoDe maximizes (RE objectives come back negated); we keep that: **larger is better** for every outcome | `problems.py` |
| Outcome scale | `(f − lo)/(hi − lo)`, lo/hi = 0.5th/99.5th percentile over 65,536 fixed-seed Sobol points; not clipped; cached in `data/outcome_ranges.json` | `problems.py` |
| Held-back objective | output `held_back` (default: last) removed from `h` and used as `a_raw` | `task.py` |
| λ | `a = λ·c_a·a_raw`, `c_a = std(g∘h)/std(a_raw)` over 16,384 Sobol points, so λ = 1 ⇔ equal standard deviations | `hidden.py`, `task.py` |
| Human noise | Bradley–Terry with scale `s`: among the top 10 % of designs (by `g∘h`) a random pair is answered wrongly 30 % of the time (`--target-err`; the pilot used 20 %). Same `s` for both query types, every λ and every padding | `task.py::_noise_scale`, `human.py` |
| Utility scale in models | logit pairwise GPs learn `utility / s`; the algorithms never see `s` | `models.py` |
| Regret | `U(x*) − U(x̂)` in raw U units, optimum from 65,536 Sobol points + 24 L-BFGS-B starts, cached in `data/optima.json` | `scoring.py` |
| Precision | importing `pmpbo` sets torch's default dtype to float64 (bocode's RE problems otherwise round to float32) | `__init__.py` |

Caches in `data/` are derived, deterministic and file-locked; delete them to recompute.

## What each method is allowed to see

Every method gets the same human budget `budget = N_O + N_D`. Methods with simulator access get the same simulations: `2(D+1)` initial Sobol designs (same designs for a given seed) plus one simulation after every `sim_every` (default 2) comparisons. Nobody sees `g`, `a`, `λ`, `s` or the true `U` except the oracle.

| Method | Simulator `h(x)` | Outcome comparisons (labels on `g(y)−g(y')`) | Design comparisons (labels on `U(x)−U(x')`) | Model | Recommendation |
| --- | --- | --- | --- | --- | --- |
| `oracle` | no (reads true `U(x)` directly, one value per comparison slot) | – | – | GP on U, LogEI | best evaluated design |
| `bope` | yes | all `budget` | none | GP for h; logit PairwiseGP for g | argmax `ĝ(ĥ(x))` |
| `pbo_eubo` | **no** | none | all `budget` | logit PairwiseGP on designs | argmax posterior mean |
| `ours_two_phase` | yes | first `frac_outcome·budget` | the rest | GP for h; PairwiseGP for g; PairwiseGP on designs with **fixed prior mean** `ĝ(ĥ(x))` (offset) | argmax offset-model mean `= ĝ(ĥ(x)) + â(x)` |
| `ours_two_phase_fixedhp` | yes | as `ours_two_phase` | as `ours_two_phase` | as `ours_two_phase`, but the a-model keeps default kernel hyperparameters (no MLL fit) | same |
| `separate_sum` | yes | first `frac_outcome·budget` | the rest | BOPE models and a plain PBO model, trained independently | argmax `ĝ(ĥ(x)) + Û_PBO(x)` |
| `sim_design_composite` | yes | **none** | all `budget` | joint additive PairwiseGP (below), no `s=0` data | argmax joint mean at `(ĥ(x), x, 1)` |
| `ours_joint` | yes | `frac_outcome·budget`, first (two-phase) | the rest | joint additive PairwiseGP | argmax joint mean at `(ĥ(x), x, 1)` |
| `ours_joint_interleaved` | yes | `frac_outcome·budget`, alternating O, D, O, D… | the rest | joint additive PairwiseGP | same |

Pair selection is EUBO everywhere: EUBO-ζ (one posterior draw of ĥ; the human is shown the two drawn outcome vectors) for outcome comparisons; analytic EUBO (the exact q = 2 form of qEUBO) for design comparisons under the respective model. The first `n_init_comp` (3) comparisons of a type are random (two simulated outcomes, or two uniform designs) when no model exists yet for that type; `ours_joint` in phase 2 already has a model and uses EUBO from its first design comparison. Simulations are chosen by qLogNEI on the outcome GP with the method's own utility estimate as objective (BOPE: BoTorch `LearnedObjective`; offset: `ĝ(y) + â(x)`; joint: joint mean at `(y, x, 1)`).

### Joint additive pairwise model

One logit PairwiseGP over `z = (y, x, s)` with kernel `σ²·[k_y(y,y') + ρ·s·s'·k_a(x,x')]`, `s ∈ {0,1}`. Outcome comparison: duel between `(y, 0, 0)` and `(y', 0, 0)`. Design comparison: duel between `(ĥ(x), x, 1)` and `(ĥ(x'), x', 1)` with ĥ the outcome-GP posterior mean (at simulated designs this is the simulated value up to the GP's inferred noise). Every time ĥ changes the design points are re-embedded and the latent MAP is recomputed.

### Offset model

`PairwiseGP` with its mean module replaced by `x ↦ ĝ(ĥ(x))`, MAP warm-started at the offset, and `OffsetLaplaceMLL` (the stock Laplace evidence ignores a non-zero prior mean). g is frozen after phase 1; the offset is recomputed when ĥ changes. Guards (from `notes/07`): the offset may only be changed through `models.set_offset` (re-runs the MAP), |offset| must stay below 500, the MAP must be finite, offset models take no input transform, and the stock Laplace MLL is refused for pairwise fits; each has a test.

## Known simplifications (state them when reporting)

- Constraints are ignored (CTS1 etc. run through the wrapper but their constraint outputs are dropped).
- `separate_sum` counts `g∘h` twice by construction (that is the naive baseline as specified).
- The oracle's x-axis is "evaluations of U", not human comparisons.
- Hyperparameter fits are truncated at 50 L-BFGS iterations from a warm start (`models.MAX_FIT_ITER`); the count of truncated fits is in each log (`fit_status`).
- Diagnostics in the checkpoints (`diag`: correlations of the model's utility pieces with the truth on 512 Sobol designs) use ground truth and are never fed back to a method.

## Files

`problems.py` BOCoDe wrapper · `hidden.py` g and a formulas · `task.py` problem + g + a + λ + padding + noise scale · `human.py` simulated labeler · `scoring.py` optimum and regret · `models.py` GPs · `methods/` one module per method, shared loop in `methods/core.py` · `run.py` CLI · `launch.py` multiprocessing fan-out · `../scripts/make_tasks.py`, `../scripts/slurm_template.sh` array jobs · `tests/` pytest · `../../figures/style.py`, `plot_regret.py` figures.
