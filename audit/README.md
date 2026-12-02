# audit/ — independent audit harness for the prefBO experiment logs

Every batch of run logs must pass this audit before a table or figure is built from it.
The harness does not trust pmpbo's own numbers: `truth.py` is a separate, minimal
reimplementation of the task (BOCoDe called directly, own g / a / λ-scaling / noise-scale
rule, own optimiser) and shares no code with `pmpbo`.

## One command

```bash
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
# gate a results directory (logs are searched recursively)
# exit code: 0 = no FAIL, 1 = FAIL, 2 = audit could not run, 3 = no FAIL but CANNOT AUDIT
$PY /global/u2/i/istewart/prefBO/audit/audit.py <results_dir> --code-dir /global/u2/i/istewart/prefBO/code_v2

# full gate: + the list of runs that should exist, + diff against the project's summary, + 3 determinism reruns
$PY audit/audit.py <results_dir> --code-dir code_v2 --tasks <task list> --diff-summary <summary.md> --rerun 3

# metamorphic tests of a code directory (no logs needed; ~20-40 min on a login node, 4 processes x 1 thread)
$PY audit/audit.py --meta-only --code-dir code_v2

# the audit's own unit tests (synthetic bugs planted in copies of pilot logs)
$PY -m pytest audit/tests -q
```

Output: a console report, `<results_dir>/AUDIT_REPORT.md` (override with `--report`) and
`AUDIT_REPORT_stats.csv` next to it. `--code-dir` is only read: the outcome-normalisation ranges
come from `<code-dir>/pmpbo/data/outcome_ranges.json` (they are not in the logs), and for
`--rerun` / `--meta` the package is first copied to `audit/work/snap_<hash>/` and executed
there, so a code directory that is being edited is never run in place and never written to.
The audit's randomness is seeded (`--seed`, default 20261130). It uses at most 4 threads
(`--threads 1 --max-procs 3` for one audit thread and three single-thread rerun processes).

Levels: **FAIL** = do not build tables from this directory; **CANNOT AUDIT** = a task or method
feature the harness does not implement (`CANNOT AUDIT: unknown <field>=<value>`): the affected runs
get no ground truth and no verdict, never a silent default, and the exit code is non-zero;
**WARN** = usable, but the comparison needs the stated caveat; **NA** = could not be checked because the logs lack a
field (the field is named); **PASS**.

## Files

| file | content |
| --- | --- |
| `audit.py` | command line, report |
| `truth.py` | independent ground truth: BOCoDe → normalised outcomes → g, a, c_a, s, U; own optimiser; reference levels |
| `checks.py` | checks A–E and G (log forensics) |
| `dynamic.py`, `_meta_runner.py` | checks F and H (execute a snapshot of the code) |
| `tests/test_audit.py` | planted-bug tests of the audit itself |
| `cache/optima.json` | the audit's own optima (delete to recompute) |
| `work/` | code snapshots, rerun and metamorphic logs |
| `reports/` | console output of the audits run on 2026-11-30, rerun (F) and metamorphic (H) reports |

## What the harness knows about a task (anything else is CANNOT AUDIT)

| field | implemented | from |
| --- | --- | --- |
| `problem` | any BOCoDe problem with ranges in the config | bocode directly |
| `g`, `g_params` | chebyshev (weights, tau, rho), target_then_min (targets, kappa, tau), priority (thresholds, tau) | written formulas |
| `a` | `held_back` (the removed normalised output), `synthetic` (−mean sin²(πK x_i) on `a_coords`), `bump` (−(1/d_a) Σ_k (x_{S[k]} − c_k)², c_k = 0.3 / 0.7 for even / odd k, S = `a_coords`), `none` | written definitions |
| `held_back`, `a_coords`, `a_K` | index range and native-coordinate range checked | |
| `lam`, c_a = std(g∘h)/std(a_raw), `target_err` (noise rule, bisection) | recomputed on the fixed native Sobol sample | written rule |
| `pad_d` | inactive extra coordinates | |
| `lift_d`, `lift_seed` | h(x) = h0(A x), a on the first native coordinates. The matrix is not in the logs and the written definition does not fix its random stream: it is read from the code directory (probe), compared with the audit's replica of the generator, and checked against the written structure. Reported as "verified against pmpbo's matrix only" | code + structure check |
| `sim_noise`, `tie_nu`, `flip_prob` | residual test of simulations; exact label probabilities | |
| method options | the 28 fields of `checks.METHOD_FIELDS`; `n_init_sim` (0 is a value), `sim_every`, `checkpoint_every`, `schedule` enter the budget checks; `exact_h` runs are flagged as diagnostics with uncounted access to the true h; costs `c_S/c_O/c_D` only steer the adaptive rule | |

