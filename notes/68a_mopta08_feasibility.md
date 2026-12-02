# 68a — MOPTA08 feasibility, task construction, reference optimum (2026-12-01)

Basis: notes/65 change #3. Operator record. §0–§3 were written **before any screening number existed** (before
the first screening job was submitted); later sections are appended as results arrive.

## 0. Binary and precautions
- `/pscratch/sd/i/istewart/prefbo_runs/untrusted_binaries/mopta08_elf64.bin`, sha256
  `2ad78a256980134c2a84debd4ff15a53534c812f48175577f9155cdd22d6ffb5`: **matches** notes/33 §6 and `PROVENANCE.txt`
  (full 64 hex digits compared, 2026-12-01).
- Runner `pmpbo/mopta08_bin.py` (new file in the work copy): re-checks the sha256 of the source and of its private
  executable copy before the first call in every process (mismatch → RuntimeError, nothing runs). It keeps 16
  identical executable copies in `untrusted_binaries/run_tmp/exe/` (mode 0700). Each call runs in a fresh temp
  dir `untrusted_binaries/run_tmp/<host>_<pid>/tmpXXXX/`, under `unshare -rn` (no network), with a 120 s timeout and
  no shell. The dir is removed after `output.txt` is read; each process removes its own `<host>_<pid>` dir at
  exit. The binary writes only `output.txt`. Nothing else was downloaded.
- Login node: one 4-evaluation smoke run, plus one `/usr/bin/time` profile of a single call. Everything else
  ran on debug compute nodes (jobs 62352332, 62352356, 62352392 cancelled or failed during development of the
  runner; 2 benchmark jobs 62352476, 62352537; feasibility job 62352655, below).

## 1. Feasibility (compute node, method-free)
| quantity | value |
| --- | --- |
| outputs | 69 = mass (minimised) + 68 constraints (feasible iff c ≤ 0), printed with 16–19 significant digits |
| deterministic | yes (bitwise identical on repeat) |
| time per call, sequential | 0.14 s (compute node), 0.25 s (login); CPU-bound (0.09 s user + 0.07 s sys, 108 MB RSS, 28k minor page faults, no I/O wait) |
| parallel throughput, 1 node | 55 evals/s with one executable copy (concurrent page faults into one Lustre-backed file serialise); **≈ 475 evals/s** with 16 copies and 128 spawned worker processes (large batches) |
| smoothness | forward differences stable from h = 1e-1 to 1e-8 on every probed coordinate/output (12 coordinate × base pairs) |
| structure | **mass is exactly linear in x** (linear least squares on 9,000 random designs: held-out max error 1e-11). The 68 constraints are not low-order polynomials (linear fit: median held-out relative RMSE 0.37; a full quadratic does no better) |
| feasibility | **0 of 65,536** Sobol designs feasible; 3–42 constraints violated (median 24); max cᵢ from 0.13 to 4.1. Best-known feasible mass 222.74 (Jones 2008) is below the whole Sobol range of mass (250–351) |

Consequences:
- Simulation cost in a method run is small: ≈ 300 simulations + the 512-design diagnostic set + ≈ 200 utility
  calls for duels and scoring ≈ 1,000–1,200 calls ≈ 3 min per run sequentially, comparable to the d = 120 truss.
  Node-wide, the ≈ 475/s ceiling is shared by all runs on a node.
- There is no gradient. The package's optimiser and the screening rule need one. `Mopta08.raw` is a torch
  autograd Function whose backward is a forward-difference Jacobian (h = 1e-6, a backward step at the upper bound).
  Its 124 perturbed designs go to the worker pool as one batch, prefetched with the forward point, so one gradient
  costs ≈ 0.3 s on a node. Methods never ask for this gradient.

