# Named-baselines ledger (append-only)

Theiner et al. (arXiv 2603.24138, ECC 2026) and BOAP (arXiv 2402.17343, ECML PKDD 2024), implemented as themselves as far as
the setting allows. Every method run on the development problem gets an entry BEFORE (what, why, any decision rule) and AFTER
(result). Nothing is edited after it is written; corrections are new entries. Development problem ONLY: RE37 — native (g =
chebyshev, bump a on coordinates 0–3, λ = 1, noise target 0.3) and lifted d = 20 (bump on 0–2, λ = 3.14) and d = 50 (bump on
0–2, λ = 3.12), lift seed 0, as in notes/26. No run on RE33, RE34, RE35, RE41, RE42, RE61. Isolation: I do not read
`v5_heldout*`, `v5_breadth_knownS`, `v5_K6*`, `v5_K7*`, `analysis_heldout*` or notes numbered ≥ 30. Compute: login node, ≤ 2
single-thread processes, ≤ ~60 CPU-minutes in total. Code: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named/`.

## Entry 1 — 19:28 — setup (no run)

- Papers read in full from the arXiv HTML versions (v1 of each), saved with plain-text extractions in
  `baselines/named_papers/` (`theiner.txt`, `boap.txt`; PDFs alongside). Theiner: sections II–V incl. eqs. (8)–(9), (15)–(16),
  (23)–(26) and the experimental paragraph of section V. BOAP: sections 3.1–3.3, Algorithm 1, section 5, appendix A.2.2, A.3,
  A.4.1–A.4.3.
- Copy: `rsync` of `v5_R3` (without `__pycache__`, `.pytest_cache`) to `v5_named`; `diff -rq` identical; code hash of the copy
  before any change `e450d3c649c72ddc` = the frozen v5_R3 hash.
- Notes read for context: 13, 21, 26, 27, DEV_LEDGER (all entries), 01 and 06 (the parts on the two papers). Logs read so far:
  the `cli`/`timing`/`counts`/`code_version` fields of two `v5_R3_dev` logs (to get the task arguments). No regret of any
  existing method on any frozen task was read.

## Entry 2 — 19:37 — interruption and state check (no run)

The session was stopped by an account usage limit while the code was being written and resumed on another account at
19:37. Entry 1 was written before the stop and is not reconstructed. State found: in `v5_named/pmpbo/methods/` three new
files, complete (each ends with its `run_*` entry point): `named_common.py` (19:31; probit Laplace in duel space, proxies,
property-comparison oracle), `theiner.py` (19:33), `boap.py` (19:34); `methods/__init__.py` has the appended registration
block (8 names: `theiner_ar1{,_knownS}_{lin,trueg}`, `boap{,_knownS}_{lin,trueg}`, with a collision assert); one statement
of `tests/test_methods.py` changed (the pilot-engine parametrisation also leaves out the new names, which by design fail its
50/50-split assertion — the same kind of edit as notes/21 section 8). No method has been run, no test has been run, no
results directory exists for these methods (`ls prefbo_runs | grep named`: nothing). One python process on the node
(`v2_additive.py`) is not mine. Scope note from the coordinator recorded: task files only on the existing engineering tasks
(frozen breadth + held-out cells), as planned.

## Entry 3 — 19:50 — code state, acceptance test and predictions, written BEFORE any validation run

**Code.** As in entry 2, plus `pmpbo/tests/test_named.py` (25 tests: registry; probit Newton = MAP of the same objective by
BFGS; AR1 evidence gradient = finite differences; the reparametrised likelihood equals eq. (26) of Theiner et al. with
c = 1/(√2 σ_n); the low-fidelity variance lowers a comparison's curvature; with no comparisons the AR1 posterior is the
scaled proxy (eq. 23, no ρ); fitted proxy scale positive on synthetic answers; analytic EUBO = Monte Carlo; property
comparisons: label 1 = first design, answer depends on a alone; rank GP recovers the property and winners get the higher
latent; Gibbs kernel = SE for constant lengthscale and PSD; BOAP recommendation = best observed proxy; same-seed identity,
budgets and schema for all 8 names; known-S refused on a held-back task; information access: U / g / a are reached only
through the scorer, the engineer's answers, U's internals and the two logging test sets). Result: 25 passed (after two
fixes of MY TESTS, not of the methods: a wrong module assertion; and the rank-GP test, which first used only near-neighbour
pairs — there the paper's hyperparameter objective eq. (5) drives the lengthscales to the upper bound 1 (test-set correlation
0.67, 0.97 with all pairs). That is a property of the published rule; it is kept and goes to notes/32; the test now checks
both regimes.) Functional smoke at budget 6 (native, seed 0, both `_lin` arms) ran; 13 s.

**Acceptance test** `baselines/named_dev/acceptance_named.py` (criteria in its docstring): Theiner A0–A6 (DEV_LEDGER entry 16's
T1, T2, T5, T6; T3 "plausible set" has no counterpart under EUBO and is replaced by A3 "repeats of an earlier pair"; T4 is
taken on the sd of the EUBO pair's difference, median of duels 91–100 against 1–10). BOAP B0–B3 (budget accounting, duplicate
Thompson proposals ≤ 20 %, rank GP tracks a (corr ≥ 0.5; known-S and native only), and the method optimises its OWN target:
final proxy value ≥ 95th percentile of the proxy over Sobol designs). An arm passes only if all its validation runs pass.
Repair rule: a failing arm may be changed once, and only to remove a coding defect identified in the trace; no setting is
tuned. Otherwise it is excluded from the task files and reported.

**Predictions (before any run; "ours" = `ours_v2_beta1` on native tasks, `ours_v3_knownS` on held-out cells; units s; D_p =
per-problem mean paired difference baseline − ours, problems as units as in notes/27):**
- N1 `theiner_ar1_trueg`, native breadth, R100: |D_p| < 0.3 on ≥ 5 of 8 problems (a given true g plus a residual reaches the
  optimum as `residual_two_phase_trueg` did). R20: ahead of ours (D_p ≤ −0.5) on ≥ 5 of 8 (proxy given, simulations up front).
- N2 `theiner_ar1_lin`, native, R100: behind ours by ≥ 0.3 on ≥ 4 of 8 problems (wrong proxy and EUBO pairs; the EUBO arms of
  notes/21 lost to ours on 13–14 tasks). Development native task: R100 ≤ 1.0 for `_trueg` and ≤ 2.0 for `_lin` (mean, 3 seeds).
- N3 `boap_trueg` and `boap_lin` sit near the regret of their proxy's own optimum (the BOPE floor ≈ 10 s for `_trueg`; r3 lin of
  notes/21 for `_lin`), because a is not in BOAP's objective: mean R100 ≥ 5 s on ≥ 20 of 24 native tasks; ours better by
  ≥ 3 s on ≥ 7 of 8 problems. `boap_knownS_*` − `boap_*`: |difference| < 1 s pooled (S helps the feature, not the target).
- H1 held-out, d = 50: `theiner_ar1_knownS_trueg` − `ours_v3_knownS` ≥ +1 s pooled over the five dimension-test problems
  (the g∘h part is fixed by a low-fidelity GP of 152 simulations, frozen before the first comparison; the known-S residual
  cannot correct a measured-part error spread over 50 coordinates). `theiner_ar1_knownS_lin` − ours ≥ +2 s pooled
  (cf. `residual_two_phase_lin_knownS`: 2.5–2.8 s on development).
- H2 held-out, every cell: `boap*` − `ours_v3_knownS` ≥ +5 s pooled at each d.
- What would refute the claim "named baselines do not match ours": N1 failing in the direction of Theiner ahead at R100 on
  ≥ 4 problems, or H1 with Theiner-trueg within 0.5 s of ours at d = 50.

**Plan of development runs (no setting depends on them; budget ~50 CPU-min, measured as I go):** batch 1, two processes:
native `theiner_ar1_trueg` and `_lin` seeds 0–2; native `boap_trueg` and `boap_lin` seeds 0–1. Batch 2: d = 50
`theiner_ar1_knownS_trueg` seeds 0–1, `theiner_ar1_knownS_lin` seed 0, `boap_knownS_trueg` seed 0, `boap_lin` seed 0 (time and
memory); d = 20 `theiner_ar1_knownS_trueg` seed 0, `boap_knownS_lin` seed 0. Then the reproduction checks and the full suite.

## Entry 3 — 20:05 — AFTER, batch 1 (native RE37, bump 0–3, λ = 1; code hash 92e18e099fc6fe08; regret/s at 10..100)

| run | regret/s | R100 = g∘h + a | CPU s; peak GB | acceptance |
| --- | --- | --- | --- | --- |
| `boap_trueg` s0 | 10.06, 10.06, 8.70, 8.23, 8.23, 8.18, 9.45, 9.52, 9.52, 9.52 | 9.52 = −0.52 + 10.04 | 12; 0.56 | PASS (B1 0.00, rank corr 0.93) |
| `boap_trueg` s1 | 2.00, 2.00, 0.40, 3.95, 3.95, 7.16, 7.16, 7.16, 7.67, 7.67 | 7.67 = −0.49 + 8.15 | 14; 0.56 | PASS (0.00, 0.88) |
| `boap_lin` s0 | 10.06, 10.06, 2.47, 6.39, 7.84, 8.75 × 5 | 8.75 = 2.12 + 6.62 | 12; 0.52 | PASS (0.09, 0.89) |
| `boap_lin` s1 | 2.00, 2.00, 11.34, 8.70 × 3, 8.57 × 4 | 8.57 = 2.15 + 6.42 | 11; 0.52 | PASS (0.09, 0.83) |
| `theiner_ar1_trueg` s0 | 2.10, 1.88, 4.23, 2.38 × 7 | 2.38 = 0.50 + 1.87 | 187; 2.0 | **FAIL** A1 0.61, A3 1.00, A4 3.78 |
| `theiner_ar1_trueg` s1 | 0.71, 0.94, 0.97, 0.99, 1.00, 1.02, 1.02, 1.06, 1.07, 1.08 | 1.08 = 0.38 + 0.69 | ≈ 190; – | **FAIL** A3 0.88, A4 2.64 |

BOAP: as predicted (N3) — healthy traces, the rank GP tracks a (r = 0.83–0.93), and the regret RISES as the method converges on
its own target, the proxy, whose optimum ignores a. Arm h chosen in 0–40 % of iterations; the rank-GP lengthscales sit at the
upper bound 1 (the eq. (5) property noted in entry 3).

Theiner: both runs fail. Trace of s0: from duel 42 to 100 the SAME pair (the incumbent and a design 0.94 away) is asked 58
times; posterior mean gap 8.84 noise units, posterior sd of the difference 4.9 and not shrinking; the answers are all the
same. Decomposition (LF GP rebuilt from the log): the low-fidelity part of that sd is c·sd_lf = 0.19; the rest is the
residual δ~. Mechanism: under Laplace, a saturated probit answer has ~zero curvature at the mode, so repeated "x1 wins" never
truncates the upper tail of f(x2) − f(x1); EUBO values exactly that tail and asks the pair again. s1 shows the same
signature with a smaller gap (3.3–4.2, sd 2.4 → 3.1 rising). This is a defect of MY departure (Laplace instead of the paper's
NUTS): the exact posterior is truncated by such answers. Not a tuning matter.
Batch 1A was stopped after s1 (`_trueg` s2 and the three `_lin` runs were not made; no partial log was written — the runner
writes only on completion). CPU so far ≈ 12 min (runs 7.5, tests and smoke 2.5, reproduction check running).

## Entry 4 — 20:08 — BEFORE: the one allowed repair of `theiner_ar1_*`

Change: the latent posterior of δ~ used for prediction (EUBO, posterior mean, recommendation) is computed by Expectation
Propagation (GPML Alg. 3.5, sequential site updates, in duel space with the per-comparison offset and scale of eq. (26)) instead
of Laplace. EP moment-matches each probit factor, so a decided answer truncates the tail as the exact posterior does; EP is the
standard close approximation to MCMC for probit GP classification (Kuss & Rasmussen 2005). Hyperparameters stay MAP on the
Laplace evidence (unchanged code). No constant is introduced except EP's convergence tolerance (1e-6, max 50 sweeps, no
damping unless a sweep fails). BOAP keeps Laplace (the paper's own inference). New unit tests first: EP exact for a single
comparison (truncated-Gaussian moments), and the regression test "60 identical decided answers shrink the pair's posterior
sd under EP, not under Laplace". Then rerun the batch-1 Theiner plan (native `_trueg` and `_lin` seeds 0–2) with the
acceptance test unchanged. If it fails again, Theiner is excluded from the task files and reported.

## Entry 4 — 20:20 — AFTER (repair implemented; checks) and BEFORE batch 2

- Reproduction check (`named_dev/verify_unchanged_named.py`, output `verify_unchanged_named.out`; 147 CPU-s, 0.6 GB):
  `ours_v3_knownS` (v5_R3_dev, native λ 3.93, seed 0, 152 queries), `pbo_v3_knownS` (same cell, 100 queries) and
  `ours_v2_beta1` (suite_breadth, same cell, seed 0, 133 queries), each re-made from `v5_named` with the CLI arguments stored in
  its log: every query and every checkpoint (x_rec, regret) identical. ALL IDENTICAL. (The third rerun carries hash
  2def10121bfe58ae because the EP edit landed in the new modules while it ran; the files it executes are unchanged.)
- EP implemented (`named_common.probit_ep`, `ProbitDuels.refresh(method='ep')`, used by `AR1Model.refresh` only). Tests: 27
  passed (new: EP exact for one comparison against quadrature; recorded failure pattern — 60 decided answers on one pair with
  gap 8.8 — leaves the Laplace sd at its prior value 6.32 and shrinks the EP sd to 3.59). One test bug of mine fixed (prior sd
  computed before the first refresh). Code hash now **2def10121bfe58ae**.
- Batch 2 (BEFORE): native `theiner_ar1_trueg` seeds 0–2 and `theiner_ar1_lin` seeds 0–2 (two processes), acceptance test
  unchanged. Pass rule: all six runs pass A0–A6. Then the lifted runs of entry 3's plan.

## Entry 5 — 19:52 — correction of times (no run)

The clock times in the headers "Entry 3 — 19:50", "Entry 3 — 20:05 — AFTER", "Entry 4 — 20:08" and "Entry 4 — 20:20" were
written as estimates, not read from the clock, and are wrong (all are earlier). The ORDER of events is as written. From the
clock: session resumed 19:37 (entry 2); batch 1 logs 19:44–19:47 (file times in `named_dev/logs/`); batch 2 started
19:50:55 (process start). From here on every header time is read with `date`.
- (addendum to entry 5) batch-1 log file times are 19:41:32–19:47:05 (BOAP 19:41–19:42, Theiner 19:44 and 19:47), not 19:44–19:47.

## Entry 6 — 19:59 — AFTER batch 2 (native, repaired Theiner, hash 2def10121bfe58ae; regret/s at 10..100)

| run | regret/s | R100 = g∘h + a | CPU s | acceptance |
| --- | --- | --- | --- | --- |
| `theiner_ar1_trueg` s0 | 0.72, 0.46, 1.11, 0.86, 0.83, 0.92, 0.87, 0.87, 0.87, 0.88 | 0.88 = 1.56 − 0.68 | 176 | PASS (A3 0.22, A4 0.12) |
| `theiner_ar1_trueg` s1 | 0.61, 2.03, 0.21, 0.17, 0.26, 0.21, 0.12, 0.09, 0.09, 0.08 | 0.08 = 0.05 + 0.03 | 148 | PASS |
| `theiner_ar1_trueg` s2 | 0.16, 0.99, 0.65, 0.65, 0.79, 0.67, 0.67, 1.55, 1.04, 1.10 | 1.10 = −0.04 + 1.14 | 159 | PASS (A5 0.87) |
| `theiner_ar1_lin` s0 | 4.90, 2.90, 2.25, 2.19, 2.19, 2.18, 2.19, 2.20, 2.20, 2.20 | 2.20 = 0.38 + 1.82 | 122 | PASS |
| `theiner_ar1_lin` s1 | 3.36, 2.45, 0.77, 0.71, 0.58, 0.66, 0.79, 0.74, 0.86, 0.89 | 0.89 = 0.52 + 0.36 | 118 | PASS |
| `theiner_ar1_lin` s2 | 1.13, 0.21, 0.39, 0.27 × 5, 0.26, 0.26 | 0.26 = 0.06 + 0.20 | 135 | PASS |

**Theiner passes on the native task** (6 of 6). Means R100: `_trueg` 0.69, `_lin` 1.12 (development prediction N2:
≤ 1.0 / ≤ 2.0 — `_trueg` misses its bound by 0.2 s; `_lin` holds). For reference only (DEV_LEDGER entry 7b, read there,
seeds 0–4): `ours_v2_beta1` 0.12, `pbo_v2_beta1` 0.34 on this task. 0 fit failures, 0 EP non-convergence. Traces: pair sd
falls from ≈ 2.7 to 0.13–0.15, no repeated pair beyond 22 % of the last 50 (s0 trueg), no far duels.
Memory: ru_maxrss of a process running three seeds in turn rises 1.8 → 4.0 → 6.2 GB (`_trueg`) and 1.2 → 2.4 → 3.8 GB
(`_lin`): the first run's peak is 1.2–1.8 GB at d = 4; growth across runs within one process (the node driver starts one
process per run, so it does not apply there). Per-run peak at d = 50 is measured below with one run per process.
Note: rerunning with `overwrite=True` replaced the two batch-1 (Laplace) Theiner logs of the same file name; their numbers
are kept in `results.jsonl` and entry 3 (the traces quoted there were read before the overwrite). CPU so far ≈ 29 min.

## Entry 7 — 19:59 — BEFORE batch 3 (lifted RE37; no setting depends on it)

One run per process under `/usr/bin/time -v` (CPU and peak memory per run), two processes: A = `theiner_ar1_knownS_trueg`
L50 s0, then `theiner_ar1_knownS_lin` L20 s0; B = `theiner_ar1_lin` L50 s0 (no-S, 50 residual lengthscales: the slowest
arm), then `boap_knownS_trueg` L50 s0, `boap_lin` L50 s0. Acceptance as written (A6 / B2 apply to known-S arms and native
only). Purpose: health at d = 20/50, time and memory for the task files. Expectation (H1 development form): known-S `_trueg`
at d = 50 ends ≥ 1 s (g∘h part from the frozen LF GP), above `ours_v3_knownS`'s development 0.30; BOAP ≥ 5 s. Fewer seeds
than the round-3 standard (3 at d = 50) — compute (≈ 30 of 60 CPU-min left); stated as a limitation.

## Entry 7 — 20:08 — AFTER batch 3 (lifted RE37; hash 2def10121bfe58ae; one run per process; regret/s at 10..100)

| run | regret/s | R100 = g∘h + a | CPU s (user+sys) | peak RSS GB | acceptance |
| --- | --- | --- | --- | --- | --- |
| `theiner_ar1_knownS_trueg` L50 s0 | 0.85, 0.95, 0.86, 0.98, 1.03, 0.91, 0.99, 0.98, 0.98, 0.98 | 0.98 = 0.57 + 0.41 | 253 | 0.90 | **FAIL** A1 0.48, A3 0.58 |
| `theiner_ar1_lin` (no S) L50 s0 | 19.15, 19.01, 19.01, 18.70, 18.76, 18.44, 18.39, 18.60, 18.42, 18.34 | 18.34 = 1.86 + 16.49 | 147 | 0.90 | **FAIL** A1 0.77, A2 10 |
| `theiner_ar1_knownS_lin` L20 s0 | 12.03, 6.72, 7.03, 7.00, 7.01, 6.94, 2.26, 2.35, 2.34, 2.28 | 2.28 = 2.09 + 0.19 | 160 | 0.84 | PASS |
| `boap_knownS_trueg` L50 s0 | 8.79 × 5, 9.23, 10.07, 9.76, 9.61, 6.25 | 6.25 = 3.18 + 3.07 | 28 | 0.57 | PASS (rank corr 0.94) |
| `boap_lin` L50 s0 | 10.28 × 5, 12.04, 12.93, 12.25, 14.49, 14.45 | 14.45 = 3.20 + 11.25 | 30 | 0.55 | PASS (0.55, not required) |

**Trace diagnosis of the two failures (no run).** (i) Every "far" duel (sup-distance 1.0) of both runs differs in ONE non-S
coordinate flipped between 0 and 1 (mean |Δx| over the other coordinates 0.02–0.05): local single-coordinate pairs, produced by
the L-BFGS refinement of EUBO pushing one coordinate to a bound — not the extreme pairs A1/A2 were written to catch (DEV_LEDGER
entry 16 targeted the plausible-set engines). (ii) `knownS_trueg`: from duel ≈ 40 the repeated pair has identical x_S, so the
residual δ~ (kernel on x_S) contributes nothing to its uncertainty; the pair's sd (0.24–0.28, flat) is entirely c²·Var[g_lf].
In eq. (26) of the paper that variance sits in the comparison noise and no comparison can reduce it, so EUBO keeps finding the
same unresolvable near-tie (answers alternate, |mean gap| ≈ 0.15). This follows from the published model + EUBO once the
low-fidelity variance is not negligible (152 simulations in 50 dimensions; the paper: 100 in 5); it is not the decided-pair
defect of entry 3 and not a coding error. Cost here: ≈ 50 of 100 comparisons spent on it; the run still ends at 0.98 s.
(iii) `theiner_ar1_lin` without S: x_S stays at the corner (0, 1, 0) for all 100 duels; δ~ with 50 lengthscales never
explores x_S; a part 16.5 s. Not degenerate in the A3/A4 sense (A3 0.10, A4 0.31).
**Decision, by the rule of entry 3:** the repair allowance is spent (entry 4) and there is no coding defect to remove, so no
code change and no change of the criteria. Theiner arms are NOT in the main held-out task file. They go to a separate,
labelled file for the manager's decision (`N_heldout_theiner_FAILED_ACCEPTANCE.tasks`), because they are the named method run
as published and the failure is a property of that method at d = 50, which a referee comparison may want shown. BOAP passes in
all 7 runs. CPU so far ≈ 41 min.

## Entry 8 — 20:08 — BEFORE: last checks

(a) `theiner_ar1_knownS_trueg` L50 seed 1 (one more trace at d = 50 for the manager's decision; no setting depends on it).
(b) Full test suite of the copy, in parallel. Then freeze at the resulting hash (expected unchanged: 2def10121bfe58ae).

## Entry 8 — 20:14 — AFTER last checks, and FREEZE

- `theiner_ar1_knownS_trueg` L50 seed 1: regret/s 6.15, 0.88, 2.13, 0.50, 0.52, 0.45, 0.48, 0.46, 0.37, 0.39; R100 0.39 = 0.34 +
  0.05; 309 CPU-s, 0.92 GB. Acceptance: FAIL on A1 only (0.65; the single-coordinate flips of entry 7), A3 0.04, A4 0.19. Two-seed
  development mean at d = 50: 0.69 s (0.98, 0.39). Prediction H1 (≥ +1 s above ours_v3_knownS, whose development mean there is
  0.30, notes/26 section 9) already looks doubtful on development; it is NOT revised.
- Full suite of the copy (`named_dev/pytest_full.out`): **126 passed, 0 failed** (v5's 99 + 27 new), 213 CPU-s.
- `diff -rq` against v5_R3: only the three new modules, the new test file, `methods/__init__.py` (appended block) and the one
  statement of `tests/test_methods.py` (PILOT also leaves out `theiner_*`, `boap_*`). Reproduction check: entry 4 (ALL IDENTICAL).
- **FROZEN: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named`, code hash `2def10121bfe58ae`** (write permission
  removed on `pmpbo/methods`, `pmpbo/tests`, `pmpbo/*.py`; `pmpbo/data` caches stay writable for the node's warm-up). Every
  run after the repair (entries 6–8) carries this hash.
- Totals: 21 development method runs, all RE37 (BOAP 7; Theiner 14, of which 2 of the Laplace version); CPU ≈ 50 min (runs ≈ 39,
  tests ≈ 6, reproduction ≈ 2.5, acceptance and diagnosis ≈ 2); never more than two of my processes.
- Task files (`baselines/tasks_named/`, generator `make_named_tasks.py`): `N_native.tasks` 1,920; `N_heldout.tasks` 920
  (BOAP arms); `N_heldout_theiner_FAILED_ACCEPTANCE.tasks` 920 (decision of entry 7).
