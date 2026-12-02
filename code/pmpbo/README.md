# pmpbo — experiment package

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
| Human noise | Bradley–Terry with scale `s`: among the top 10 % of designs (by `g∘h`) a random pair is answered wrongly 20 % of the time. Same `s` for both query types, every λ and every padding | `task.py::_noise_scale`, `human.py` |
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