## 2. Measured outcomes h (m = 3) — engineering reasons
- y₀ = −mass. This is MOPTA08's own objective; vehicle mass drives cost and fuel use.
- y₁ = −KS₅₀(c₁..c₆₈). The worst constraint value, smoothed by Kreisselmeier–Steinhauser with ρ = 50 as on the
  trusses. Engineering meaning: the margin of the most critical requirement (feasible iff max cᵢ ≤ 0).
  **KS-floor check (notes/39–41):** the constraints are O(1), not utilisations ≪ log(68)/ρ = 0.084. Over 65,536
  Sobol designs, KS₅₀ − max c ≤ 0.029 (median 0.000), with corr(KS₅₀, max c) = 0.99999. After the package's
  percentile normalisation, 2.4 % of the cube has y₁ > 0.95, and the outcome spans [−0.19, 1.07]. Not flat.
- y₂ = −Σᵢ τ·softplus(cᵢ/τ), τ = 0.05. This is the total (smoothed) violation: how much redesign the whole spec
  needs, not only its worst item. Corr with y₁ is 0.74, so the two carry different information (4 constraints
  are the worst one in 93 % of the cube; the total sees all 68). Normalised spread: 3.5 % above 0.95; range
  [−0.41, 1.06].
- corr(mass, y₁) = −0.08 and corr(mass, y₂) = −0.17: mass trades off against both constraint outcomes, which
  is what makes g a real trade-off.
- Not used: the count of violated constraints (an integer, not GP-smooth). The 68 individual constraints are
  not used either (m = 68; the trusses use m = 3).
- Normalisation: the package's rule (0.5th/99.5th percentile over the fixed 2¹⁶ Sobol range sample, not
  clipped). Designs near the constrained optimum lie beyond the bulk (mass 222.7 maps to y₀ ≈ 1.8; zero
  violation maps to y₁, y₂ ≈ 1.08–1.09), as for the trusses' deep tails.
- g = Chebyshev (package default, uniform weights), as in every truss confirmatory cell.

## 3. Cells (rule fixed here, before screening)
- Unmeasured part a = `bump` on 3 design variables (`hidden.a_bump`; centres 0.3/0.7/0.3), as on the trusses. The
  variables are anonymous and normalised, so no engineering choice is possible. The rule copies TRUSS120's (the
  other ungrouped problem without a grouping):
  - **cell A:** variables **0 1 2**; fallback 30 31 32;
  - **cell B:** variables **60 61 62**; fallback 90 91 92.
  A fallback is screened only if the first choice fails, at most once per cell.
- λ and pass/fail: exactly notes/47 §3. The rule is `screen_v5.screen_one("MOPTA08", "chebyshev", "bump", coords,
  None, None, n=2**14)` with `TaskConfig = partial(TaskConfig, held_back=None)`, unchanged code. Pass iff λ was
  matched and `fails` ⊆ {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}.
  Driver: `/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08/screen_mopta08.py`. Its only additions, none of
  which changes a number: memo preload of the fixed Sobol sets, verified by re-evaluation; pass-through timing
  wrappers; an FD-gradient check.
- Nobody looks at λ, corner, centre or sd(U) to choose cells; only the pass rule decides.

---
*(§4 onward appended after screening.)*

## 4. Screening of cell A (notes/47 §3 rule, unchanged code)
**Jobs.** The first job, 62353324, was cancelled after the λ = 0 optimum to add memo persistence. It was
followed by 62357173 (2 h, time limit) and 62362290 `mopta_A` (finished cell A in 10.5 min, then cancelled during the fallback). The resumed job
replayed every finished phase from the persisted memo with 0 binary calls (deterministic), so the row is
exactly what one uninterrupted call would return.
- **λ = 0 optimum shared across hint sets.** At λ = 0, U = g∘h + 0·c_a·a does not depend on the hint set bit for
  bit. The cached λ = 0 optimum of cell A was therefore copied, with a `provenance` field, to the keys of
  30 31 32 / 60 61 62 / 90 91 92 in `optima.json` (the identical computation, ≈ 33 min each).
