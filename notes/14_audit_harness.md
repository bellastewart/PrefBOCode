# 14 — Independent audit harness and what it finds (2026-11-30)

Scope: `audit/` (new, self-contained; nothing under `code/` or `code_v2/` was edited or executed in place). The harness was run on `results/pilot_re37/` (90 logs), `/pscratch/sd/i/istewart/prefbo_runs/wave1/` (175 logs) and the four sub-directories of `results_v2/` as they stood at 12:35–12:50 (native 130, lifted 64, padded 44, prefix_logs 5 logs; that directory was still being written). Everything below was measured by the harness or by the commands named; where something could not be checked it says so.

## Gate command

```bash
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
$PY /global/u2/i/istewart/prefBO/audit/audit.py <results_dir> --code-dir /global/u2/i/istewart/prefBO/code_v2 \
    --tasks <task list> --diff-summary <summary.md> --rerun 3        # exit 0 = no FAIL, 1 = FAIL, 2 = could not run
$PY /global/u2/i/istewart/prefBO/audit/audit.py --meta-only --code-dir /global/u2/i/istewart/prefBO/code_v2   # once per code version
```

It writes `<results_dir>/AUDIT_REPORT.md` and `AUDIT_REPORT_stats.csv`. The reports of the runs described here are in the six results directories; rerun (F), metamorphic (H) reports and console output are in `audit/reports/`. `audit/README.md` explains every check.

## What the harness is

