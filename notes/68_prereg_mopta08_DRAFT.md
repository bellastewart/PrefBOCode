# 68 — DRAFT pre-registration: MOPTA08 (d = 124) test of the simulator arm without outcome comparisons, not told and told the hint (2026-12-01)

**Status: DRAFT (revision 2, amendment (ii) applied) for adversarial review. Not frozen. No method run on seeds 10–29 of any MOPTA08 cell exists.**
Only dev seed 0 smoke runs (notes/68a §5) have been made; they are never analysed. Basis: notes/65 change #3.
Construction, feasibility and the reference optimum: notes/68a.

## 0. Amendment of the screening/regret rule for MOPTA08 only (coordinator decision, 2026-12-01; decided AFTER cell A's screening row was seen)
**What changes.** For MOPTA08 only, the notes/47 §3 check "cached optimum not beaten by more than 0.01 s" is no
longer a pass criterion. It is reported, not used. Regret is measured against the best-known value u_ref (§5)
instead of the package optimiser's u_opt. Every other check and the λ rule are unchanged.

**Disclosure (required wording in notes and paper).**
- The amendment was decided after cell A's screening row was seen. Under the frozen rule, cell A (variables
  0 1 2, λ = 1.31) failed only this check: the independent 8-start polish beat the cached optimum by 0.022 s,
  against a 0.01 s tolerance. Its substantive checks all passed: matched cost 10.1 s, best-corner bound 5.5 s,
  centre 11.8 s, sd(U)/s 5.2.
- The reason is optimiser accuracy, not effect size. MOPTA08 is a black-box binary with no gradient or
  certificate, and its optimum cannot be validated to 0.01 s at d = 124 (notes/33 §2.2; notes/68a §6).
- u_ref's uncertainty is a constant per cell, so it cancels exactly in every paired arm difference used by the
  tests.
- The pre-set convergence test of the reference search failed: 0 of 6 independent random L-BFGS-B restarts
  ended within 0.1 s of u_ref; their gaps were 0.12–1.15 s.
- A second CMA-ES stage was added after that failure (post hoc). It moved u_ref by +0.056 s, and four basins
  then ended within 0.083 s of each other.
- The package u_opt is 0.095 s below u_ref(A).
- Cell B and its fallback are screened under the amended rule, applied mechanically
  (`MOPTA_AMENDED=1` in `drivers/mopta08/screen_mopta08.py`; pass iff λ was matched and
  `fails` ⊆ {near-maximiser caveat, cube-centre check, cached-optimum check}).

