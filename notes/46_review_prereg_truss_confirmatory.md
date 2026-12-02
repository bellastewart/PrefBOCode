# 46 — Adversarial review of the DRAFT pre-registration notes/45 (truss confirmatory test of the no-OC simulator arm) (2026-11-30)

Reviewer: independent methodologist. I did not write notes/43–45. Nothing was launched, no code or result was changed,
nobody was contacted. Compute: about 2 login-node CPU-minutes (hash check, log listing, reading in-sample JSONs, a
bootstrap power simulation from `analysis/posthoc_truss/runs_posthoc.csv`; script kept in my scratchpad, not in the
project).

**Verdict: GO after the MUST-FIX items (3, 4, 6, 9) are written into notes/45.** The design is sound: an
intersection–union guard over two comparators fixed in advance, fresh seeds, a mechanical rule for new members, a
method-free λ step, and a "no wider claim" clause. The gaps are in plumbing (screening mechanics, missing data), in the
secondary family, and in how the paper may word "held-out".

---

## A. What I verified

| check | result |
| --- | --- |
| Snapshot hash | `pmpbo.util.code_version()` (sha256 over `pmpbo/**/*.py` except tests/`__pycache__`, sorted paths; the method used for every earlier log) run inside `code_snapshots/v5_bopeprobs` returns **9f44b6cd13255cf5**. Matches. |
| Named arms | `sim_design_composite_v3`, `sim_design_composite_v3_knownS`, `pbo_v3`, `pbo_v3_knownS`, `pbo_v2_beta1`, `ours_v3_knownS` all present in `pmpbo/methods/__init__.py` REGISTRY. |
| Told-S arms on H cells | `v2.py:147` takes S = `task.cfg.a_coords`. On H cells the told-S arms are told the **new** members, as intended. |
| Seeds ≥ 10 unused | Every `TRUSS*.json` under `prefbo_runs` (outside `code_snapshots`) has seed 0–9: 630 in `v5_bopeprobs_C`, plus 14 warm runs (seed 0, budget 5) in `warm_Q8/Q9/Qa`. None ≥ 10. The truss-diagnosis scripts (notes/40–41) only replay seed 0–9 logs. |
| H members unused | No `optima.json` entry in `v5_bopeprobs` or `v2_584c521_bopepbo_bopeprobs` has `a_coords` other than (0,1,5), (0,4,12), (0,1,2). No note other than 45 names members 9/11/13, 16/18/22 or 60/61/62. So the H cells have never been screened or run. |
| Member rule | `_GROUPS`: TRUSS25 groups 3/4/5 start at 9/11/13; TRUSS72 at 16/18/22; fallback groups 5/6/7 at 13/17/21 and 22/30/34. Correct. (Fallback shares one member, 13 or 22, with the first choice; that is acceptable, since TRUSS25 has only 8 groups.) |
| Screening is deterministic | `starts_for` uses fixed Sobol seeds 11/12; bisection is fixed (11 steps on [0.05, 20]); λ is rounded by `r3` (3 significant digits). Re-running gives the same λ. |
| Wall times quoted in §7 | Reproduced from `timing.total` of the in-sample logs: sdc 257 / 1,172 / 3,623 s mean (max 379 / 1,487 / 4,098); sdc_knownS 246 / 1,045 / 3,742; ours_v3_knownS 251 / 1,474 / 3,674 (max 4,134); PBO arms 18–71 s. Totals 116 / 176 process-hours check out. |

---

## B. Findings

### 1. OK — arms, comparators, budgets, seeds, α, sidedness and unit are fixed in advance
- The test arm, both primary comparators, n = 100 (primary) / n = 20 (descriptive), seeds 10–29, α = 0.05,
  one-sided exact Wilcoxon, and seed as the unit are all fixed.
