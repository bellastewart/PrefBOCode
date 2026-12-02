# 45 — DRAFT pre-registration: confirmatory truss test of a simulator arm without outcome comparisons vs preference-only BO (2026-11-30)

**Status: DRAFT. Not launched. Nothing has been run for it.**
- Before any method run, the user must approve it, the screening in §3 must be done, and its numbers (λ, pass/fail) must
  be entered here.
- After that, this file is frozen. Record its sha256 in the launch log.
- Any later change is an addendum with a timestamp. It must be written before any result of this block is opened.

**Why this test exists**
- notes/43 finding 4 made an unregistered post hoc observation, and notes/44 checked it.
- **In-sample result** (seeds 0–9, n = 100): `sim_design_composite_v3` (simulator + design comparisons, no outcome
  comparisons, not told S) beat:
  - matched `pbo_v3` by **+2.66 ± 0.44** s, 10/10 seeds;
  - the best not-told PBO arm per cell by **+1.47 ± 0.32**, 10/10.
- **Told-S analogue:** `sim_design_composite_v3_knownS` beat `pbo_v3_knownS` by +1.28 ± 0.73 (9/10). This is fragile:
  only 2 of 3 structures are positive, and leaving one out drops it to +0.34.
- **At n = 20** neither arm was ahead.
- **Multiplicity:** nothing survives a correction over what was actually looked at.

This block tests the best-justified arm on **fresh seeds** and on **truss configurations not yet used**.

## 1. Frozen code (no changes of any kind)

**Candidate snapshots** under `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/` (method names read from each
`pmpbo/methods/__init__.py`):

| snapshot | truss task code (`eng_problems.py`) | relevant methods |
| --- | --- | --- |
| **`v5_bopeprobs`** (package hash **9f44b6cd13255cf5**; method code byte-identical to `v5_R3` e450d3c649c72ddc) | **yes** | `sim_design_composite_v3`, `sim_design_composite_v3_knownS`, `pbo_v3`, `pbo_v3_knownS`, `pbo_v2_beta1`, `ours_v3(_knownS)`, `ours_v2_beta1`, `bope`, `oracle`, `pbo_eubo`, v2 ablations |
| `v2_584c521_bopepbo_bopeprobs` (2fad0139626ac525) | yes | v2-era methods + `pbo_restricted_ts`; **no v3 arms** |
| `v5_R3`, `v5_named`, `v6_dev`, `v6_dev_r1`, `v6_dev_r2`, `v3_ca90ac5`, `v2_584c521*` | **no** | cannot run trusses without a code change, so excluded |

**Use `v5_bopeprobs`.**
- Run from a byte-identical working copy, so that the frozen snapshot's `data/` caches are never written:
  `cp -a code_snapshots/v5_bopeprobs code_snapshots/v5_bopeprobs_truss_confirm`.
- Then check `diff -r --exclude=data --exclude=__pycache__` against the original. It must be empty.
- Every result log must carry `code_version = 9f44b6cd13255cf5`. Any other hash voids that run.
- Environment: `/pscratch/sd/i/istewart/envs/prefbo` (lock file in the snapshot).
- Driver: `/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh`, unchanged.

The frozen code has no other truss load cases. Truss72 is `Truss72D_FourForces` only, and adding a load case would be
a code change. The only unused configurations reachable through the CLI are therefore:
- different unmeasured members (`--a-coords`);
- different g. (`priority` was never run on trusses; `target_then_min` only on TRUSS72 and TRUSS120.)

This test uses new members, with g = Chebyshev as in the registered primary cells.

## 2. Arms (exactly these; no others analysed)

| role | arm | told S | outcome comparisons |
| --- | --- | --- | --- |
| **test arm (primary)** | `sim_design_composite_v3` | no | none |
| primary comparator 1 (matched engine) | `pbo_v3` | no | — |
| primary comparator 2 (guard: strongest not-told PBO in-sample) | `pbo_v2_beta1` | no | — |
| secondary test arm | `sim_design_composite_v3_knownS` | yes | none |
| secondary comparator | `pbo_v3_knownS` | yes | — |
| *optional reference, not tested* | `ours_v3_knownS` | yes | yes |

**Why the not-told arm is primary.** In-sample it is the only no-OC arm whose advantage:
- appears on all three structures;
- survives leaving out any one structure (+2.16 or more against the matched arm; +0.60 or more against the best);
- holds against every preference-only comparator.

The told-S arm is kept as a Holm-controlled secondary because it is the one the paper's thesis is about.

**Optional reference.** `ours_v3_knownS` replicates the collapse; it is never tested. Include it only if the user
approves the extra compute (§7).

## 3. Cells

**R: replication on fresh seeds.** Three cells, exactly as in Q7/Q8:

| cell | a_coords | λ |
| --- | --- | --- |
| TRUSS25 Chebyshev | 0 1 5 | 0.891 |
| TRUSS72 Chebyshev | 0 4 12 | 0.747 |
| TRUSS120 Chebyshev | 0 1 2 | 3.58 |

**H: held-out configurations.** Same structure, g = Chebyshev, new unmeasured members, chosen by a rule fixed now:
- TRUSS25 and TRUSS72: the first member of BOCoDe groups 3, 4 and 5 (`eng_problems._GROUPS`):
  - TRUSS25: members **9, 11, 13**;
  - TRUSS72: members **16, 18, 22**.
- TRUSS120 has no grouping: members **60, 61, 62** (⌊d/2⌋ … ⌊d/2⌋+2).
- Fallback if a cell fails screening (used once, in order):
  - TRUSS25: groups 5, 6, 7 → 13, 17, 21;
  - TRUSS72: groups 5, 6, 7 → 22, 30, 34;
  - TRUSS120: members 90, 91, 92.
- If the fallback also fails, that structure has no H cell. Record this here, and K becomes 5 or fewer.

**Screening.** Method-free, login node, before any method run.
- Call the frozen `scripts/screen_v5.screen_one(problem, "chebyshev", "bump", coords, None, n=2**14)` exactly as
  `screen_bopeprobs.run_cells` does, but with the coords above. This needs a ≤ 15-line wrapper kept **outside** the
  snapshot, with `held_back=None`.
- λ is the screening's matched λ (cost of ignoring a = 10 s).
- **Pass rule, as in notes/33 §3:** `fails` ⊆ {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}. That is,
  the following must all hold:
  - matched cost;
  - best corner ≥ 3 s (≥ 4 s when only a bound is available);
  - 2 ≤ sd(U)/s ≤ 30;
  - cached optimum not beaten by more than 0.01 s.
- Fill in, then freeze:

| H cell | a_coords | λ | pass |
| --- | --- | --- | --- |
| TRUSS25 Chebyshev | 9 11 13 | ___ | ___ |
| TRUSS72 Chebyshev | 16 18 22 | ___ | ___ |
| TRUSS120 Chebyshev | 60 61 62 | ___ | ___ |

**Not included:**
- the target_then_min cells and the grouped cells (compute; the grouped 72g cell was the one negative cell in-sample);
- any cell chosen after the screening numbers are seen, other than by the fallback rule.

## 4. Seeds, budgets, settings

- **Seeds 10–29 (20 seeds).** No truss run with a seed ≥ 10 exists in any directory under `prefbo_runs` (checked:
  `v5_bopeprobs_C` and `warm_Q*` hold seeds 0–9 only). The simulated human uses its usual seeding.
- **No pilot runs on these seeds.** A smoke run per new H cell is allowed only with seed 999, budget 6, written to a
  separate directory, and never analysed.
- Settings as in Q7/Q8: `--held-back none --target-err 0.3 --budget 100 --checkpoint-every 10`, default simulation
  schedule, `--threads 1`.
- Output directory: `/pscratch/sd/i/istewart/prefbo_runs/v5_truss_confirm`.
- Example line:
  `--problem TRUSS72 --g chebyshev --a bump --a-coords 16 18 22 --held-back none --lam <λ> --target-err 0.3 --method sim_design_composite_v3 --seed 10 --budget 100 --checkpoint-every 10 --out /pscratch/sd/i/istewart/prefbo_runs/v5_truss_confirm`
- **Budgets analysed:**
  - n = 100 (final) is primary;
  - n = 20 is secondary and descriptive.

## 5. Primary test and success criteria (n = 100)

**Quantities.**
- For cell c and seed j: Δ1(c, j) = regret(`pbo_v3`) − regret(`sim_design_composite_v3`), in s. Δ2 is the same with
  `pbo_v2_beta1`. Positive means the test arm is better.
- K is the number of cells: 3 R cells plus the H cells that passed screening.
- Per seed: P1_j = mean over the K cells of Δ1(c, j), and P2_j likewise.

**Primary test.**
- Exact one-sided Wilcoxon signed-rank test of P1 > 0 over the 20 seeds, by full enumeration. α = 0.05.
- The same test is applied to P2. This is an intersection–union guard, so no α adjustment is needed.

**Success: all four must hold.**
1. P1: p ≤ 0.05 **and** mean ≥ 0.5 s.
2. P2: p ≤ 0.05 **and** mean ≥ 0.5 s. This guards against a weak matched comparator, as `pbo_v3` was on TRUSS25.
3. The mean Δ1 and the mean Δ2 are both > 0 in at least ⌈2K/3⌉ of the K cells.
4. The R-only pooled mean of Δ2 > 0 **and** the H-only pooled mean of Δ2 > 0. That is, there is no sign reversal
   between the replicated and the held-out configurations.

**Refuted** if any of 1–4 fails. The paper must then say:

> "an unregistered observation (simulator arm without outcome comparisons ahead of preference-only BO on the trusses)
> did not replicate in a pre-registered test on fresh seeds and held-out configurations"

and give the numbers.

**Why the threshold is 0.5 s.** In-sample, the effect against the strongest comparator was 1.47. Post hoc selection
inflates effects, so 0.5 s is a conservative "practically meaningful" bar, the same one notes/33 uses. With 20 seeds,
the in-sample SE (0.32 at 10 seeds) scales to about 0.23. So if the true effect is 1 s, the test has high power. If it
is ≤ 0.5 s, it should fail.

## 6. Secondary analyses (Holm over S1–S3 only; everything else descriptive)

- **S1 (told S):** pooled Δ = regret(`pbo_v3_knownS`) − regret(`sim_design_composite_v3_knownS`) over the K cells,
  one-sided Wilcoxon. Prediction: ≥ 0.5 s. This is the claim the paper's thesis needs. In-sample it was fragile.
- **S2:** the primary P2 on R cells only.
- **S3:** the primary P2 on H cells only.

**Descriptive (no tests, no claims):**
- per-cell Δ1 and Δ2, medians, win counts;
- leave-one-structure-out;
- n = 20 values of every quantity (in-sample, there was no advantage at n = 20; any claim must say "at 100
  comparisons");
- a sensitivity analysis with regret capped at each cell's cube-centre regret;
- N_O = 0 for every no-OC run (verified from logs);
- if run, `ours_v3_knownS` against `pbo_v3_knownS` (whether the collapse replicates).

**Analysis rules.**
- The analyst is independent of notes/43–45 and of method development. The analysis script is written before the
  results are opened, and its sha256 is recorded in the analysis note.
- Read JSONs directly. Do not use summarize_v2, compact_tables or cost_table.
- **No exclusions.** A run that fails is rerun once with the same line. If it still fails, it is missing.
- If more than 2 seeds are missing in any cell, the primary is reported as "incomplete", which is **not** a success.
- Regret is used as logged. A u_opt correction (the notes/30 rule) shifts the cell but leaves paired differences
  unchanged.

**What a pass supports, and nothing wider:**

> "On BOCoDe's 25-, 72- and 120-bar trusses with an unmeasured preference on three member areas and a Chebyshev
> trade-off, a simulator + design-comparison method without outcome comparisons (not told which variables carry the
> unmeasured part) ends ahead of preference-only BO after 100 comparisons, on fresh seeds and on held-out member
> choices."

It does not support any claim told S unless S1 passes, any claim at 20 comparisons, or any claim for other structures,
load cases or utilities.

## 7. Compute estimate (Perlmutter CPU, m1266; CPU interactive QOS first; whole packed nodes, no arrays)

**Runs.**
- K = 6 cells × 20 seeds × 5 arms = **600 runs**.
- With the optional `ours_v3_knownS`: +120 runs, 720 in total.

**Process-time.** Per run, from the mean `wall_s` of the in-sample logs:

| | TRUSS25 | TRUSS72 | TRUSS120 |
| --- | --- | --- | --- |
| `sdc` | 257 s | 1,172 s | 3,623 s |
| `sdc_knownS` | 246 s | 1,045 s | 3,742 s |
| the three PBO arms | 18–45 s | 21–54 s | 29–71 s |
| `ours_v3_knownS` | 251 s | 1,474 s | 3,674 s |

The longest single run is about 4,200 s.

- Per seed and per set of 3 cells: about 10,400 s.
- Total: 2 sets × 20 seeds × 10.4 ks ≈ **116 process-hours**.
- With `ours_v3_knownS`: ≈ 170 process-hours.

**Packing.** About 126 runs per node, but NPAR = 96 for TRUSS120 because of memory (2.2 GB or more per run, as in Q8).

| node | content | estimated wall |
| --- | --- | --- |
| 1 | the 200 TRUSS120 runs (80 simulator runs in one wave) | ≈ 1.2–1.4 h |
| 2 | the 400 TRUSS25 + TRUSS72 runs | ≈ 0.5–0.7 h (tail set by the TRUSS72 simulator runs, ≤ 1,500 s) |

The cache warm-up for the H cells adds a few minutes per node.
- **Estimate: ≈ 2 node-hours. Cap: 3 node-hours** (1.5× margin).
- Without the optional reference, a single interactive node of about 2 h also works: 600 runs at NPAR 96 come to about
  1.2 h of process-time per slot, plus the tail.
- With `ours_v3_knownS`: ≈ 3 node-hours, cap 4.5.

Screening of the H cells is method-free and runs on the login node: a few process-minutes each (notes/33 §3), at most
about 30 minutes in total.

**Afterwards.**
- Count the logs per cell: 100 per cell, or 120 with the reference.
- Read `slurm_logs/*_<jobid>.runs.err` for `FAILED:`.
- Check that `code_version` is 9f44b6cd13255cf5 in every log.