**Why this test exists.** On the trusses (notes/47–49), the simulator + design-comparison arm, not told the hint,
was ahead of preference-only BO. Told the hint, its advantage was fragile. The referee (notes/65 #3) asks for a
second natural high-dimensional engineering problem, pre-registered, with and without the hint. MOPTA08 is
BOCoDe's vehicle design problem (124 variables, 68 constraints). Its outcomes are a black-box binary. Unlike the
trusses, its constraints are genuinely nonlinear (notes/68a §1). No result of any method on MOPTA08 has been seen.
The hypotheses are therefore transfers from the trusses, not post hoc.

## 1. Frozen code
- Working copy `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08`, made by `cp -a` of
  `code_snapshots/v5_bopeprobs` (9f44b6cd13255cf5).
- Differences from the snapshot (verified by `diff -r --exclude=data --exclude=__pycache__`):
  - two new files, `pmpbo/mopta08_bin.py` and `pmpbo/mopta08_problem.py`;
  - nine lines appended to `pmpbo/eng_problems.py`, which register `ENG["MOPTA08"]` lazily;
  - `methods/`, `task.py`, `scoring.py`, `hidden.py`, `human.py`, `run.py` and `problems.py` are byte-identical.
  The package hash is **4f5e74095dde2415** (smoke runs and screening row; re-verified at freezing). Every log must carry it; any other hash voids the run.
- Existing problems are unaffected: the TRUSS25 equivalence check in notes/68a §5 gives identical queries and
  checkpoints in both copies.
- **BtR copy** `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08_btr` (hash **c63ff1826c031624**).
  - Made by `cp -a` of `v8_mopta08` plus, byte for byte from `code_snapshots/v2_584c521_baselines3`:
    `methods/baselines{,2,3}.py`, `methods/__init__.py`, and 4 test files + fixture. These are exactly the files
    notes/67 copied; `methods/` is byte-identical to `v5_truss_simbase_resid`'s.
  - Checks (notes/68a §10): `bope_then_refine` reproduces its frozen RE33 log (`suite_baselines2`); `pbo_v3`
    reproduces TRUSS25 seed 10 of `v5_truss_conf`; BtR runs on MOPTA08 (dev seed 0, budget 30).
  - Before launch, the copy's `pmpbo/data` caches are synced from `v8_mopta08`. Task key, u_opt, u_ref and s per
    cell must be bit-identical in both copies; data sha256 is recorded before and after the runs.
  - BtR logs must carry c63ff1826c031624; all other arms 4f5e74095dde2415.
- Binary: sha256 `2ad78a25…6ffb5`, checked before the first call of every process (notes/68a §0).
- Environment `/pscratch/sd/i/istewart/envs/prefbo`. Driver `drivers/node_run.sh`, unchanged, launched under
  `PMPBO_MOPTA_WORKERS=1` (sequential binary calls inside each run).

## 2. Task (fixed in notes/68a §2–3 before screening)
- h = (−mass, −KS₅₀(c), −Σ τ softplus(c/τ)), with τ = 0.05 and m = 3, normalised by the package's percentile rule.
- g = Chebyshev. a = bump on 3 variables. Noise scale s by the 0.3 rule (error 30 % among top-10 % pairs).
  `--held-back none --target-err 0.3`.
- Cells (each enters only if it passes the amended rule of §0, notes/68a §4 and §9):

| cell | a_coords (hint set S) | λ (from screening) | passed |
| --- | --- | --- | --- |
| A | 0 1 2 | **1.31** | passes under the amended rule (§0); failed the frozen rule's 0.01 s optimum check only |
| B | 60 61 62 (fallback 90 91 92) | ⟨from screening, notes/68a §9⟩ | ⟨⟩ |

K = number of passing cells (0, 1 or 2). If K = 0, the study is not run and the paper says so (§7).

## 3. Arms (exactly these)
| role | arm | told S | outcome comparisons |
| --- | --- | --- | --- |
| **test arm (primary)** | `sim_design_composite_v3` (PM-PBO-SD) | no | none |
| primary comparator 1 (matched engine) | `pbo_v3` | no | — |
| primary comparator 2 (stronger not-told PBO, fixed on the truss seeds 0–9) | `pbo_v2_beta1` | no | — |
| test arm, S1 | `sim_design_composite_v3_knownS` | yes | none |
| comparator, S1 | `pbo_v3_knownS` | yes | — |
| comparator, S3 | `bope_then_refine` (round 2, as in notes/67 B2: BOPE with 20 outcome comparisons → ĝ frozen → proxy + residual, 80 design comparisons) | no | 20 |

- Told-S arms take S = `task.cfg.a_coords`.
- `bope_then_refine` was the best non-oracle method on the trusses: it was ahead of PM-PBO-SD by 1.10 ± 0.23 s,
  Holm p = 3.9e-4 (notes/71 H2, notes/72). It runs from its own copy (§1). Its 20 outcome comparisons are part
  of its budget of 100, as frozen in notes/67.
- Not included: `residual_two_phase_lin` and the Theiner arms. On the trusses SD was clearly ahead of them
  (notes/71 H1, H3), so they would add compute without a question the paper needs answered here.

## 4. Seeds, budgets, settings
- **Seeds 10–29 (20).** Seed 0 is the dev seed (smoke only); seeds 1–9 are unused and never run.
- `--held-back none --target-err 0.3 --budget 100 --checkpoint-every 10`, default simulation schedule (2(d+1) = 250
  initial simulations, then one per 2 comparisons: ≈ 300), `--threads 1`.
- Example line: `--problem MOPTA08 --g chebyshev --a bump --a-coords 0 1 2 --held-back none --lam <λ_A> --target-err 0.3
  --method sim_design_composite_v3 --seed 10 --budget 100 --checkpoint-every 10 --out /pscratch/sd/i/istewart/prefbo_runs/v8_mopta08`
- Budgets analysed: **n = 100 is primary**; n = 20 is the pre-registered secondary budget. The n = 20 values are
  tested (§6, S2) but never pooled into the primary.

## 5. Regret and the reference optimum (MOPTA08's optimum cannot be certified)
- **Reference.** u_ref(c) is the best-known U of cell c from method-free search (notes/68a §6):
  - L-BFGS-B with FD gradients from the package point, 6 random starts and 3 Sobol-best starts;
  - then CMA-ES polishes.
  - **Cell A: u_ref = 0.0092915.** It is 0.095 s above the package u_opt. After CMA, four basins agree within
    0.083 s, but the pre-set criterion (≥ 3 of 6 raw L-BFGS random restarts within 0.1 s) failed, so u_ref is not
    certified.
  - u_ref is frozen **before launch**, optionally after the extra CMA-ES pass of notes/68a §8, and recorded in
    notes/68a. Its convergence status is reported beside every result.
- **Regret.** Regret(c, j, arm) = (u_ref(c) − U_rec) / s, with U_rec = `final.U_rec` (n = 100), or `U_rec` of the
  checkpoint with `n_human = 20`. The logged `final.regret` uses the package u_opt. The two differ by a
  per-cell constant, which cancels in every paired difference below.
- **A method finds a better design.** This applies if any recommendation, of any arm, seed or budget (20 or 100)
  in this block, has U_rec > u_ref(c). The rule is fixed now:
  - u_best(c) = max(u_ref(c), all such U_rec in cell c).
  - **All arms are rescored against u_best(c), and both versions are reported** (against u_ref and against u_best),
    with the arm/seed that found it and the margin in s.
  - The tests use the u_best version. Paired differences, and so p-values and criteria, are identical under both
    by construction; only absolute regrets and descriptive ratios move.
  - No rerun; no change of λ, s or cells.
- **Wording.** Regret on MOPTA08 is always called "regret relative to the best-known design". Never "regret to
  the optimum".

## 6. Hypotheses, tests, criteria
Δ1(c, j) = regret(`pbo_v3`) − regret(`sim_design_composite_v3`); Δ2 is the same with `pbo_v2_beta1`.
ΔS(c, j) = regret(`pbo_v3_knownS`) − regret(`sim_design_composite_v3_knownS`); ΔB(c, j) = regret(`bope_then_refine`) −
regret(`sim_design_composite_v3`). All in s; positive = the SD arm is better.
Per-seed pooled quantity P_j = mean over the K included cells (single structure, equal cell weights).

**Primary (not told S, n = 100).**
- Test: exact one-sided Wilcoxon signed-rank (`scipy.stats.wilcoxon(P, alternative='greater', method='exact',
  zero_method='wilcox')`) on P1 and on P2. Primary p = max(p(P1), p(P2)), an intersection–union guard.
- Pass iff all of:
  1. Holm-adjusted primary p ≤ 0.05;
  2. mean P1 ≥ 0.5 s **and** mean P2 ≥ 0.5 s;
  3. mean Δ1 > 0 and mean Δ2 > 0 in every included cell.

**Secondary S1 (told S, n = 100).** Exact one-sided Wilcoxon on P^S. Pass iff all of:
- Holm-adjusted p ≤ 0.05;
- mean P^S ≥ 0.5 s;
- mean ΔS > 0 in every included cell.

**Secondary S3 (vs BtR, not told S, n = 100; two-sided, as notes/67 H2).** Exact two-sided Wilcoxon on P^B. It is
classified with the notes/67 margin of 0.5 s:
- **"SD better":** Holm p ≤ 0.05 with mean P^B ≥ +0.5 s, and mean ΔB > 0 in every included cell.
- **"SD worse":** Holm p ≤ 0.05 with mean P^B ≤ −0.5 s, and mean ΔB < 0 in every included cell.
- **"not distinguishable":** anything else. The 90 % HL interval is reported, and "equivalent within ±0.5 s" may
  be said only if that interval lies inside (−0.5, +0.5).
- Expectation from the trusses (notes/71 H2): "SD worse" (≈ −1.1 s). This is stated as the transfer prediction.
  It is not a hypothesis of SD's superiority.

**Holm** at α = 0.05 over the three confirmatory tests {primary, S1, S3}: sort the p values p₍₁₎ ≤ p₍₂₎ ≤ p₍₃₎;
the adjusted values are 3p₍₁₎, max(3p₍₁₎, 2p₍₂₎) and max(…, p₍₃₎).

**Secondary S2 (n = 20, descriptive test, outside the Holm family).** The same primary statistic at n = 20, reported
with its unadjusted p. No claim rests on it alone.

**Descriptive (no tests):**
- per-cell means, medians, win counts, 95 % t-intervals and Hodges–Lehmann estimates of Δ1, Δ2, ΔS;
- BtR at n = 20: it has used only its 20 outcome comparisons there, so this is the BOPE-only stage. Descriptive.
- BtR's ĝ quality, from its log diagnostics;
- told vs not told SD (`sim_design_composite_v3_knownS` − `sim_design_composite_v3`), which is the notes/65 S2
  question on a second problem;
- Δ of SD against `pbo_v3_knownS`;
- regret split (`regret_gh`, `regret_a`);
- regret capped at each cell's cube-centre regret;
- N_O = 0 verified for every no-OC run;
- the constraint status of each arm's final design (max cᵢ, number violated, mass), from one extra binary call
  per recommendation after the analysis;
- u_ref's convergence status.

**Power.** Not estimated from MOPTA08 data, since no method has run on it. For orientation only, the closest
truss analogue is TRUSS120 (d = 120) in notes/49:
- Δ2 was +1.70 ± 0.83 (R cell) and +1.24 ± 0.56 (H cell), with per-seed SD ≈ 2.5–3.7 s.
- With K = 2 cells and a true pooled Δ2 ≈ 1.5 s, a normal approximation gives t ≈ 2.7 at n = 20, so the primary
  would likely pass.
- At half that effect (≈ 0.75 s), t ≈ 1.3: a fail is more likely than a pass.
- S1 was the weak link on the trusses (one cliff-type collapse decided it) and may fail here for the same reason.

Twenty seeds were chosen to match the truss block, not by power analysis. The lead may want more.

## 7. Missing data, stopping, analysis rules (as notes/47 §6)
- Complete-case by seed: seed j enters a test only if every arm of that test has a valid log in every included
  cell. A valid log has the hash of its copy (BtR c63ff1826c031624, all others 4f5e74095dde2415) and budget 100
  reached. The SD arms must have N_O = 0 and BtR exactly N_O = 20 and N_D = 80. Any other count is a code fault and
  counts as missing.
- S3 uses complete cases over {SD, BtR} only. A seed dropped from one test is dropped only from that test.
- More than 2 seeds dropped from the primary → "incomplete", which is not a success. Never imputed.
- A run that fails because of the binary (non-zero exit, malformed output, checksum) is rerun once with the same
  line; a second failure is missing.
- No interim analysis. Until all runs end, only log counts and `FAILED:` lines are read. No seed, cell, arm or
  budget changes after launch.
- The analyst is independent of the method's development. The analysis script is written and hashed before the
  results are opened, reads the JSONs directly and is run once. Anything later is exploratory.

## 8. Pre-written claim sentences
"Primary pass" means criteria 1–3 all hold. Every sentence carries "at 100 comparisons", "relative to the
best-known design", the n = 20 values beside it, and u_ref's convergence status.

- **Primary pass, S1 pass.** "On MOPTA08, a 124-variable vehicle design problem with a black-box simulator, a
  simulator + design-comparison method that asks no outcome comparisons was ahead of two preference-only BO
  baselines in a pre-registered test (20 fresh seeds, K cells): by X ± SE s against the matched one and Y ± SE s
  against the stronger one (Holm-adjusted p = …). Told which variables carry the unmeasured preference, it was
  ahead of preference-only BO told the same by Z ± SE s (Holm-adjusted p = …). Regret is relative to the best-known
  design."
- **Primary pass, S1 fail.** "… was ahead of preference-only BO without being told the hint (X, Y; p = …). Told the
  hint, it was not reliably ahead of preference-only BO told the same (Z ± SE s, p = …). As on the trusses, the hint
  is not where the advantage comes from." This sentence must appear in the abstract-level summary.
- **Primary fail, S1 pass.** "Not told the hint, the no-outcome-comparison method was not reliably ahead of
  preference-only BO on MOPTA08 [failed criterion: values]. Told the hint, it was ahead of preference-only BO told
  the same (Z ± SE s, Holm-adjusted p = …)." The told-S claim stands alone, with the truss caveat that told-S was
  fragile there.
- **Both fail.** "On MOPTA08 the simulator arm was not reliably ahead of preference-only BO, told or not told the
  hint [values]." Consequence fixed now (notes/65 #3, "experiments drive theory"): the told-𝒥 thesis is retired.
  The paper is reframed around {S, D} on the trusses, with an accurate-ĥ precondition for the hint's benefit,
  and MOPTA08 is reported as a negative result.
- **M1 (P1 passes, P2 fails).** "Ahead of the matched preference-only BO but not of the stronger one; the matched
  comparison overstates the advantage." This counts as a fail.
- **M2 (pooled criteria pass, cell criterion 3 fails; K = 2).** "A pooled advantage that does not hold in both hint
  sets: [which]. Not claimed."
- **Better design found by a method (§5).** Add: "One arm found a design better than our reference search by X s;
  regrets are relative to the best design found by any means."
- **u_ref not converged.** Add: "Independent restarts of the reference search disagreed by up to X s, so absolute
  regrets are upper bounds; the paired differences are unaffected."
- **S3 (vs BtR), every outcome is reported in the paper:**
  - *SD worse* (the transfer prediction): "As on the trusses, a two-stage method that spends 20 of its 100
    comparisons on outcome comparisons (BOPE, then a design-space residual) was ahead of the
    no-outcome-comparison method on MOPTA08, by X ± SE s (Holm p = …)." The paper then must not call
    PM-PBO-SD the best method on MOPTA08.
  - *SD better*: "On MOPTA08, unlike the trusses, the no-outcome-comparison method was ahead of BOPE-then-refine,
    by X ± SE s (Holm p = …)." Both problems are named, with opposite signs.
  - *Not distinguishable*: "On MOPTA08 the two were not distinguishable (X ± SE s; 90 % HL [..]); on the trusses
    BOPE-then-refine was ahead." Add "equivalent within ±0.5 s" only under the S3 rule above.
- **K = 1.** As above, with "for one rule-chosen hint set (the second failed screening)".
- **K = 0.** "Neither rule-chosen hint set on MOPTA08 passed our method-free screening [reasons]; no test was run."
- **Incomplete.** "The MOPTA08 block is incomplete (k seeds missing); no confirmatory claim is made."

In every outcome: no claim covers other problems, outcome definitions, utilities or budgets. "Second natural
high-dimensional engineering problem" may be said; "generalises to engineering problems" may not.

## 9. Compute and launch layout
**Runs.** 6 arms × 20 seeds per cell: 120 runs for K = 1, 240 for K = 2.

**Per-run cost** (seed-0 smoke at budget 20–30, scaled by TRUSS120's ratio of total time to n = 20 time, ≈ 5.4):

| arm | wall per run | memory | copy |
| --- | --- | --- | --- |
| SD arms (2) | ≈ 3,200–3,800 s | 2.5 GB | v8_mopta08 |
| PBO arms (3) | ≈ 150–300 s | 0.5 GB | v8_mopta08 |
| `bope_then_refine` | ≈ 4,000–5,500 s (smoke: 1,122 s at budget 30; TRUSS120: 37 min at 100) | ≈ 8 GB (6.4 GB at budget 30) | v8_mopta08_btr |

- **K = 2:** ≈ 86 process-hours (SD, PBO) + ≈ 40 × 1.3 h ≈ 52 process-hours for BtR.
- The binary is not the bottleneck: ≤ 0.3 M calls per block, against a node ceiling of ≈ 475 calls/s.

**Layout** (interactive QOS, at most 2 jobs at once, `PMPBO_MOPTA_WORKERS=1`):
- **Node 1:** `v8_mopta08`, both cells, 200 lines, SD first, `NPAR 126`. Wall ≈ 1.5–2 h (two partial waves).
- **Node 2:** `v8_mopta08_btr`, 40 BtR lines, `NPAR 40` (memory ≤ 320 GB at 8 GB each). Wall ≈ one BtR run.
- Request: `salloc -A m1266 -C cpu -q interactive -N 2 -t 03:00:00`. **≈ 3–4 node-hours.**
- Before launch: clean `untrusted_binaries/run_tmp/` only of dirs of finished jobs, then record the data-cache
  sha256 of both copies.

**Already spent on construction** (notes/68a §7, §9–10): ≈ 4.4 node-hours before cell B, + ⟨cell B⟩.