- **Cost of the rule on a black-box d = 124 problem:** ≈ 2.5 M binary calls per cell. The λ = 0 package optimum
  took 33 min (0.67 M calls); the 26 bisection polishes 41 min; the λ* package optimum 65 min (1.47 M calls);
  get_refs 3.4 min; the 8 check polishes and the near-maximiser SLSQP ≈ 25 min. That is ≈ **2.8 node-hours per
  cell** (≈ 2.3 h when the λ = 0 optimum is shared).

**Row (verbatim fields):**
`{"a_coords": [0, 1, 2], "lam": 1.31, "matched": true, "cost_s": 10.11, "corner_s": 5.54 (bound, d > 20),
"centre_s": 11.82, "sdU_s": 5.20, "err_random": 0.074, "s": 0.019534, "u_opt": 0.0074309, "gh_max": 0.0082254,
"uopt_check_s": +0.0223, "cost_min_s": -0.026, "cost_max_s": 18.6, "n_boundary": 63 (51 %),
"fails": ["min cost over near-maximisers >= 3 s", "cached optimum not beaten (> 0.01 s)"], "prereg_pass": false,
"code_version": "4f5e74095dde2415"}` (full JSON: `drivers/mopta08/screen_rows.json`).

**Verdict under the rule: cell A FAILS**, and only on the optimum-validation check. The independent 8-start polish
beat the package optimum by 0.022 s, against the 0.01 s tolerance; that is 0.2 % of the 10 s cost of ignoring a.
Every substantive criterion passes: matched cost, best corner ≥ 4 s, 2 ≤ sd(U)/s ≤ 30, centre ≥ 3 s. The
near-maximiser caveat fails as on every truss cell.
- This is the "optimum cannot be validated" issue of notes/33 in concrete form. The package optimiser (24
  L-BFGS-B starts, FD gradients, maxiter 500) is not accurate to 0.01 s at d = 124 on a non-certifiable black box.
- By the rule the fallback (30 31 32) is next. It was started and then stopped after ~13 min. Its progress is in the
  memo and resumes on relaunch. It costs ≈ 2.3 node-hours, and the same check will very likely fail again for
  the same reason (it is a property of the optimiser on this problem, not of the hint set).
- Cell B (60 61 62) was not screened (≈ 2.3 node-hours).
- **Decision for the lead (not taken by me):** see §8.
- Disclosure: any amendment would be decided after this row was seen. The failing item is an optimiser-accuracy
  tolerance, unrelated to effect size; λ, cost, corner and centre are unaffected by it.

## 5. Integration (step 4)
- Work copy `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08` (cp -a of `code_snapshots/v5_bopeprobs`,
  9f44b6cd13255cf5). `diff -r --exclude=data --exclude=__pycache__` against the snapshot shows only: new
  `pmpbo/mopta08_bin.py` and `pmpbo/mopta08_problem.py`, plus 9 appended lines in `pmpbo/eng_problems.py`
  (`ENG["MOPTA08"]`, imported lazily). Package hash now **4f5e74095dde2415**.
- **Existing problems unchanged.** Two frozen truss-confirmatory lines (TRUSS25, members 9 11 13, λ = 2.27, seed 10,
  budget 100; `pbo_v3` and `sim_design_composite_v3`) were rerun in the new copy. Every query and every checkpoint
  U_rec is **identical** to the `v5_truss_conf` logs, and so is the final regret.
- **Smoke, MOPTA08 cell A** (λ = 1.31, dev seed 0, budget 20, debug node; output in
  `/pscratch/sd/i/istewart/prefbo_runs/v8_mopta08_smoke/`). All 5 arms run. Hash 4f5e74095dde2415, 0 fit failures:

| arm | N_S / N_O / N_D | wall (s) | regret/s at n = 10, 20 (dev seed; not analysed) |
| --- | --- | --- | --- |
| sim_design_composite_v3 | 260 / 0 / 20 | 588 (fit 448) | 13.3, 7.3 |
| sim_design_composite_v3_knownS | 260 / 0 / 20 | 706 (fit 564) | 14.2, 3.4 |
| pbo_v3 | 0 / 0 / 20 | 82 | 8.4, 9.5 |
| pbo_v3_knownS | 0 / 0 / 20 | 86 | 12.0, 7.2 |
| pbo_v2_beta1 | 0 / 0 / 20 | 83 | 11.2, 11.3 |