- **"Best PBO" is defined without peeking.** `pbo_v2_beta1` was chosen from seeds 0–9, and the choice favours the
  comparator (it was the strongest not-told PBO on 2 of 3 structures in-sample). It is fixed for all cells, so no
  fresh data selects it.
- The intersection–union logic is correct: success needs both one-sided tests to reject, so no α adjustment is needed
  *within* the primary.
- One-sided is justified, because the direction was predicted before the data. The paper should still show two-sided
  intervals (finding 13).

### 2. OK, with one disclosure — freshness of seeds and members
Verified in section A. One addition to §4 of notes/45: `node_run.sh` runs a warm-up step automatically before the
block. That step writes `pbo_v2_beta1`, seed 0, budget 5 runs of every distinct task to `prefbo_runs/warm_<TAG>`. These
runs fill the caches, are never analysed, and do not use seeds 10–29.

**Replacement text, end of §4:**
> "The driver's automatic warm-up (`pbo_v2_beta1`, seed 0, budget 5, written to `warm_<TAG>`) and the seed-999 smoke runs
> are never analysed. No other run on these cells is allowed before launch."

### 3. MUST-FIX — the screening wrapper as written would screen the wrong task and write to the frozen snapshot
- **`held_back`.** `screen_one` has no `held_back` argument. It builds tasks through `screen_v5.TaskConfig`, whose
  default is `held_back = -1`, which drops the last outcome. `screen_bopeprobs.py` lines 31–32 handle this by patching
  the constructor. A wrapper that merely "passes `held_back=None`" will either fail or screen a two-outcome task. Its λ
  and cache key would then not match the runs (`--held-back none`).
- **Location of the caches.** `get_optimum` and `get_refs` write `pmpbo/data/{optima,refs,task_stats}.json` in
  whichever package is imported. If the wrapper imports the original snapshot, it writes there (against §1's "never
  written"). The runs, which work in the copy, would then recompute u_opt themselves: up to 120 concurrent d = 120
  optimisations before the lock.
- **λ literal.** The cache key formats λ with `%g`. The task lines must use exactly the r3-rounded value that
  `screen_one` returns, as Q7/Q8 did (0.891, 0.747, 3.58).

**Replacement text for the "Screening" bullet in §3:**
> "Screening: make the working copy first (§1). Then, with that copy's root first on `sys.path` and as the cwd, run a
> wrapper (≤ 20 lines, outside the copy, sha256 recorded here) that does exactly:
> `import functools, screen_v5; from pmpbo.task import TaskConfig;`
> `screen_v5.TaskConfig = functools.partial(TaskConfig, held_back=None)` (as `screen_bopeprobs.py` l. 31–32), then
> calls `screen_v5.screen_one(P, "chebyshev", "bump", coords, None, None, n=2**14)` for each H cell in the order
> TRUSS25, TRUSS72, TRUSS120. A fallback is screened only if the first choice fails.
> - Paste every returned row verbatim (JSON, including `key`, `lam`, `fails`, `code_version`) below.
> - λ is the returned `lam` (3 significant digits). It is used as that literal in every task line.
> - A cell passes iff `fails` ⊆ {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}.
> - After screening, `diff -r --exclude=data --exclude=__pycache__` between the copy and the snapshot must still be
>   empty, and the copy's `code_version()` must still be 9f44b6cd13255cf5.
> - Screening is done and entered before any method run, including the smoke runs. Nobody looks at λ, corner, centre
>   or sd(U) to choose cells; only the pass rule decides."

### 4. MUST-FIX — missing data and the per-seed mean are undefined
- §6 says a failed run "is missing", and that more than 2 missing seeds in a cell makes the primary "incomplete".
- But it does not say how P_j is formed when one cell or arm of seed j is missing. Averaging over the available cells
  would change the weights from seed to seed. That is a fork.

**Replacement text (§6, analysis rules):**
> "Complete-case by seed. Seed j enters a test only if every arm used by that test has a valid log (code hash
> 9f44b6cd13255cf5, budget 100 reached) in every included cell. A seed dropped from one test is dropped only from that
> test.
> - If more than 2 seeds are dropped from the primary, the primary is 'incomplete', which is not a success.
> - A test-arm log with N_O > 0 voids that run (code fault). It is treated as missing, not rerun.
> - Results are never imputed."