- `truth.py` — ground truth rebuilt without importing pmpbo: BOCoDe called directly, own g (Chebyshev / target / priority), held-back or synthetic a, c_a and the noise scale s recomputed from their definitions, own optimiser (2^17 Sobol points with its own seed, all cube corners or random corners with greedy flips, 64+ L-BFGS-B starts, plus every design found in any log).
- `checks.py` — A ground truth and reference levels, B simulated human, C information access, D completeness and mixtures, E model health, G statistics and diff against the project's summary.
- `dynamic.py` — F determinism reruns and H metamorphic tests, both executed in a hashed snapshot of the code directory (`audit/work/snap_<hash>/`).
- `tests/test_audit.py` — 22 tests that plant a bug in a copy of 24 pilot logs and require a FAIL from the right check. **22 passed** (`audit/reports/pytest.txt`). Planted and caught: optimum shifted up / down, wrong U at a recommendation, negative regret, tampered simulation output, all labels flipped, 15 % of labels flipped, outcome comparisons answered with g + a, design comparisons answered with g∘h only, human ten times noisier than s, held-back objective appended to the outcome vector, held-back objective replacing a component as an affine copy, BOPE given a design comparison, PBO given a simulation, one comparison over budget, changed initial design, BOPE labels depending on λ, dropped seed, method missing on one task, truncated run, failure record, mixed library versions, mixed method config, unreadable log, NaN regret, one method being a copy of another, wrong and pooled rows in a summary table. The clean copy passes A–D and G and fails E (the pilot's non-converged fits).

Agreement of the independent ground truth with the logs (all six directories): U at 7,496 recommendations (pilot 1,080, wave 1 3,500, v2 native 1,560, lifted 768, padded 528, prefix 60) agrees to 3e-16, 15,086 simulation outputs to 3e-16, 5,100 oracle values to 2e-15; s, c_a, std(g∘h) agree within the 1e-7 relative tolerance; the normalisation ranges equal a re-estimate from their stated rule; the cached optimum is not beaten anywhere (largest gap: RE32 λ=1, audit − cache = 2.3e-9 = 1.5e-6 s) and no design of any method beats it. Lifted tasks (d = 10, 20, 50): the audit's search (2^15 Sobol points, 2^15 random vertices with greedy flips, 89 L-BFGS-B starts including group-constant embeddings of native optima) reaches the cached optimum to 2e-16 and nothing better; the lift matrix is rebuilt from its specification, so this part is not independent of that construction.

## Findings, new ones first, ranked by how much they can sway a method comparison

### results_v2 (in progress; native, lifted and padded FAIL the gate on check D, prefix_logs on E)

1. **`ours_v2_beta1` is in effect `sim_design_composite_v2_beta1`.** At λ = 1, d = 4 it asks 2.2 outcome comparisons per run on average (0–8 of 60; 11 in total over 5 runs) and 1.0 at λ = 0. In one of five seeds per cell the two methods have bit-identical comparison sequences and recommendations (λ = 0 β1, λ = 1 β1, λ = 1 β0.5). Paired difference in final regret, ours − composite: +0.0006 ± 0.0005 (λ = 1), −0.0018 ± 0.0017 (λ = 0), n = 5. On the native task the comparison "ours vs composite" therefore says nothing about outcome comparisons, and what separates ours from PBO there is the simulator, not the second query type. The one cell where the two differ is padded d = 50: ours − composite = −0.0514 ± 0.0154, 3/3 seeds (padded d = 20: +0.0029 ± 0.0049; lifted: −0.0023 ± 0.0093, +0.0140 ± 0.0193, +0.0240 ± 0.0335 at d = 10, 20, 50). (Paired, ours − `pbo_v2_beta1`: −0.0055 ± 0.0039 at λ = 1, 4/5 seeds; ours − `pbo_eubo`: −0.0143 ± 0.0064, 4/5.)
2. **Lifted tasks: a cube vertex is essentially optimal and no method beats it.** Best-corner regret 0.0055 (0.3 s) at d = 10, ≤ 0.0010 (0.1 s) at d = 20, ≤ 6e-5 at d = 50 (upper bounds at d ≥ 20); 8/10, 12/20, 33/50 coordinates of x* on a bound. No run of any method on any lifted task ends below the best-corner regret (0/5, 0/3 everywhere except one `pbo_v2_beta1` seed at d = 10). Paired differences ours − PBO on lifted tasks are all within one SE (e.g. d = 20: ours − `pbo_eubo` +0.0157 ± 0.0342). The dimension claim cannot be read from these tables. Padded tasks keep the native optimum (3/4 on a bound, best corner 1.5 s).
3. **Unequal simulation budgets inside one table.** At equal human budget BOPE uses 40 simulations and the adaptive v2 methods 17–23 (native), 52 vs 27 (lifted 10), 72 vs 42–44 (lifted/padded 20), 132 vs 102 (d = 50); fixed-schedule ablations use 40. The harness WARNs; whether this is intended must be stated next to each table.
4. **Seed imbalance.** Lifted d = 10 and 20: BOPE has seeds 0–2 where the others have 0–4, and so has `ours_v2` (β = 2) at d = 20; d = 50 cells have 3 seeds. Padded: BOPE has 2 seeds (0, 1) at both dimensions, `ours_v2` 3 of 5 at d = 20 (common seeds 2 of 5 and 2 of 3); `ours_v2` and `ours_v2_hrel` exist for one dimension only. Native: at λ = 0 only 5 of the 21 methods were run, and the 5 `bope` logs at λ = 0 are rescored copies of the λ = 1 runs (`derived_from`), not runs. Unpaired means in these cells are over different seeds; the audit's paired tables use the intersection and print n.
5. **Mixed code versions in `native/`.** For `ours_v2_beta1`, `pbo_v2_beta1`, `sim_design_composite_v2_beta1` the λ = 1 logs (written 11:22–11:27 for the first two) and the λ = 0 logs (12:06–12:07) have different schemas (`refs` absent in the earlier ones), and the current `code_v2` has a method-config field (`exact_h`) no log has. Reruns of 8 randomly chosen native logs from their logged command lines with a snapshot of the current code (hash da5b74e830dc) are bit-identical — among them one of the derived `bope` λ = 0 logs — so for that sample the drift is behaviour-neutral; it is not shown for the other 122. `pbo_v2_beta05` at λ = 1 has 15 % near-duplicate pairs (max-norm distance < 1e-3), consistent with logs written before the pair-separation guard. Because the BOPE λ = 0 logs are copies, the check "BOPE's queries do not depend on λ" is not available in v2 from the logs (it passed 5/5 on the pilot).
6. Improvements the harness confirms: 0 non-converged fits in the v2 engine and in the re-run `bope` / `pbo_eubo`; logged output scales 1.9–146 with no pile-up at an extreme; design pairs of the β = 1 methods have median |gap| 0.8–1.4 s (22–35 % foregone) against 78 % for `pbo_eubo`; labels calibrated (see B below). Still present: `pbo_eubo` ends on an exact vertex in 2/5 runs and 63 % of its compared designs are vertices; amplitude slopes below 0.5 for 20 methods at λ = 1 (e.g. `ours_v2_beta1` slope Û 0.32 at λ = 0); `prefix_logs/` (5 `pbo_eubo` runs from before the prior fix) fails E with 37 non-converged fits per run, as expected for that directory.
7. The project's `summarize_v2.py` tables are reproduced exactly by the independent recomputation: native 26/26 rows, lifted 16/16, padded 12/12 (n, mean, SE of final regret).

### wave 1 (cancelled; FAIL on D and E)

8. **The directory holds 175 of the 900 runs of `wave1.tasks`, from 2 of the 5 problems** (RE37 144 logs, RE32 31; none for RE33, RE34, RE41; no `bope` log at all). Seed sets differ within RE37: `ours_joint_interleaved` misses seeds 5, 7 at λ = 0 and is absent at λ = 1, `sim_design_composite` misses 7, 8 (λ = 0), `ours_two_phase_fixedhp` 4 and `separate_sum` 5 (λ = 1); RE32 λ = 1 `pbo_eubo` has one seed. The logs cannot say whether a missing run crashed or was cancelled (the v1 code writes no failure record); the Slurm logs contain 8 `FAILED:` lines (interleaved λ = 0 seeds 5, 7 and λ = 1 seeds 6–8, composite λ = 0 seeds 7, 8, fixed-hp λ = 1 seed 4; found by grep, not by the harness).
9. **The task list says `--threads 4`; 165 logs record `threads = 1`, 10 record 4.** Seeds are not paired across thread counts.
10. **RE32 is degenerate under the pilot noise rule**: sd(U)/s = 135 (λ = 0) and 258 (λ = 1), range(U)/s = 17,890, random pairs answered wrongly 1.2 %; best corner at 0.2 s / 0.5 s; at λ = 1 even the oracle (0.6 s after 110 evaluations of U) does not beat the best corner, and 74 % of the pairs of the single `pbo_eubo` run repeat an earlier pair.
11. Screening of the task list (tasks without logs): **RE33 λ = 1 has a BOPE floor of 0.5 s and RE34 of 0.0 s** (RE41 6.2 s, RE32 41.7 s, RE37 11.3 s); x* has 4/4 (RE33 λ=0), 3/4 (RE33 λ=1), 5/5 (RE34), 6/7 and 5/7 (RE41) coordinates on a bound; best corner 0.0 s on RE34.
12. E: 57–84 non-converged fits per run for the joint, composite and separate-sum methods (FAIL), 38–49 for the others; `pbo_eubo` ends on an exact vertex in 5/10 (λ = 0) and 7/10 (λ = 1) runs; `ours_two_phase` asks identical queries at λ = 0 and λ = 1 in 1/10 seeds.
13. `code/scripts/summarize.py` on this directory prints "144 runs" for 175 logs and then stops with `KeyError` (it needs `bope` seed 0); the harness reports that two tasks share each λ, so any (λ, method)-keyed table would overwrite or pool them.

### pilot (FAIL on E)

14. **At λ = 1 six of the eight preference methods do not beat the best cube corner in mean final regret** (corner 0.0249 = 3.0 s): `ours_joint` 0.0278, `separate_sum` 0.0310, `sim_design_composite` 0.0609, `ours_two_phase_fixedhp` 0.0760, `ours_two_phase` 0.0828, `bope` 0.1015; only `ours_joint_interleaved` (0.0155) and `pbo_eubo` (0.0222) do, and `pbo_eubo` does so by sitting on vertices (final recommendation an exact vertex in 4/5 runs, 73 % of compared designs are vertices, recommendation frozen over the second half in 3/5 runs). At λ = 0 `pbo_eubo` (0.0216) is worse than the expected best of 120 random designs (0.0165).
15. 25 of 26 (method, query type) cells spend more than half of the human budget on foregone pairs (71–98 %, median |gap| 17–49 s); `pbo_eubo` repeats an earlier pair in 38 % / 56 % of its comparisons.
16. E FAIL: 33–46 non-converged fits per run (0.55–0.76 per comparison) for `bope`, `ours_joint`, `ours_joint_interleaved`, `sim_design_composite` and `pbo_eubo` (17–25 for the other three); slope of ĝĥ 0.19–0.29 for every method; `ours_two_phase` asks exactly the same 60 queries with the same labels at λ = 0 and λ = 1 in 4/5 seeds.
17. Passed: A (no FAIL), B, C (BOPE's query sequence identical across λ in 5/5 seeds; identical initial designs; budgets 40 / 60, oracle 70), D (9 methods × 2 λ × seeds 0–4, one thread, one library set), G (18/18 rows of `summary.md` reproduced), F (4/4 reruns bit-identical).

## Simulated human, information access, determinism (all directories)

- B: no FAIL and no borderline cell anywhere. Pooled z of observed against expected "first chosen": pilot O −0.33 (n = 2,100), D +0.75 (2,700); wave 1 O +1.04 (4,300), D +0.84 (9,200); v2 native O −1.54 (1,227), D +1.63 (6,573); lifted −1.30 / +0.67; padded +0.69 / +0.46. Orientation positive in every cell. Dependence at λ = 1: fitted weight of a in outcome comparisons 0.00–0.05 (pilot), in design comparisons 0.84–1.02; the wrong model loses by 31–729 log-likelihood units per cell (pilot).
- C: no violation of the access policy, of the budgets or of the held-back split in any log; initial designs identical across methods and λ in every (problem, seed) cell; the only WARNs are the unequal simulation counts of item 3.
- F: 4/4 (pilot, code c9b392aab6de), 3/3 (wave 1: oracle at 4 threads, `pbo_eubo` and oracle at 1 thread; only 71 of 175 logs are short enough to be candidates), 8/8 (v2 native) bit-identical.
- H on `code_v2` (snapshot 79d5c3764922, RE37, budget 16, 10 methods, 232 runs) and on `code` (4 methods, 96 runs): the code's U and h equal the audit's at 64 random designs (1e-16); padding leaves U and the optimum unchanged (0.0); garbage in a changes 0/300 design labels at λ = 0 and 0/300 outcome labels at λ = 1; a constant added to g or to a and garbage a at λ = 0 give bit-identical trajectories for every method. Swapping the order of the two items is exactly invariant for the four v2-engine methods and only up to floating point for the six PairwiseGP methods (first divergence 1e-11 in a coordinate, then different trajectories; final regrets statistically unchanged). Coordinate relabelling and outcome sign flip: no significant change for any method at 4 seeds; BOPE was borderline at 4 seeds (p = 0.029, the smallest attainable) and is not at 30 seeds (flip 0.136 vs 0.162, p = 0.21; relabel 0.136 vs 0.154, p = 0.21; swap p = 0.71). No method fails an invariance that others pass, apart from the floating-point order dependence.

## Did the harness rediscover the known issues of notes/12?

| Known issue | Rediscovered? | By |
| --- | --- | --- |
| Output-scale prior box binding at its edges | **Symptoms only.** FAIL on non-converged fits, WARN on amplitude slopes 0.19–0.29, WARN "latent variance 83 / 155 (RE37), 18,140 / 66,459 (RE32) must be representable", WARN on λ-identical two-phase runs | E, A. The bound itself is invisible: v1 logs contain no output scale or lengthscale. |
| Uncaught crashes losing seeds for some methods | Yes, as unbalanced seed sets and missing cells; not attributable to crashes from the logs | D |
| Summary scripts mixing problems | Yes: WARN that several tasks share one λ; the planted pooled row is caught by `--diff-summary`; on wave 1 the project script itself stops before printing a table | G |
| PBO winning on cube corners, boundary optima | Yes | A (boundary share, best-corner level), E (vertex share of recommendations and compared designs) |
| Tasks with no BOPE floor | Yes, by screening the task list (RE33 0.5 s, RE34 0.0 s); the logs of those tasks do not exist | A with `--tasks` |
| Thread-count-dependent results | Partly: mixed thread counts and the mismatch with the task list are flagged; the dependence itself is not tested (reruns use the logged thread count) | D |

The pilot does not pass cleanly (FAIL on E, 20 WARN). Two limits of sensitivity are real: the metamorphic suite (H) passes the frozen pilot code completely, because the pilot's problems are model-health and benchmark-design problems, not broken invariances; and "hyperparameter at bound" is inferred, not observed.

## Checks that could not be implemented as asked, and the log fields that would fix it

| Missing in the logs | Consequence | Field to add |
| --- | --- | --- |
| Normalisation ranges | read from `<code-dir>/pmpbo/data/outcome_ranges.json`, re-estimated from the rule as a cross-check | `outcome_ranges: {lo, hi}` |
| Cached optimiser, lift matrix | x_opt is taken from the code's cache when present; lifted tasks are rebuilt from the construction rule | `x_opt`, `lift_matrix` |
| Code version | mixed versions inferred from schema / engine / config and from reruns | `code_version` (content hash of the package) |
| Kernel hyperparameters after each fit, their bounds and priors | "at bound" is a pile-up proxy on v2 checkpoint values and symptom-based on v1 logs | `hyperparameters` per fit with `bounds` |
| Per-fit convergence | only run totals of the optimiser message are available; the denominator (number of fits) is unknown, so shares are per human comparison | `fit_log` (per fit: converged, iterations, gradient norm) |
| Failure records (v1 code) | a missing run cannot be told from a cancelled one | `*.failed` (present in code_v2) and the task list given with `--tasks` |
| Thread environment | only `threads` is logged | `env` (OMP / MKL variables, host) |
| Which design an outcome vector belongs to, for hypothetical outcome pairs | dependence of outcome comparisons on a cannot be tested for `ours_v2_hyp` pairs (x1, x2 are null) | acceptable; nothing to add |

Not done: cross-thread reruns; H on problems other than RE37 and at budgets above 16; a direct test of the `refs` numbers written into v2 logs against the audit's (the audit recomputes its own); CTS1 (not in any audited directory). The statistical invariance tests have low power at the default 5 seeds.

## Confirming experiments E1–E5

Scope: the 22 directories `/pscratch/sd/i/istewart/prefbo_runs/v2_E*` (3,624 logs), gated with `--code-dir /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` and the task lists in `results_v2/slurm_tasks/`. Reports: `audit/reports/v2E/<dir>.md` (static checks), `<dir>_RERUN.md` (determinism), driver scripts and logs in the same folder; the reports produced by the gapped harness are kept in `audit/reports/v2E/old_gapped_harness/`.

### The gap, and what was changed in the harness

The manager's diagnosis is correct. `truth.py` knew `a ∈ {held_back, synthetic}` and fell through to `a_raw = 0` for anything else, so every `a = "bump"` task was audited against g∘h alone; all FAILs of the first gate on E1, E3, E4 (c_a, optimum "beaten", U mismatches, label calibration) came from that. Changes:

1. **No silent defaults.** A task field, a value or a method option the harness does not implement raises `CANNOT AUDIT: unknown <field>=<value>`: level CANNOT AUDIT (distinct from PASS / FAIL / WARN), the affected runs get no ground truth and no verdict, exit code 3 (1 if there is also a FAIL). Covered: unknown task fields, `a` kinds, `g` kinds, `g_params` keys, problems without BOCoDe / ranges, `a_coords` outside the native coordinates, `held_back` out of range or missing, `pad_d` below the native dimension, `pad_d` with `lift_d`, lifted task without `lift_seed`, missing `target_err` (the old code defaulted it to 0.2), invalid `sim_noise` / `tie_nu` / `flip_prob`, and any method option outside the 28 known ones (check C). All `.get(..., default)` on task fields were removed from `truth.py`.
2. **Field-by-field comparison with the frozen `task.py`** (same class of gap):

| Field in the frozen code | State before | Now |
| --- | --- | --- |
| `a = "bump"` | silently a = 0 (**the bug**) | implemented from the written definition, a_raw = −(1/d_a) Σ_k (x_{S[k]} − c_k)², c = 0.3 / 0.7; `held_back` stays removed from h |
| `a = "none"`, unknown kinds | silently a = 0 | `none` explicit; anything else CANNOT AUDIT |
| `a_coords`, `a_K` | defaulted to (0, 1) and 2 if absent | required for synthetic / bump, range-checked |
| `g`, `g_params` | unknown g crashed the audit; unknown parameter crashed | CANNOT AUDIT |
| `target_err` | defaulted to 0.2 if absent | required |
| `lift_d`, `lift_seed` | replica of pmpbo's generator, undeclared | matrix read from the code snapshot, compared with the replica (difference 0.0 in all 41 lifted task × directory cases), checked against the written structure (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3: no violation); every lifted task carries the line "verified against pmpbo's matrix only" |
| `pad_d`, `sim_noise`, `tie_nu`, `flip_prob`, `lam`, c_a, s | implemented | unchanged, validated |
| `n_init_sim` | `n_init_sim or 2(D+1)` — a value of 0 would have been read as "default" | 0 is a value (not used in E1–E5) |
| `exact_h` (method) | not known: such runs would have passed check C as ordinary methods | WARN: uncounted access to the true h, diagnostics only |
| `c_S`, `c_O`, `c_D` | known, no effect on budgets | unchanged; a method whose config differs between tasks of one directory is a WARN, on the same task a FAIL |
| task-list matching | keyed on problem / λ / method / seed / budget / dimension; ignored `--out`, `--a-coords`, `--target-err`, `--n-init-sim`, `--c-D` | every option of a line is matched against the logged command line; only lines whose `--out` is the audited directory count; missing seeds listed per cell |

3. **Direct comparison with the code.** With `--code-dir` the audit asks a snapshot of the code for its own U, h, a at 64 random designs per task (8 of them vertices) and reports any disagreement with the design and both values; it uses the `x_opt`, `outcome_ranges` and `code_version` now present in the logs, starts its own optimiser at the logged `x_opt`, and compares the logged `refs` with its own reference levels.
4. **Pooled label test.** The first new gate failed E3 with a pooled z = +7.1 over 57,181 design comparisons. That was a second harness error, not a human bug: the simulated human of seed s uses one uniform stream for every method and task, so runs with the same seed are not independent (E3: 2,400 independent draws behind 57,181 labels). The pooled statistic is now cluster-robust over (seed, comparison index): E3 z = +1.89 (p = 0.058), E2_NS0 z = −1.03 (naive −3.87). The per-cell tests (different seeds within a cell) were not affected. Consequence worth knowing for the paper: label noise is shared across methods within a seed (common random numbers), so the seed, not the run, is the unit of replication.
5. Rerun bookkeeping: result files of reruns are now unique per invocation (a killed rerun could previously have been compared with a stale result of another directory); `--rerun-fastest`, `--max-procs`.
6. Unit tests: 30 (22 before). New: a task kind the harness does not know (`a = "ridge"`) gives CANNOT AUDIT, no PASS and no FAIL for those runs, exit code 3; unknown task field, unknown g, unknown g parameter, impossible `pad_d`; unknown method option; bump and lift against hand-computed values and the written structure; `n_init_sim = 0`.

### Independent ground truth against the code and the logs

- **No disagreement.** Audit vs code snapshot: U, h and a equal at 64 designs for each of the 52 task × directory cases (max |diff| 3e-16). Audit vs logs: U at 55,068 recommendations (max 3e-16), 226,071 simulation outputs (2e-15), 5,600 oracle values (2e-16); s, c_a, std(g∘h) equal for every task; logged normalisation ranges equal the config and the re-estimate; logged `refs` (BOPE floor, best corner) agree with the audit's in all 52 cases (at d ≥ 20 the best corner is a search bound on both sides; the log has the better vertex in most cases, the audit in two).
- **No cached optimum beaten.** 26 distinct tasks, 18 of them lifted (d = 10, 20, 50; bump on 1, 2, 4 coordinates and held-back). The logged u_opt is attained at the logged x_opt; the audit's optimiser started at x_opt improves it by at most 4e-17; the audit's own search (2^15–2^17 Sobol points, vertices with greedy flips, 64–89 L-BFGS-B starts) ends within 2e-16 of the logged value and never above it. No design of any method beats it.
- **Lifted tasks are verified against pmpbo's matrix only** (not in the logs; field to add: `lift_matrix`).
- Simulated human: 378 (task, method, type) cells, none fails; 2 borderline (Bonferroni p = 0.019 and 0.043). Information access and budgets: 0 violations in 3,624 runs.

### Gate verdict per directory

| Directory | Logs / task-list lines | Static verdict | Reruns (bit-identical) |
| --- | --- | --- | --- |
| v2_E1_confirm | 480 / 480 | WARN | 3/3 |
| v2_E2_dim_NS0 | 420 / 420 | WARN | 3/3 |
| v2_E2_dim_NS100, NS200, NS300 | 60 / 60 each | WARN | 3/3 each (40 of 60 logs under the 300 s limit) |
| v2_E2_dim_NS500 | 60 / 60 | WARN | 3/3, the three shortest runs (ours, composite) |
| v2_E2_dim_NS600 | 54 / 60 | **FAIL (D)** | 3/3, the three shortest runs (composite) |
| v2_E3_noise | 600 / 600 | WARN | 3/3 |
| v2_E4_cost1, 2, 4, 8 | 80 / 80 each | WARN | 3/3 each |
| v2_E5_da1, da2, da4, da4_lam2, heldback | 280 / 280 each | WARN | 3/3 each, sample restricted to runs with logged wall time ≤ 90 s (63–109 of 280 logs eligible) |
| v2_E5_*_NS10d (5 directories) | 20 / 20 each | WARN | 3/3 each, the three shortest runs (all `ours_v2_beta1`; these directories hold that method only) |

All 66 reruns (3 per directory) reproduce the logged queries and regrets bit-identically with the frozen snapshot. No directory is CANNOT AUDIT. E5 is complete: every line of both E5 task lists has a log.

**Real issues**

1. `v2_E2_dim_NS600`: 6 of 60 runs missing, all BOPE (RE33 lift 20 seeds 1, 4, 7; RE37 lift 20 seeds 4, 6, 7) — the runs killed for memory. BOPE's cell has 7 seeds against 10; means over different seeds; the audit's paired tables use the 7 common seeds.
2. `v2_E4_cost1` is not new evidence: all 80 logs are bit-identical (queries and final result) to the E1 logs of the same name (c_D = 1 is the default).
3. Outcome comparisons are still rarely used by `ours_v2_beta1`: mean 1.9–2.2 of 60 on the native tasks (E1), 3–11 of 60 on lifted tasks (E2), 1.5–13.5 of 150 in E5 (cell means). Ours and `sim_design_composite_v2_beta1` have bit-identical comparison sequences and recommendations for some seeds in 14 task cells (39 of the 240 seeds of those cells; E4_cost1 not counted). Paired difference ours − composite exceeds 2 SE in 1 of 52 cells (E2 NS500, RE33 lift 50: −0.027 ± 0.010); ours − `pbo_v2_beta1` in 7 of 36 cells, ours − `pbo_eubo` in 27 of 36, never in the other direction.
4. Tasks on which a trivial design is nearly optimal: RE33-bump at λ = 1 — the cube centre has regret 0.018 = 0.67 s (0.29 s under the 0.4 noise rule), and `pbo_eubo`, `pbo_v2_beta1` (E1) and all four preference methods at noise 0.4 (E3) do not beat the centre in mean regret; RE33-bump at λ = 0 — x* is a cube vertex; held-back lifted tasks (E5_heldback) — best vertex at 0.33, 0.06, 0.00 s for d = 10, 20, 50 and no method beats it in mean regret; RE33-bump lifted d = 50 — no preference method beats the best vertex found (0.138).
5. Unequal simulation budgets at equal human budget in every directory with BOPE (BOPE 40 vs 15–31 on native tasks; lifted d = 50: 132 vs 102). The `*_exacth` runs (260 + 260 task-list lines) read the true h without any simulation being counted and must not be ranked with the methods.
6. Still present from before: amplitude slopes below 0.5 for most methods; more than half of the pairs foregone for BOPE and `pbo_eubo`; BOPE's recommendation on an exact vertex or frozen in several cells.

**Harness limitations (not issues of the experiments)**

- Lifted ground truth depends on pmpbo's matrix (above).
- Determinism reruns on the login node cover only short runs: in E5 the random sample is drawn from runs with logged wall time ≤ 90 s; in the seven directories where every run is longer the three shortest runs were rerun instead of a random sample (table).
- Check H (metamorphic tests) was not rerun on the frozen snapshot v2_584c521 with bump tasks.
- Hyperparameters after each fit, per-fit convergence and the thread environment are still not logged; `lift_matrix` should be added.

Not redone: the reports of the pilot, wave-1 and `results_v2/` directories in the first part of this note were produced by the harness as it was before these changes (none of those directories contains a bump task; their lifted tasks used the replica of the matrix generator without the comparison against the code's matrix).