- Incident: in a first smoke attempt, both SD arms failed. My own cleanup of `run_tmp/` removed their live
  temp dirs. The runner now recreates its work dir before each call, and cleanups are restricted to dirs of
  finished jobs. The smoke was rerun from scratch; the failed outputs were my own and were deleted.
- **Run-time estimate (budget 100):** the SD arms scale like TRUSS120 (ratio total/n = 20 ≈ 5.4), giving
  ≈ 3,200–3,800 s per run at 2.5 GB. The PBO arms take ≈ 150–300 s. Binary calls per run are ≈ 1,100 (SD) and ≈ 750
  (PBO), far below the node ceiling.

## 6. Reference optimum ("best-known design"), cell A (λ = 1.31): why MOPTA08's optimum cannot be validated, and what we do instead
**The problem, stated explicitly.** MOPTA08's outputs come from a black-box binary, so no certificate (bound,
convexity, exact gradient) exists for max U. The published best-known mass 222.74 (Jones 2008) refers to the
constrained mass problem, not to our U. So "regret" can only be measured against a best-known value, and every
claim must allow that value to rise. Measured:

**Stage 1 (pre-set in `ref_mopta08.py` before its first run; job 62363397, 21 min).**
- Method: L-BFGS-B on U with FD gradients (maxiter 700 × 2 passes) from P (the package optimiser's point), 6
  independent uniform-random starts R0–R5 and the 3 Sobol-best starts T0–T2; then CMA-ES (60k evaluations) from
  the best end point.
- Gaps to u_ref (s): P 0.039; R0 1.15, R1 0.15, R2 0.12, R3 0.50, R4 0.17, R5 0.29; T0 0.27, T1 0.13, T2 0.12;
  CMA from P 0.
- **The pre-set convergence criterion (≥ 3 of 6 random restarts within 0.1 s) FAILED (0/6).** Several L-BFGS runs
  ended with ABNORMAL line-search terminations.

**Stage 2 (decided after stage 1, labelled post hoc; `ref_stage2.py`, job 62363857, ≈ 32 min).**
- Runs: CMA-ES continued from u_ref (sigma 0.01) stopped on tolfun after 110k evaluations, +0.0004 s, so stage 1's
  best is a tight local optimum. CMA-ES (60k evaluations each) from the end points of R2, T2, T1.
- Results (gap to the new best, s): R2→CMA **0** (new best), from-ref 0.056, T2→CMA 0.081, T1→CMA 0.083. All three
  60k runs stopped on the evaluation budget, not on convergence.
- **u_ref(A) = 0.0092915** (`drivers/mopta08/ref_A.json`, `x_ref`; on x_ref the hint variables are at the bump
  centre (0.30, 0.70, 0.30) and 48/124 coordinates are on a bound).
- The package u_opt (0.0074309) is **0.095 s** below u_ref. The screening check had found 0.022 s.

**Reading.**
- (1) FD-gradient L-BFGS-B stalls on this U, and a derivative-free polish keeps finding 0.05–0.1 s.
- (2) After CMA polishing, four different basins end within 0.083 s of each other. The best-known value is
  plausibly within ≈ 0.1–0.2 s of the true optimum, but this is not certified.
- (3) This uncertainty is a per-cell constant. It cancels exactly in every paired arm difference (the primary
  and S1 quantities). It affects only absolute regrets, which must be called "relative to the best-known design".
  Against the prereg's 0.5 s effect thresholds and the truss effects of 1–2 s, a 0.1–0.2 s reference
  uncertainty is small.
- (4) Pre-specified handling of better designs found by a method: notes/68 §5 (rescore against the best
  design found by any means; report it; paired tests unchanged).

## 7. Compute used (all m1266 CPU)
- **Debug QOS:** feasibility and benchmarks, 6 jobs; equivalence, 1; smoke, 2. ≈ 0.6 node-hours.
- **Interactive, 1 node each:** screening 62353324 (0.62 h, cancelled after the λ = 0 optimum) and 62357173
  (2.0 h); `mopta_A` 62362290 (0.21 h); reference stage 1 62363397 (0.36 h); stage 2 62363857 (≈ 0.55 h).
- **Total ≈ 4.4 node-hours.** No job used more than 1 node; jobs never ran concurrently except short debug jobs
  beside one interactive job.
- Login node: one 4-call smoke run and one single-call profile of the binary only.
- No deletions outside my own temp/output dirs: `run_tmp/<host>_<pid>`, `v8_mopta08_smoke`, `drivers/mopta08/exectest`.

## 8. Feasibility verdict and the decision for the lead
**Feasible to run:**
- The binary is deterministic, isolated and cheap enough: ≈ 1,100 calls per SD run, ≈ 0.14 s each, 475 calls/s per
  node.
- The 5 arms run (smoke OK, N_O = 0 on the SD arms), and existing problems are byte-for-byte unaffected.
- The outcomes are well spread (no KS floor), with a real mass-vs-constraint trade-off.
- The main block costs ≈ 1.3 node-hours per cell (notes/68 §9).

**Not feasible as frozen:**
- The notes/47 rule's 0.01 s optimum-validation check cannot be met on a non-certifiable black box (cell A
  fails it at 0.022 s; the real gap was ≥ 0.095 s).