### 5. SHOULD-FIX — weighting of cells, and the case where an H cell is lost
- With K = 6, each structure gets weight 2/6. If one H cell fails screening, that structure drops to 1/5 and the
  others rise.
- The in-sample effect is concentrated on TRUSS120 (+3.19 against `pbo_v2_beta1`, against +0.24 on TRUSS25). So
  losing a TRUSS25 or TRUSS72 H cell would shift weight towards TRUSS120 and make the test easier.
- Criterion 4 (R-only vs H-only) is also confounded by structure when only some structures have an H cell.
- It is undefined when K = 3.

**Replacement text (§5):**
> "P_j = mean over the structures of [mean over that structure's included cells of Δ(c, j)]. Each structure has weight
> 1/3 whatever its number of cells.
> - Criterion 4 compares R and H only over structures that have an H cell: the R mean is restricted to those
>   structures.
> - If no H cell passes screening (K = 3), criterion 4 is not applicable. A pass then supports only the replication
>   sentence (§C, outcome P-R), without 'held-out member choices'."

### 6. MUST-FIX — the secondary family is mis-built, and S1 has no success rule
- **S2 and S3 add nothing.** They are P2 restricted to the R and H cells. Criterion 4 already uses their signs.
  Putting them in a Holm family with S1 costs S1 up to a factor 3 in α, for tests that cannot change any claim.
- **S1 has only a prediction (≥ 0.5 s), not a pass rule.** It is the told-S claim the paper's thesis needs. In-sample
  its failure mode was structural: TRUSS25 −1.65 (one seed at 23.4 s), leave-out-TRUSS120 +0.34. A rule that ignores
  structure could pass on TRUSS120 alone.
- **The primary and S1 are two separate claims.** The paper will state both.

**Replacement text for §6, first block:**
> "Two confirmatory hypotheses, Holm at α = 0.05 over {primary, S1}. With 20 seeds the primary's p is expected to be
> ≪ 0.025, so this costs the primary almost nothing.
> - **S1 (told S):** ΔS(c, j) = regret(`pbo_v3_knownS`) − regret(`sim_design_composite_v3_knownS`). P^S_j is formed as
>   in §5. S1 passes iff all of these hold:
>   (a) the exact one-sided Wilcoxon p for P^S > 0, Holm-adjusted, is ≤ 0.05;
>   (b) mean P^S ≥ 0.5 s;
>   (c) the structure means of ΔS are > 0 on at least 2 of the 3 structures, and the paper names any structure where
>   it is ≤ 0;
>   (d) the R-only and H-only means of ΔS are both > 0 (matched as in §5).
> - S2 and S3 are deleted as tests. The R-only and H-only values are reported descriptively."

**Power of this S1 rule** (bootstrap below): 0.92 if the in-sample per-cell effects hold, 0.53 at half of them, 0.07 at
zero. Requiring all 3 structures positive instead gives 0.02 at the in-sample effects, because in-sample TRUSS25 is
negative; it would be a near-certain fail. So (c) is "2 of 3 + name the exception", and the paper sentence must carry
the exception.

### 7. SHOULD-FIX — the primary can pass on TRUSS120 alone
- In-sample, leaving out TRUSS120 cuts P2 from +1.47 to +0.60.
- Criterion 3 (⌈2K/3⌉ cells with both Δ > 0) allows both TRUSS25 cells to be negative.
- A leave-one-structure-out sign condition costs almost no power (bootstrap: 0.958 → 0.967 at half effect, i.e. no
  detectable change) and stops a TRUSS120-only result from being called "on the trusses".