With `--code-dir` the audit also *probes* a snapshot of the code: the code's own `Task.U`, `h`, `a`
are evaluated at 64 random designs per task and compared with the audit's; a disagreement is
reported with the design and both values. Logged `outcome_ranges`, `x_opt` and `code_version`
are used when present (ranges compared with the config, the audit's optimiser is started at the
logged `x_opt`, mixed code versions FAIL).

## What each check means

**A. Ground truth.** U is recomputed from scratch at every recommended design, every
simulated design and every design in a comparison; simulation outputs are compared with the
audit's h(x), oracle values with the audit's U. `s`, `c_a`, `std_g` are recomputed from their
definitions and compared with the log. The optimum is searched by the audit itself (2^17 Sobol
points with its own seed, all cube corners, 64+ L-BFGS-B starts, plus every design that
appears in any log of the directory). FAIL if: a logged U or regret differs from the
recomputation; a regret is below −1e-4 s; the audit or any design of any method beats the
logged optimum by more than 1e-4 s; the logged optimum exceeds anything attainable; the
normalisation ranges differ from a re-estimate by their stated rule. Reported per task: BOPE
floor (regret of argmax g∘h under U), best-corner regret, centre regret, expected best of N
random designs with N = each method's design count (N_S + 2 N_D), share of x* coordinates on
a bound, sd(U)/s and the error rate of the simulated human on random pairs. WARN if a task
has no BOPE floor (< 1 s) at λ > 0, if x* has half or more of its coordinates on a bound or
the best corner is within 5 s, if the human is near-deterministic (sd(U)/s > 10 or random-pair
error < 5 %), and for every method whose mean final regret does not beat a reference level.
With `--tasks FILE` the tasks of the task list that have no log yet are screened with the same
reference levels (use this before submitting a wave).

**B. Simulated human.** For every logged comparison the true probability is recomputed
(outcome comparisons from g at the logged outcome vectors, design comparisons from U).
Per task × method × query type: calibration of the labels (exact Poisson-binomial test by
seeded Monte Carlo, z test when the variance allows; Bonferroni over cells), binned
reliability table, orientation (agreement of the label with the sign of the true gap; fitted
multiplier of 1/s by maximum likelihood, likelihood-ratio test against 1), dependence
(fitted weight of a: must be 0 in outcome comparisons and 1 in design comparisons;
likelihood-ratio test and log-likelihood advantage over the wrong model; only testable at
λ > 0). Also reported: share of foregone pairs (|gap| > 3 s), near-duplicate pairs
(distance < 1e-3), repeated pairs, comparison designs on cube vertices.

**C. Information access.** Query types per method against the audit's own policy table
(`checks.policy`: BOPE no design comparisons, PBO no simulations and no outcome values,
composite no outcome comparisons, oracle only U); length and content of every outcome vector
(the held-back objective must not appear, neither appended nor as an affine copy of a
component); counts N_S / N_O / N_D against the query records and the budget; simulation
budget against the protocol; counts equal across methods (WARN if simulation counts differ
across simulator methods, e.g. adaptive schedules); identical initial designs across methods
and λ for the same problem / dimension / seed; λ-invariance of methods without design
comparisons (their whole query sequence must be identical across λ).