- The heavy reference search did not meet its own pre-set convergence criterion. Only the post-hoc stage 2
  shows basins agreeing to within 0.083 s.

**Options:**
- (i) Strict: screen the fallbacks, ≈ 2.3 node-h each. Expected to fail the same check, so MOPTA08 is out.
- (ii) Amend for MOPTA08: regret against u_ref, gap reported, disclosed as decided after seeing cell A's row.
  Then screen cell B, ≈ 2.3 node-h plus ≈ 0.9 node-h for its reference; the main runs need ≈ 2.6 node-h for K = 2.
- (iii) Report the feasibility finding only.

**My recommendation is (ii).** The failing item is optimiser accuracy, not anything related to effect size. Every
substantive criterion passes (matched cost 10.1 s, corner ≥ 5.5 s, centre 11.8 s, sd(U)/s 5.2), and the
paired design makes the reference uncertainty irrelevant to the tests.

Optionally, before launch, extend u_ref with CMA-ES from all 10 stage-1 end points (≈ 1 node-h) and freeze it
then.

---
*(§9–10 appended after the coordinator's decision for option (ii), 2026-12-01.)*

## 10. BtR copy (round-2 `bope_then_refine`, notes/67 B2)
- `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08_btr`, hash **c63ff1826c031624**. It is `cp -a` of
  `v8_mopta08` plus, byte for byte from `code_snapshots/v2_584c521_baselines3`, `methods/baselines{,2,3}.py`,
  `methods/__init__.py`, 4 tests + fixture (the notes/67 file set). `diff -rq` against `v8_mopta08` shows only these
  files. Its `methods/` is identical to `v5_truss_simbase_resid/pmpbo/methods`.
- Debug job 62364951 (`drivers/mopta08/btr_check.sh`, log `slurm_logs/mopta_btrchk.out`):
  - `bope_then_refine` on RE33 Chebyshev, λ 0.821, seed 0, against `suite_baselines2`: **160/160 queries
    identical**, checkpoint regrets identical, counts/u_opt/s equal.
  - `pbo_v3` on TRUSS25 9 11 13, seed 10, against `v5_truss_conf`: 100/100 queries identical.
  - On MOPTA08 cell A, dev seed 0, budget 30: it runs. N_S 265, N_O 6, N_D 24 (its 20/80 split scaled to 30),
    1,122 s, 6.35 GB peak. Not analysed.