**Add to §5 as criterion 5:**
> "5. For each structure left out in turn, the pooled mean of Δ2 over the remaining structures is > 0."

### 8. SHOULD-FIX — what "preference-only BO" means in the pass sentence; descriptive comparators
`pbo_v3_knownS` is run anyway (S1). In-sample, `sdc` beat it by +2.12, and it was the best PBO on TRUSS25.

**Add to the §6 descriptive list:**
> "Δ of `sim_design_composite_v3` against `pbo_v3_knownS`, and against the per-cell best of {`pbo_v3`, `pbo_v2_beta1`,
> `pbo_v3_knownS`}. The best is the arm with the lowest mean regret on seeds 10–29 in that cell (the notes/29 rule).
> Descriptive only."

Change the pass sentence from "ahead of preference-only BO" to "ahead of two preference-only BO baselines run in the
same engine (and, descriptively, of preference-only BO told the unmeasured members)". The descriptive clause is
included only if that Δ is positive.

### 9. MUST-FIX — the H cells are not held-out problems; the paper's wording must say so
- What changes in an H cell: only the support S of the bump and the re-matched λ (and with it s).
- What stays the same: the structure, load case, outcome model h, normalisation, g and therefore g∘h.
- The mechanism by which `sdc` wins (notes/40: the simulator-fitted ĥ, with ĝ trained only by design duels, learning a
  high-dimensional g∘h) depends on g∘h. That part is *identical* in R and H.
- So H tests robustness to *where* the unmeasured part sits, not to new physics. The hypothesis was also generated on
  seeds 0–9 of these same three structures.

**Required wording in notes/45 §6 and in the paper:**
> "fresh seeds (10–29) on the same three trusses, plus three new choices of the unmeasured members per truss (same
> structural model, load case and trade-off g; only the members carrying the unmeasured preference, and λ, change).
> The hypothesis was formed on seeds 0–9 of these trusses. Those seeds are not pooled into the test."

The paper must not use "held-out problems", "held-out configurations" without that qualifier, or "generalises to new
trusses".

### 10. SHOULD-FIX — the power paragraph in §5 is wrong at the threshold
- "If it is ≤ 0.5 s, it should fail" is not true. With a per-seed sd of about 1 s (in-sample: 0.32 × √10) and n = 20,
  a true mean of 0.5 passes the mean bar about half the time.
- Below is a bootstrap that resamples seeds within cell from the in-sample per-cell Δ (H cells drawn like R cells of the
  same structure). Each cell's mean is shrunk to f × its in-sample value, keeping the spread. All four criteria are
  applied; 1,000 replications each.

| f (share of in-sample effect kept) | P2 pooled mean implied | P(primary pass) | P(primary + criterion 5) | P(S1 pass, rule of finding 6) |
| --- | --- | --- | --- | --- |
| 1.00 | ≈ 1.5 s | 1.00 | 1.00 | 0.92 |
| 0.75 | ≈ 1.1 s | 1.00 | 1.00 | 0.76 |
| 0.50 | ≈ 0.75 s | 0.96 | 0.97 | 0.53 |
| 0.33 | ≈ 0.5 s | 0.51 | 0.52 | — |
| 0 | 0 | 0.00 | 0.00 | 0.07 |

Reading:
- n = 20 is adequate for the primary. It passes reliably if at least half the in-sample effect is real, and it is a coin
  flip at the 0.5 s bar. So it is attainable but not trivial.
- S1 is the weak link. It is underpowered if the told-S effect shrinks, as post hoc effects usually do.
- At f = 0, S1 still passes 7 % of the time. The Wilcoxon targets the pseudo-median, and ΔS is skewed by outlier seeds.
  The mean ≥ 0.5 bar is what protects it.
- Caveats: only 10 in-sample seeds are resampled, so the tails are under-represented; and H cells may differ from R.