**D. Completeness and balance.** Unreadable logs, `*.failed` records, `*.tmp` files,
truncated runs (checkpoint sequence), duplicated cells; seed sets per (task, method) — FAIL
if they differ within a task or if a method is present on some tasks and absent on others;
with `--tasks FILE` every run of the task list must have a log (a line is matched on every option it
gives against the run's logged command line; lines whose `--out` is another directory are ignored;
incomplete cells are listed with their missing seeds); `--expect-seeds N`. Mixtures
inside one directory: library versions (FAIL), method config per method (FAIL), log
schema / engine per method (FAIL), thread counts (WARN), engines, run options, budgets, noise
scales (WARN).

**E. Model health.** Non-finite numbers anywhere in a log; logged fit status (FAIL when more
than half of the fits per comparison are "not converged"); logged hyperparameters piling up
at an extreme value (proxy for a bound); amplitude slopes and corr(â, a) from the logged
diagnostics; recommendations on exact cube vertices versus the position of x*; frozen or
constant recommendations; identical query sequences at different λ for methods that use
design comparisons (the comparisons carried no information about a); identical trajectories
of different methods. The report lists the fields that are not logged.

**F. Determinism** (`--rerun K`). K randomly chosen logs (logged wall time below
`--rerun-max-seconds`, threads ≤ 4) are rerun from their logged command line with a snapshot of
`--code-dir` at the logged seed and thread count; queries and regrets must be bit-identical.
A rerun whose configuration differs from the log (other defaults) is reported as "log not
produced by this code version".

**G. Statistics.** Mean ± SE per task × method at budget/3, 2·budget/3 and the final
checkpoint, and paired differences on the seed intersection for every method pair, computed
from the audit's own regrets; never pooled across tasks; seed counts in every cell.
`--diff-summary FILE` parses the Markdown printed by `scripts/summarize.py` /
`summarize_v2.py` and FAILs on any row whose n, mean or SE differ, or that cannot be
attributed to a single task.

**H. Metamorphic tests** (`--meta`, `--meta-only`). Run against a snapshot of the code with
small budgets. Exact, on the task and the human: the code's U and h equal the audit's at
random designs; padding with inactive variables leaves U and the optimum unchanged; at λ = 0
design-comparison labels do not change when a is replaced by garbage; outcome-comparison
labels do not change when a is replaced; order symmetry of the human. Per method, same
seed, trajectories must be bit-identical under: a constant added to g (`const_g`) or to a
(`const_a`), a replaced by garbage at λ = 0 (`lam0_a`), both items of every model-chosen
comparison presented in the opposite order with a consistent human (`swap`). Per method,
results must be statistically unchanged (Mann-Whitney over seeds, final regret and mean
regret over the run) under: relabelling the design coordinates (`perm`), showing outcomes as
1 − y with g mirrored (`flip_y`). A method that fails an invariance the others pass is
flagged. With the default 5 seeds the statistical tests only detect gross violations
(a borderline result is settled by `--meta-methods M --meta-seeds 30`; existing runs in
`work/` are reused). BoTorch-PairwiseGP methods are order-invariant only up to floating point
(first divergence around 1e-11, then amplified by the optimisers), so for them `swap` falls
back to the statistical comparison; the v2 engine stores (winner, loser) and is exact.

## Limits (stated, not hidden)

* The normalisation ranges, the lift matrix and x_opt are not in the logs. The ranges are
  read from the code directory and re-estimated from their rule; the lift matrix is
  re-built from its specification (same generator stream), so lifted tasks are not checked
  independently of that construction.
* Hyperparameters, their bounds and per-fit convergence are not logged (v1 logs: only ρ;
  v2 logs: output scale, ρ and lengthscales at checkpoints, no bounds). "Hyperparameter at
  bound" is therefore detected through symptoms.
* The code version is not logged; mixed code versions are inferred from schema, engine and
  config differences and from failed reruns.
* Fields to add to the logs: `code_version`, `outcome_ranges`, `x_opt`, `lift_matrix`,
  `hyperparameters` (after every fit, with bounds/priors), `fit_log` (per fit), `env`.
