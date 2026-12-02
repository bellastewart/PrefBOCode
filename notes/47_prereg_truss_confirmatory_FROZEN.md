# 47 — FROZEN pre-registration: confirmatory truss test of the simulator arm without outcome comparisons vs preference-only BO (2026-11-30)

**Status: FROZEN.** This is notes/45 with every MUST-FIX and SHOULD-FIX item of notes/46 applied.
- Its sha256 is appended to `notes/47_prereg_truss_confirmatory_FROZEN.sha256` before any screening or method run.
- This file is never edited after that. Any change is an addendum in a new, timestamped file, written before any
  result of this block is opened.
- Screening results and the fixed λ values are recorded in `notes/48_truss_confirmatory_screening.md` by the rule of §3,
  which leaves no choice.

**Why this test exists** (basis: notes/43 finding 4, checked in notes/44)
- In-sample (seeds 0–9, n = 100), `sim_design_composite_v3` (simulator + design comparisons, no outcome comparisons, not
  told S) beat matched `pbo_v3` by +2.66 ± 0.44 s (10/10 seeds) and the best not-told PBO arm per cell by
  +1.47 ± 0.32 (10/10).
- Told-S analogue: `sim_design_composite_v3_knownS` beat `pbo_v3_knownS` by +1.28 ± 0.73 (9/10); fragile (2 of 3
  structures positive; leaving one out drops it to +0.34).
- At n = 20 neither arm was ahead. Nothing survives a correction over what was looked at.
- The hypothesis was formed on seeds 0–9 of these three trusses. Those seeds are never pooled into any confirmatory
  statistic; they may be shown beside the result, labelled "discovery seeds".

## 1. Frozen code (no changes of any kind)