**Replacement for the "Why the threshold is 0.5 s" paragraph:**
> "Bootstrap from seeds 0–9 (notes/46 §B.10): pass probability ≈ 1.0 if ≥ ¾ of the in-sample effect is real, 0.96 at
> half, 0.5 at a true pooled effect of 0.5 s, 0 at no effect. S1: 0.92 / 0.53 / 0.07 at full / half / no effect.
> Increasing seeds is not allowed after launch."

### 11. SHOULD-FIX — decide on `ours_v3_knownS` now, not "if the user approves" later
- The phrase "include it only if the user approves the extra compute" leaves the paper's set of reported arms open
  until after the freeze.
- **Recommendation: include it, as a descriptive reference only.** Cost: +120 runs, +60 process-hours, about +1
  node-hour (finding 15).
- Reason: the told-S story the paper would tell is "the frozen method with outcome comparisons collapsed on the trusses
  (D = −43 s); the same model without them did not". Its first half rests on seeds 0–9 only. Without fresh
  `ours_v3_knownS` runs:
  - the paper reports an S1 result next to an in-sample-only collapse;
  - a referee can ask whether the collapse itself replicates;
  - the paper cannot state the size of the no-OC fix on fresh seeds.
- Its role must be fixed now: "D = `pbo_v3_knownS` − `ours_v3_knownS` and `sdc_knownS` − `ours_v3_knownS` reported per
  cell with medians; no test; no claim beyond 'replicates / does not replicate the collapse (median D < 0 on ≥ 2
  structures)'".
- `ours_v3` (not told S, with outcome comparisons) is **not** needed for any claim. Leave it out (≈ +60 process-hours
  for context only).

### 12. SHOULD-FIX — stopping and monitoring rules
**Add to §6:**
> "No interim analysis. Until all runs end, only log counts and `FAILED:` lines may be read.
> - No seeds, cells, arms or budget are added or removed after launch, whatever the outcome.
> - Reruns are decided only from missing logs and `FAILED:` lines, with the same task line, once.
> - A second allocation, if needed, runs only reruns and unfinished runs.
> - The analysis script (sha256 recorded) is run once on the complete set. Any later analysis is labelled exploratory.
> - The paper reports every quantity named in §5–6, whatever the outcome."

### 13. SHOULD-FIX — state the measured quantity and the software
**Add to §5:**
> "Regret(c, j, arm) = `final.regret / noise_scale_s` from the log. At n = 20 it is the checkpoint with
> `n_human = 20`.
> - The test is `scipy.stats.wilcoxon(P, alternative='greater', method='exact', zero_method='wilcox')`.
> - Also report the mean with a two-sided 95 % t-interval and the Hodges–Lehmann estimate with its exact interval.
> - Seeds 0–9 are never pooled into any confirmatory statistic. They may be shown beside the result, labelled
>   'discovery seeds'."

### 14. OK — seed as unit; inference is conditional on three structures
With 3 structures, a problem-level test is impossible (n = 3). The test generalises over seeds of these structures
only. Criteria 3, 4 and 5 are the guard against a one-structure result. The paper should say "across seeds on these
three trusses", as in §C.

### 15. SHOULD-FIX — compute layout (the arithmetic is right; the packing needs two rules)
- **Arithmetic.** 600 runs; ≈ 116 process-hours; ≈ 176 with `ours_v3_knownS`. Longest single run ≈ 4,100–4,200 s.
  Interactive QOS (≤ 4 h, ≤ 4 nodes) fits.
- **Order.** `xargs -P` starts lines in file order. The TRUSS120 task file must list the simulator arms first,
  longest first. Otherwise a 4,100 s run can start late and add up to about 1 h of tail.
- **TRUSS120 with `ours_v3_knownS`.** The block then has 120 TRUSS120 simulator runs. That is more than the 96 slots,
  so the runs go in two waves, about 2.3–2.5 h on one node: inside the 4 h limit, but with no margin for a slow H cell.
  Better: split TRUSS120 across two nodes (60 simulator + 60 PBO runs each, NPAR 96), and put TRUSS25 + TRUSS72 on a
  third node. That is 3 nodes × about 1.3 h ≈ 4 node-hours allocated (≈ 3 used), one `salloc -N 3 -q interactive
  -t 02:30:00`.
- **Without `ours_v3_knownS`.** Two nodes as drafted, `-t 02:00:00`.
- **Memory.** The NPAR = 96 assumption for TRUSS120 worked in Q8 at budget 100. Keep it. H cells have the same d and
  simulation count.
- **No per-run timeout** in `node_run.sh`. Anything unfinished at the wall limit is "missing" and goes to the single
  rerun allocation (finding 12).

### 16. OK — screening pass rule matches notes/33
- Allowing the near-maximiser and cube-centre checks to fail matches how the R cells were admitted. TRUSS72 and
  TRUSS120 failed only the near-maximiser check, and the centre check was reported, not used for inclusion.
- The fallback order is fixed, and the "K ≤ 5" clause is fine once finding 5 is applied.

---

## C. What the paper may say under each outcome (write these into notes/45 §6 before freezing)

Notation: "primary pass" means criteria 1–5 all hold (with findings 4, 5, 7); S1 is per finding 6.

**P-pass (primary passes, K ≥ 4).**
> "In a pre-registered test on fresh seeds (n = 20) — on BOCoDe's 25-, 72- and 120-bar trusses, with the unmeasured
> preference on the originally chosen members and on a second, rule-chosen set of members — a simulator +
> design-comparison method that asks no outcome comparisons and is not told which members carry the unmeasured part
> ended ahead of two preference-only BO baselines after 100 comparisons: by X ± SE s against the matched one and
> Y ± SE s against the stronger one, ahead in Z/20 seeds. The pattern was first seen post hoc on seeds 0–9 of the same
> trusses. It holds at 100 comparisons, not at 20."

**P-R (primary passes, K = 3: no H cell passed screening).** Same sentence without the second set of members, and
add:
> "replicated on fresh seeds; no alternative member choice passed screening."

**Fail (any of criteria 1–5 fails).** The draft's sentence, plus which criterion failed:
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

**In every outcome:**
- "at 100 comparisons" is mandatory.
- The n = 20 values are shown beside it.
- No claim covers other structures, load cases, utilities or budgets.
- If `ours_v3_knownS` is run, its D is reported whether or not it collapses again.

---

## D. Summary of edits to notes/45 before freezing

| # | tag | edit |
| --- | --- | --- |
| 3 | MUST | Screening wrapper: `functools.partial(TaskConfig, held_back=None)` patch; run in the working copy; λ literal = r3 value; paste rows; diff/hash check after. |
| 4 | MUST | Complete-case-by-seed rule; N_O > 0 voids a run; no imputation. |
| 6 | MUST | Holm over {primary, S1}. S1 pass rule (a)–(d). Delete S2/S3 as tests. |
| 9 | MUST | "Same trusses, new unmeasured members" wording; seeds 0–9 never pooled. |
| 5 | SHOULD | Structure-weighted P_j; matched criterion 4; K = 3 case. |
| 7 | SHOULD | Criterion 5 (leave-one-structure-out sign). |
| 8 | SHOULD | Descriptive Δ against `pbo_v3_knownS` and the per-cell best; pass sentence names the two baselines. |
| 10 | SHOULD | Replace the power paragraph with the bootstrap table. |
| 11 | SHOULD | Decide `ours_v3_knownS` now (recommended: include, descriptive, role fixed). |
| 12 | SHOULD | No interim looks, no added seeds, rerun rule, report everything. |
| 13 | SHOULD | Regret field, scipy call, two-sided intervals. |
| 15 | SHOULD | Task-file order longest first; 3-node layout if `ours_v3_knownS` is included. |
| C | MUST (part of 6/9) | Paste the outcome sentences into §6. |