- Snapshot: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_bopeprobs`, package hash **9f44b6cd13255cf5**
  (`pmpbo.util.code_version()`). It is read-only and never written.
- **Working copy** (all screening and runs use it, so caches are written only there):
  `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v5_bopeprobs_truss_conf`, made by `cp -a` of the snapshot.
  Checked before freezing: `diff -r --exclude=data --exclude=__pycache__` against the snapshot is empty, and its
  `code_version()` is 9f44b6cd13255cf5. The same two checks are repeated after screening and recorded in notes/48.
- Every result log must carry `code_version = 9f44b6cd13255cf5`. Any other hash voids that run.
- Environment: `/pscratch/sd/i/istewart/envs/prefbo`. Driver: `/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh`,
  unchanged.
- The frozen code has no other truss load cases (Truss72 is `Truss72D_FourForces` only). The only unused
  configurations reachable through the CLI are different unmeasured members (`--a-coords`) and different g. This test
  uses new members, with g = Chebyshev as in the registered primary cells.

## 2. Arms (exactly these; no others are run or analysed)

| role | arm | told S | outcome comparisons |
| --- | --- | --- | --- |
| **test arm (primary)** | `sim_design_composite_v3` | no | none |
| primary comparator 1 (matched engine) | `pbo_v3` | no | — |
| primary comparator 2 (guard: strongest not-told PBO in-sample) | `pbo_v2_beta1` | no | — |
| test arm, S1 | `sim_design_composite_v3_knownS` | yes | none |
| comparator, S1 | `pbo_v3_knownS` | yes | — |
| **descriptive reference only, never tested** | `ours_v3_knownS` | yes | yes |

- `pbo_v2_beta1` was fixed from seeds 0–9 and is used for all cells; no fresh data selects it.
- Told-S arms take S = `task.cfg.a_coords`; on H cells they are told the new members.
- `ours_v3_knownS` is included now (decision of notes/46 finding 11). Its role is fixed: D = `pbo_v3_knownS` −
  `ours_v3_knownS` and `sim_design_composite_v3_knownS` − `ours_v3_knownS`, reported per cell with medians; no test; no
  claim beyond "replicates / does not replicate the collapse (median D < 0 on ≥ 2 structures)". Its D is reported
  whether or not it collapses again.
- `ours_v3` is not run.

## 3. Cells and screening

**R: replication on fresh seeds** (exactly as Q7/Q8):

| cell | a_coords | λ |
| --- | --- | --- |
| TRUSS25 Chebyshev | 0 1 5 | 0.891 |
| TRUSS72 Chebyshev | 0 4 12 | 0.747 |
| TRUSS120 Chebyshev | 0 1 2 | 3.58 |

**H: new unmeasured-member choices on the same three trusses.** g = Chebyshev; members by a rule fixed in notes/45:
- TRUSS25: first member of BOCoDe groups 3, 4, 5 (`eng_problems._GROUPS`) → **9 11 13**; fallback groups 5, 6, 7 →
  13 17 21.
- TRUSS72: groups 3, 4, 5 → **16 18 22**; fallback groups 5, 6, 7 → 22 30 34.
- TRUSS120 (no grouping): **60 61 62**; fallback 90 91 92.
- A fallback is screened only if the first choice fails, and is used at most once. If it also fails, that structure
  has no H cell; this is recorded in notes/48 and K ≤ 5.

**Screening procedure** (method-free; on a compute node; before any method run, including smoke runs):
- Wrapper `/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_conf/screen_truss_conf.py`, sha256
  `3b5615fc0c55c2416267abf85ca2046298bc8cd1c5d165fcdcd39703d84a6b90`. It lives outside the snapshot and the copy.
- It runs with the working copy as cwd and first on `sys.path`. It does
  `screen_v5.TaskConfig = functools.partial(TaskConfig, held_back=None)` (as `screen_bopeprobs.py` l. 31–32), so every
  measured outcome is kept and the task matches `--held-back none`.
- It then calls `screen_v5.screen_one(P, "chebyshev", "bump", coords, None, None, n=2**14)` for TRUSS25, TRUSS72,
  TRUSS120 in that order, screening a fallback only after a failure. An exception counts as a fail (as in
  `screen_bopeprobs.run_cells`).
- Caches (`pmpbo/data/{optima,refs,task_stats}.json`) are written only in the working copy.
- Every returned row is pasted verbatim (JSON, including `key`, `lam`, `fails`, `code_version`) into notes/48.
- **λ** is the returned `lam` (matched so that ignoring a costs 10 s; r3-rounded to 3 significant digits). It is used
  as that literal (`%g`) in every task line.
- **Pass rule (notes/33 §3):** a cell passes iff λ was matched, `fails` exists, and `fails` ⊆
  {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}. That is, all of: matched cost; best corner ≥ 3 s
  (≥ 4 s when only a bound is available); 2 ≤ sd(U)/s ≤ 30; cached optimum not beaten by more than 0.01 s.
- Nobody looks at λ, corner, centre or sd(U) to choose cells; only the pass rule decides.

**Not included:** target_then_min and grouped cells; any cell chosen after screening numbers are seen, other than by
the fallback rule.

## 4. Seeds, budgets, settings

- **Seeds 10–29 (20 seeds).** No truss run with seed ≥ 10 exists under `prefbo_runs` (notes/46 §A). The simulated
  human uses its usual seeding.
- No smoke runs are done for this block. The driver's automatic warm-up (`pbo_v2_beta1`, seed 0, budget 5, written to
  `warm_<TAG>`) is never analysed. No other run on these cells is allowed before launch.
- Settings as in Q7/Q8: `--held-back none --target-err 0.3 --budget 100 --checkpoint-every 10`, default simulation
  schedule, `--threads 1`.
- Output directory: `/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf`.
- Example line: `--problem TRUSS72 --g chebyshev --a bump --a-coords 16 18 22 --held-back none --lam <λ> --target-err 0.3
  --method sim_design_composite_v3 --seed 10 --budget 100 --checkpoint-every 10 --out
  /pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf`
- Budgets analysed: n = 100 (final) is primary; n = 20 is descriptive only.

## 5. Primary test and success criteria (n = 100)

**Measured quantity.** Regret(c, j, arm) = `final.regret / noise_scale_s` from the log. At n = 20 it is the checkpoint
with `n_human = 20`. Regret is used as logged (a u_opt correction shifts a cell but leaves paired differences unchanged).

**Quantities.**
- Δ1(c, j) = regret(`pbo_v3`) − regret(`sim_design_composite_v3`), in s. Δ2 is the same with `pbo_v2_beta1`.
  Positive means the test arm is better.
- K = 3 R cells + the H cells that passed screening.
- **Structure-weighted per-seed mean:** P1_j = mean over the 3 structures of [mean over that structure's included cells
  of Δ1(c, j)]. Each structure has weight 1/3 whatever its number of cells. P2_j likewise.

**Test.** `scipy.stats.wilcoxon(P, alternative='greater', method='exact', zero_method='wilcox')` (exact one-sided
signed-rank) on P1 and on P2 over the seeds. The primary's p is max(p(P1), p(P2)) (intersection–union guard; no
adjustment within the primary). It is Holm-adjusted together with S1 (§6).

**Success: all five must hold.**
1. P1: Holm-adjusted primary p ≤ 0.05 **and** mean P1 ≥ 0.5 s.
2. P2: Holm-adjusted primary p ≤ 0.05 **and** mean P2 ≥ 0.5 s.
3. The mean Δ1 and the mean Δ2 are both > 0 in at least ⌈2K/3⌉ of the K cells.
4. Over the structures that have an H cell: the R-only pooled mean of Δ2 (restricted to those structures) > 0 **and**
   the H-only pooled mean of Δ2 > 0. If no H cell passed screening (K = 3), criterion 4 is not applicable and a pass
   supports only outcome P-R (§7).
5. For each structure left out in turn, the structure-weighted pooled mean of Δ2 over the remaining structures is > 0.

Also reported: mean with a two-sided 95 % t-interval, and the Hodges–Lehmann estimate with its exact interval.

**Power** (bootstrap from seeds 0–9, notes/46 §B.10; per-cell effects shrunk to a fraction f, spread kept; 1,000
replications; H cells drawn like R cells of the same structure):

| f | implied pooled P2 | P(primary pass) | P(primary + criterion 5) | P(S1 pass) |
| --- | --- | --- | --- | --- |
| 1.00 | ≈ 1.5 s | 1.00 | 1.00 | 0.92 |
| 0.75 | ≈ 1.1 s | 1.00 | 1.00 | 0.76 |
| 0.50 | ≈ 0.75 s | 0.96 | 0.97 | 0.53 |
| 0.33 | ≈ 0.5 s | 0.51 | 0.52 | — |
| 0 | 0 | 0.00 | 0.00 | 0.07 |

So the primary passes reliably if ≥ ½ of the in-sample effect is real and is a coin flip at a true pooled effect of
0.5 s; it is not guaranteed to fail at 0.5 s. S1 is the weak link. Only 10 seeds are resampled (tails
under-represented), and H cells may differ from R. Increasing seeds is not allowed after launch.

## 6. Secondary hypothesis, descriptive analyses, analysis rules

**Two confirmatory hypotheses, Holm at α = 0.05 over {primary, S1}.** Holm: the smaller p is compared with 0.025, the
larger with 0.05 only if the smaller rejects (equivalently, adjusted p_(1) = 2 p_(1), p_(2) = max(2 p_(1), p_(2))).

**S1 (told S).** ΔS(c, j) = regret(`pbo_v3_knownS`) − regret(`sim_design_composite_v3_knownS`); P^S_j formed as in §5.
S1 passes iff all hold:
- (a) the exact one-sided Wilcoxon p for P^S > 0, Holm-adjusted, is ≤ 0.05;
- (b) mean P^S ≥ 0.5 s;
- (c) the structure means of ΔS are > 0 on at least 2 of the 3 structures, and the paper names any structure where it
  is ≤ 0;
- (d) the R-only and H-only means of ΔS are both > 0 (matched by structure as in §5 criterion 4; not applicable if
  K = 3).

S2 and S3 of notes/45 are deleted as tests. R-only and H-only values of P2 are reported descriptively.

**Descriptive (no tests, no claims):**
- per-cell Δ1, Δ2, ΔS: means, medians, win counts; R-only and H-only values;
- leave-one-structure-out values;
- n = 20 values of every quantity (any claim must say "at 100 comparisons");
- regret capped at each cell's cube-centre regret (sensitivity);
- N_O = 0 for every no-OC run, verified from logs;
- Δ of `sim_design_composite_v3` against `pbo_v3_knownS`, and against the per-cell best of {`pbo_v3`, `pbo_v2_beta1`,
  `pbo_v3_knownS`} (best = lowest mean regret on seeds 10–29 in that cell, the notes/29 rule);
- `ours_v3_knownS` as fixed in §2.

**Missing data (complete-case by seed).**
- Seed j enters a test only if every arm used by that test has a valid log (code hash 9f44b6cd13255cf5, budget 100
  reached) in every included cell. Incomplete seeds are dropped. A seed dropped from one test is dropped only from that
  test.
- If more than 2 seeds are dropped from the primary, the primary is "incomplete", which is not a success.
- A test-arm log (`sim_design_composite_v3`, `sim_design_composite_v3_knownS`) with N_O > 0 voids that run (code fault).
  It is treated as missing, not rerun.
- Results are never imputed.

**Stopping and monitoring.**
- No interim analysis. Until all runs end, only log counts and `FAILED:` lines may be read. No result JSON content is
  opened before then.
- No seeds, cells, arms or budget are added or removed after launch, whatever the outcome.
- Reruns are decided only from missing logs and `FAILED:` lines, with the same task line, once. A run still failing is
  missing. A second allocation, if needed, runs only reruns and unfinished runs.
- The analyst is independent of notes/43–47 and of method development. The analysis script is written before the
  results are opened; its sha256 is recorded in the analysis note. It reads JSONs directly (not summarize_v2,
  compact_tables or cost_table) and is run once on the complete set. Any later analysis is labelled exploratory.
- The paper reports every quantity named in §5–6, whatever the outcome.

**Required wording (paper and notes).**
> "fresh seeds (10–29) on the same three trusses, plus three new choices of the unmeasured members per truss (same
> structural model, load case and trade-off g; only the members carrying the unmeasured preference, and λ, change).
> The hypothesis was formed on seeds 0–9 of these trusses. Those seeds are not pooled into the test."

The H cells are described as "new unmeasured-member choices on the same three trusses". Never "held-out problems",
"held-out configurations" without that qualifier, or "generalises to new trusses". Inference is across seeds on these
three trusses only.

## 7. What the paper may say under each outcome (pre-written; copied from notes/46 §C)

"Primary pass" means criteria 1–5 all hold; S1 is as in §6.

**P-pass (primary passes, K ≥ 4).**
> "In a pre-registered test on fresh seeds (n = 20) — on BOCoDe's 25-, 72- and 120-bar trusses, with the unmeasured
> preference on the originally chosen members and on a second, rule-chosen set of members — a simulator +
> design-comparison method that asks no outcome comparisons and is not told which members carry the unmeasured part
> ended ahead of two preference-only BO baselines after 100 comparisons: by X ± SE s against the matched one and
> Y ± SE s against the stronger one, ahead in Z/20 seeds. The pattern was first seen post hoc on seeds 0–9 of the same
> trusses. It holds at 100 comparisons, not at 20."

Optionally followed by "(and, descriptively, of preference-only BO told the unmeasured members)" only if the
descriptive Δ against `pbo_v3_knownS` is positive.

**P-R (primary passes, K = 3: no H cell passed screening).** The same sentence without the second set of members, plus:
> "replicated on fresh seeds; no alternative member choice passed screening."

**Fail (any of criteria 1–5 fails).**
> "An unregistered observation (a simulator arm without outcome comparisons ahead of preference-only BO on the trusses
> at 100 comparisons) did not replicate in a pre-registered test on fresh seeds and new unmeasured-member choices on
> the same trusses: [criterion k failed: values]."

The in-sample result may then appear only as "post hoc, did not replicate".

**Mixed outcomes:**
- **M1 (P1 passes, P2 fails).** "Ahead of the matched preference-only BO but not of the stronger preference-only
  baseline. The matched comparison overstates the advantage." This is a fail for the claim; report it as such.
- **M2 (criteria 1–2 pass; criterion 3, 4 or 5 fails).** "A pooled advantage that does not hold across structures /
  member choices: [which]. Not claimed." The paper may name where it held, labelled descriptive.
- **M3 (primary fails, S1 passes).** "Told the unmeasured members, the no-outcome-comparison variant was ahead of
  preference-only BO told the same members (pre-registered secondary, Holm-adjusted p = …; ≤ 0 on [structure]). The
  not-told variant's in-sample advantage did not replicate." The told-S claim stands alone, with the exception named.
- **M4 (primary passes, S1 fails).** "Without being told the unmeasured members, the variant replicated. Told them, it
  was not reliably ahead of preference-only BO told the same members [values]. The told-S thesis is not supported on
  the trusses." This must appear in the abstract-level summary of the truss block, not only in the appendix.
- **Both pass.** P-pass sentence plus: "and, told the unmeasured members, ahead of preference-only BO told the same
  members by … (Holm-adjusted p …; ≤ 0 on [structure], if any)."
- **Incomplete.** "The confirmatory block is incomplete (k seeds missing); no confirmatory claim is made." The
  in-sample result stays labelled post hoc.

**In every outcome:** "at 100 comparisons" is mandatory; the n = 20 values are shown beside it; no claim covers other
structures, load cases, utilities or budgets; `ours_v3_knownS`'s D is reported.

## 8. Compute and launch layout (Perlmutter CPU, m1266, interactive QOS)

**Runs.** K = 6: 6 cells × 20 seeds × 6 arms = **720 runs** (120 per cell). If an H cell is lost, subtract 120 per
lost cell. ≈ 176 process-hours (notes/46 §A); longest single run ≈ 4,100–4,200 s.

**Task files** in `/global/u2/i/istewart/prefBO/results_v5/tasks_truss_conf/`, generated by
`/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_conf/make_tasks.py` (sha256
`4f5d66645af442ba46efd5123f2e34bd524fb7ce4b3073c03a699aaf298ce0a2`) from the screening rows. Slowest arms first, because
`xargs -P` starts lines in file order:

| file | node | content | lines (K = 6) | NPAR |
| --- | --- | --- | --- | --- |
| `N1_truss120_s10-19.tasks` | 1 | TRUSS120 R + H, seeds 10–19: `ours_v3_knownS`, `sdc_knownS`, `sdc`, then the 3 PBO arms | 120 | 96 |
| `N2_truss120_s20-29.tasks` | 2 | same, seeds 20–29 | 120 | 96 |
| `N3_truss25_72.tasks` | 3 | TRUSS72 simulator arms, TRUSS25 simulator arms, then TRUSS72 and TRUSS25 PBO arms | 480 | 126 |

- One `salloc -A m1266 -C cpu -q interactive -N 3 -t 03:00:00 -J pmpbo_trconf`, one `srun` per node running
  `node_run.sh <working copy> <TAG> <file>` with TAGs `trconf_N1`, `trconf_N2`, `trconf_N3`. Logs in
  `/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/`.
- Memory: Q8 ran TRUSS120 (all simulator arms incl. `ours_v3_knownS`) at NPAR 96 with a step peak of ≈ 89 GB on a
  512 GB node; NPAR 96 is kept.
- No per-run timeout. Anything unfinished at the wall limit is missing and goes to the single rerun allocation (§6).

**Afterwards (operator, before any analysis):** count result logs per cell (120 each) against task lines; read
`slurm_logs/trconf_N*_<jobid>.runs.err` for `FAILED:`. Nothing else.
