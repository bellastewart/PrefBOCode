# 67 — FROZEN pre-registration: simple simulator baselines on the confirmatory truss cells (2026-12-01)

**Status: FROZEN.** This is `notes/67_prereg_truss_simbaselines_DRAFT.md` with every MUST-FIX (M1–M5) and SHOULD-FIX
(S1–S7) item of the adversarial review `notes/70_review_prereg_truss_simbaselines.md` applied, and the coordinator's two
decisions (keep round-2 `bope_then_refine` with the disclosure of M2; keep `fixed_weight_mobo` as a reference that asks
no comparisons). Its sha256 is written to `notes/67_prereg_truss_simbaselines_FROZEN.sha256` before launch; the file is
then made read-only and never edited. Any change is a timestamped addendum written before any result of this block is
opened.

**Why this test exists** (referee round 6, notes/65, weakness 2 and question 1). The confirmatory truss pass (notes/47
frozen, notes/49 analysis, notes/50 review) compared PM-PBO-SD (`sim_design_composite_v3`, not told S) only with
preference-only BO. On the lifted problems, not told S, the paper's own simple simulator hybrids beat PM-PBO-SD by
1.78 ± 0.22 s (guessed trade-off) and 2.23 ± 0.27 s (true trade-off), 10/10 seeds each (notes/56 §5). So it is not known
whether the truss pass is due to the method or to any use of the simulator. This block runs simple simulator baselines,
frozen before any truss data existed, on the same six cells and seeds.

**Disclosure: the comparator's results are already known.** PM-PBO-SD's 120 runs on these cells (seeds 10–29) were
analysed in notes/49 (mean regret per cell 3.66–5.86 s; table in notes/49 §4). The author of this note has read them.
The baseline runs are new: no run of any baseline arm on any truss cell exists, except the seed-0 smoke runs of §8, from
which only completion, wall time, memory, the counts (N_S, N_O, N_D) and the code hash were read; their regret was not
opened. No code, setting or guessed trade-off is chosen here; all were frozen in earlier rounds for the lifted/breadth
studies (notes/21, notes/32), before any truss data existed. The arm list is chosen here: B2 = round-2 BtR (reasons in
§2). Excluded: `residual_two_phase_cheb` (on these Chebyshev tasks it is the true g up to smoothing, i.e. ≈ R1);
`_eubo`, `_wlin`, `_sched` (sensitivity variants, never primary anywhere); BOAP (behind ours by +11 to +22 s on every
lifted setting, notes/37 §5; structurally cannot model a); all told-S arms (different information setting). The other
free choices (which arm is primary, margins, the rules below) are made without seeing any baseline result on trusses.

**Disclosure (BtR).** 20 outcome comparisons may be too few for a 3-outcome Chebyshev trade-off (the notes/21 reviewer's
caveat, which led to K6b); this can only favour PM-PBO-SD and is not changed here.

**Expectation (stated so it can be wrong; not a test).** On the lifted problems the hybrids won when not told S. On the
trusses the trade-off g is an equal-weight Chebyshev over 3 outcomes (weight, peak stress, peak displacement), and the guessed proxy is the
equal-weight linear mean; the confirmatory note itself says the truss test "mainly measures how well g∘h is optimised".
I expect the guessed-proxy hybrid to be level with or ahead of PM-PBO-SD, and the true-g arms to be ahead. I do not have
a confident expectation for BOPE-then-refine or Theiner-lin.

On TRUSS72 the two KS outcomes are compressed near the top of their range over most of the box (medians 0.95, 0.88) and
fall off a cliff of 10–40 normalised units near the lower area bound (notes/39–41); normalised outcomes leave [0, 1] (the
g-optimum has y_weight ≈ 2.75). Over the bulk, the linear mean then behaves mostly as weight, which pushes the guessed
hybrid towards the cliff where ĥ overshoots (notes/40). I expect B1 to do worst on TRUSS72; this is why the
leave-one-truss-out condition (iv) is part of 'SD better'. The guessed trade-off is not changed for this or any other
truss property, and no cell is excluded for it. The same out-of-range outcomes enter BOPE's ĝ in B2.

## 1. Frozen code (no changes of any kind)

None of the frozen baseline snapshots contains the truss problems, and the truss snapshot contains none of the baselines
(checked: `TRUSS72` occurs only in `v5_bopeprobs` and `v2_584c521_bopepbo_bopeprobs`; the baseline modules occur only in
`v2_584c521_baselines*`, `v5_named`, `v6_dev*`). So no arm can be run on the trusses from its own snapshot unaltered. All
three snapshots involved are `v5_R3` plus purely additive or disjoint changes (`diff -rq`, excluding data/pycache):
- `v5_bopeprobs` = `v5_R3` + `eng_problems.py` + edits to `problems.py`, `run.py`, `hidden.py`, `scoring.py` (problem
  registry, `--held-back`, BOPE utilities, one bound rule for native d > 20). No method file is touched.
- `v2_584c521_baselines3` = `v5_R3` + `methods/baselines{,2,3}.py` + a registration block in `methods/__init__.py` + tests.
- `v5_named` = `v5_R3` + `methods/{theiner,boap,named_common}.py` + a registration block in `methods/__init__.py` + tests.

Therefore two **new working copies**, each = the confirmatory working copy (truss problem code + the screening caches of
the new member sets) + exactly one family of baseline files, copied byte for byte from that family's frozen snapshot.
No line of code is written or edited; the two families are never combined.

| working copy | made from | files copied in (from) | code hash |
| --- | --- | --- | --- |
| `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v5_truss_simbase_resid` | `cp -a workcopies/v5_bopeprobs_truss_conf` | `methods/baselines.py`, `baselines2.py`, `baselines3.py`, `methods/__init__.py`, 4 test files + fixture (from `code_snapshots/v2_584c521_baselines3`, hash a7c52214b133bf5b) | **e679bc7ecea83808** |
| `/pscratch/sd/i/istewart/prefbo_runs/workcopies/v5_truss_simbase_named` | same | `methods/theiner.py`, `boap.py`, `named_common.py`, `methods/__init__.py`, 2 test files (from `code_snapshots/v5_named`, hash 2def10121bfe58ae) | **8f7ab65da6dee973** |

Checks done before freezing (records in `/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_simbase/`):
1. `diff -rq` of each copy against `code_snapshots/v5_bopeprobs` (excluding `pmpbo/data`, which holds the confirmatory
   screening caches) lists only the files above; `pmpbo/data` of each copy is
   identical to that of `v5_bopeprobs_truss_conf` (hash 9f44b6cd13255cf5, the confirmatory copy, itself still identical
   to its snapshot). `methods/__init__.py` of `v5_bopeprobs` is identical to `v5_R3`'s, so copying the family's
   `__init__.py` adds exactly that family's registration block.
2. **Same cells, same optimum and s** (`check_cells.py`, run in each copy): for all six cells, the task key, `u_opt` and
   the noise scale s built from the copy's caches are bit-identical to the `v5_truss_conf` logs; the caches were not
   rewritten (sha256 before = after). ALL_MATCH in both copies. Saved: `check_cells_resid.out`, `check_cells_named.out`.
3. **Existing method unchanged** (`compare_repro.py`): `pbo_v3`, TRUSS25-R, seed 10, rerun from each copy = its
   `v5_truss_conf` log: bit-identical (§8).
4. **Each baseline arm reproduces its own frozen log** on native RE33 Chebyshev (λ 0.821), seed 0 — all bit-identical (§8):
   `residual_two_phase_lin`, `_trueg` against `v5_heldout_knownS_baselines` (hash 86f912d7d92840dd, the round-1 copy the
   lifted not-told comparison used); `fixed_weight_mobo` against `suite_baselines` (86f912d7d92840dd); `bope_then_refine`
   against `suite_baselines2` (10a46bf5a1de6943); `theiner_ar1_lin`, `_trueg` against `v5_named` (2def10121bfe58ae).
   Saved: `compare_repro.out` (8 lines, items 3–4).
5. **High-d path** (review S5): `residual_two_phase_lin`, `_trueg` and `theiner_ar1_lin`, `_trueg` on lifted RE34 d = 50
   (λ 2.72), seed 0, against the same reference directories. Saved: `compare_repro_L50.out`. All four bit-identical (252/252
   queries, every checkpoint regret, counts, u_opt, s); the caches were not changed by these runs.
6. sha256 of `pmpbo/data/*.json` of both copies recorded before launch (`data_sha256_before_launch.txt`) and again after
   all runs end. Any change voids the block (concurrent warm-ups share each copy).

Every result log must carry the hash of the copy its arm runs from (table above). Any other hash voids that run.
Environment `/pscratch/sd/i/istewart/envs/prefbo`; driver `/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh`,
unchanged. The driver's warm-up runs (`pbo_v2_beta1`, seed 0, budget 5, `warm_<TAG>`) are never analysed.

## 2. Arms (exactly these; no others are run or analysed)

All arms are **not told S** and ask **no outcome comparisons** except BtR (20, as frozen). All arms except R3 spend the
full budget of 100 comparisons. R3 asks none. Simulations: all hybrids use N_def = 2(d + 1) + 50 (102 / 196 / 292 on TRUSS25 / 72 / 120), all
before the first design comparison; PM-PBO-SD used 102 / 196 / 290–292 in the confirmatory runs (from its logs'
counts), so simulation budgets are matched.

| role | arm | code copy | trade-off used | tested? |
| --- | --- | --- | --- | --- |
| comparator (existing runs) | `sim_design_composite_v3` = PM-PBO-SD | `v5_truss_conf` logs, 9f44b6cd13255cf5 | learned from design comparisons | — |
| **primary baseline B1** | `residual_two_phase_lin` (proxy + residual, guessed trade-off) | resid | guessed: equal-weight linear | **yes (H1)** |
| secondary B2 | `bope_then_refine` (BOPE 20 outcome comparisons → ĝ frozen → proxy + residual, 80 design comparisons) | resid | learned by BOPE | yes (H2) |
| secondary B3 | `theiner_ar1_lin` (Theiner et al. AR1, guessed trade-off) | named | guessed: equal-weight linear | yes (H3) |
| oracle reference R1 | `residual_two_phase_trueg` | resid | **true g** (oracle) | no |
| oracle reference R2 | `theiner_ar1_trueg` | named | **true g** (oracle) | no |
| no-human reference R3 | `fixed_weight_mobo` (BO of an equal-weight augmented Chebyshev scalarisation of the simulated outcomes; recommends the best simulated design; asks nothing; ≈ "BO on g∘ĥ ignoring a", referee Q1; it ignores the unmeasured part a, so its regret includes all of a's share; it logs no g∘h/a split) | resid | ≈ true g (unsmoothed Chebyshev, ρ = 0.05; the task's g is the log-sum-exp-smoothed form, gap ≤ 0.055 in g units) | no |

**The guessed trade-off, exactly as in the lifted study** (fixed in round 1, notes/21; unchanged since):
`p_linear(Y) = Y.mean(-1)`, the equal-weight mean of the simulated outcomes after the package's normalisation (each
outcome mapped to larger-is-better and scaled by its 0.5th/99.5th-percentile range over Sobol designs, the
`outcome_ranges` cache). It is `methods/baselines.py::p_linear` for B1 and `methods/named_common.py::p_linear`
(documented as identical) for B3. On the trusses `--held-back none`, so the mean is over all measured outcomes (3 on
every truss: weight, KS peak-stress utilisation, KS peak-displacement utilisation, each negated and normalised). No weight, sign or scaling is chosen for the trusses.

Why these arms. B1 and R1 are exactly the two arms that beat PM-PBO-SD on the lifted problems not told S (notes/56 §5:
same method names, same code family). B2 is the not-told BOPE-then-refine that was frozen and run (round 2, notes/21
R2.3–R2.7); the told-S version on the v3 engine (`bope_then_refine_knownS`) needs S, and its not-told twin
`bope_then_refine_v3` was never validated (notes/21 R3.7), so it is not used. B3/R2 are the not-told Theiner arms of
notes/32/37. R3 answers the referee's "BO on ĝ∘ĥ alone".
B2 is not the lifted-study BtR (K6/K6b were told S). No not-told BtR was ever run on a lifted cell, so B2 has no
cross-study counterpart; round-2 `bope_then_refine` was run only on the native suite. It is kept because it is the only
not-told BtR that was validated and run (480 native runs), its information setting is the comparator's, it uses the same
residual engine and search as B1, and it reproduces its frozen log bit for bit; `_v3`/`_o40` were never validated, and
`_knownS` needs S. R3 likewise was run only on the native suite.

Not run: any told-S arm; `boap_*`; `_wlin`, `_sched`, `_eubo`, `_cheb` variants; `ours_v3`.

## 3. Cells, seeds, budgets, settings

Exactly the six cells of notes/47–49, parsed from `results_v5/tasks_truss_conf/*.tasks` (method, seed and `--out`
stripped; list in `results_v5/tasks_truss_simbase/cells.txt`):

| structure | cell | a_coords | λ |
| --- | --- | --- | --- |
| TRUSS25 | R | 0 1 5 | 0.891 |
| TRUSS25 | H | 9 11 13 | 2.27 |
| TRUSS72 | R | 0 4 12 | 0.747 |
| TRUSS72 | H | 16 18 22 | 3.4 |
| TRUSS120 | R | 0 1 2 | 3.58 |
| TRUSS120 | H | 60 61 62 | 1.03 |

g = Chebyshev, a = bump, `--held-back none --target-err 0.3 --budget 100 --checkpoint-every 10 --threads 1`, default
simulation schedule. **Seeds 10–29** (20). Output `/pscratch/sd/i/istewart/prefbo_runs/v5_truss_simbase`.
Budgets analysed: n = 100 (final) is primary; n = 20 is descriptive only.

## 4. Measured quantity and comparisons

- Regret(c, j, arm) = `final.regret / noise_scale_s` from the log (n = 20: the checkpoint with `n_human = 20`; for R3,
  which asks nothing, every checkpoint is its final recommendation).
- For baseline B: Δ_B(c, j) = regret(B) − regret(PM-PBO-SD), in s. **Positive means PM-PBO-SD is better.**
- **Structure-weighted per-seed value** (as notes/47 §5): P_B,j = mean over the 3 structures of [mean over that
  structure's 2 cells of Δ_B(c, j)].
- **Test** (each of H1, H2, H3): `scipy.stats.wilcoxon(P_B, alternative='two-sided', method='exact',
  zero_method='wilcox')` over the seeds. Reported with it: mean ± SE, two-sided 95 % t-interval, Hodges–Lehmann estimate
  with its exact 95 % and 90 % intervals (Walsh averages, exact signed-rank quantiles), seeds with P_B > 0.
- **Multiplicity:** Holm at α = 0.05 over the three p-values {H1, H2, H3}. Adjusted p_(1) = 3 p_(1),
  p_(2) = max(adj p_(1), 2 p_(2)), p_(3) = max(adj p_(2), p_(3)), each capped at 1. H1 is the primary in the sense
  that its sentence leads (§7), not in the sense of a gatekeeper.
- The oracle and no-human references (R1–R3) get the same descriptive numbers, no p-value is used for any claim.

**Classification of each tested comparison B** (margin m = 0.5 s, the minimum effect of notes/47; Holm-adjusted p):
- **SD better** iff all hold: (i) adj p ≤ 0.05 and mean P_B > 0; (ii) mean P_B ≥ 0.5 s; (iii) the mean Δ_B > 0 in
  ≥ 4 of the 6 cells; (iv) for each structure left out in turn, the structure-weighted mean of Δ_B over the other two
  structures is > 0.
- **SD worse** iff the mirror of (i)–(iv) holds: adj p ≤ 0.05 and mean P_B < 0; mean P_B ≤ −0.5 s; mean Δ_B < 0 in
  ≥ 4 of 6 cells; every leave-one-structure-out mean < 0.
- **Equivalent** iff adj p > 0.05 **and** both the exact 90 % HL interval and the 90 % t-interval of P_B lie inside
  (−0.5, +0.5) s (two one-sided tests at 5 %, unadjusted, stated as such).
- **Mixed-significant** iff adj p ≤ 0.05 but (ii), (iii) or (iv) (or their mirrors) fail. Reported with the failing
  item; no directional claim.
- **Inconclusive** otherwise.

**Precision, stated now.** At the precision seen in notes/49 (SE ≈ 0.3 s), 'equivalent' needs a mean near 0 (90 %
t half-width ≈ 0.48 s), and a single cliff collapse can push the SE to ~3 s. A non-significant result will usually be
'inconclusive', and then the inconclusive sentence is used, never 'level'.

## 5. Descriptive analyses (no tests, no claims beyond §7)

- Per-cell Δ_B for B1–B3 and R1–R3: mean ± SE, median, wins/20; R-only and H-only structure-weighted values;
  leave-one-structure-out values; per-structure means.
- **Leave-one-truss-out** is item (iv) for the tested arms and is reported for all six arms.
- n = 20 values of every quantity (any claim must say "at 100 comparisons").
- Regret capped at each cell's cube-centre regret (screening rows: notes/48 / `drivers/truss_conf/screen_rows.json` for
  H, `screening_bopeprobs/rows_C1.json`, `rows_C2.json` for R; as notes/49 §0), as a sensitivity for cliff-type
  collapses (notes/49 §5).
- Regret split (g∘h part / a part) per arm and cell, from the checkpoint fields where the arm logs them.
- Counts N_S, N_O, N_D per arm, verified from logs (B1, B3, R1, R2: N_O = 0, N_D = 100; B2: N_O = 20, N_D = 80; R3:
  0 / 0). Schemas differ and both are valid: Theiner logs use `counts = {S, O, D}`, the others `{N_S, N_O, N_D}`; R3's
  checkpoints carry only `regret` (no g∘h/a split). The analysis script maps both. A run whose counts (after mapping)
  differ from these is a code fault: void, treated as missing, not rerun.
- Mean regret per arm and cell next to the existing six arms of notes/49 (one table).
- The lifted-problem counterpart from notes/56 §5 (not-told hybrids) and notes/37 (not-told Theiner) printed beside it,
  for B1, R1, B3, R2 only (no pooling across studies). B2 and R3 have no lifted not-told counterpart, and the told-S
  K6/K7 numbers are not printed beside them.

## 6. Missing data, stopping, analysis rules

- **Complete-case by seed, per test.** Seed j enters the test of B only if B and PM-PBO-SD both have a valid log in all
  6 cells (hash as §1, budget 100 reached, last checkpoint `n_human` = 100 except R3, CLI method and seed match). A seed
  dropped from one test is dropped only from that test.
- If more than 2 seeds are dropped from a test, that test is **incomplete**: it is classified "incomplete", never
  "equivalent" or "SD better/worse", and the Holm family keeps its three members (an incomplete test enters Holm with
  p = 1).
- **Missingness is not assumed random** (Theiner OOM kills in notes/37 hit the largest, slowest runs). For any test with
  ≥ 1 dropped seed, two bounds are reported: every missing baseline run imputed by (a) the larger of that cell's
  cube-centre regret and the worst regret the baseline reached in that cell over the observed seeds (unfavourable to the
  baseline) and (b) the lowest regret the baseline reached in that cell over the observed seeds
  (favourable to it). The classification stands only if both bounds give the same class; otherwise the comparison is
  reported as "inconclusive (missing data)".
- Results are never imputed for the registered test itself.
- **Reruns:** decided only from missing logs, `.failed` files, `FAILED:` lines and Slurm OOM/kill records, with the same
  task line, once, in a single second allocation (≤ 4 h, NPAR ≤ 32). A run still failing is missing.
- **No interim analysis.** Until all runs end, only log counts, `.failed` files, `FAILED:` lines (in both the driver
  logs and `.runs.err`) and Slurm state/OOM records are read. No result
  JSON content is opened before then. No seed, cell, arm or budget is added or removed after launch.
- **Analyst:** an agent independent of this note and of method development writes the analysis script before opening
  any result, records its sha256, reads JSONs directly, runs it once on the complete set. Anything later is exploratory.
  The PM-PBO-SD logs are read from `v5_truss_conf` unchanged (same 120 logs as notes/49).
- The paper reports every quantity named in §4–5, whatever the outcome.

## 7. Pre-written claim sentences (H1 leads; one sentence per tested arm; the references always follow)

Context sentence, every outcome:
> "On the same six confirmatory truss cells and seeds (10–29), we also ran simple simulator baselines, all frozen before any
> truss data existed and none told which members carry the unmeasured part: the proxy-plus-residual hybrid with a guessed
> equal-weight linear trade-off and Theiner et al.'s AR1 model with the same guess (both as run, not told, on the lifted
> problems), and BOPE-then-refine in its not-told form (the round-2 arm, previously run only on the native problems; the
> lifted-problem BtR was told the members). As references we report the first two with the true trade-off (oracle) and
> BO of the simulated outcomes under a fixed equal-weight Chebyshev scalarisation with no human. PM-PBO-SD's results on
> these cells were already known when this comparison was registered; the baselines' were not."

**H1 (PM-PBO-SD vs proxy-plus-residual, guessed trade-off):**
- *SD better:* "PM-PBO-SD ended ahead of the guessed-trade-off simulator hybrid after 100 comparisons, by X ± SE s
  (Z/20 seeds; Holm-adjusted p = …), on at least four of six cells and with any one truss left out. The confirmatory
  truss advantage is therefore not explained by using the simulator with a guessed trade-off." Followed by exactly one
  **oracle clause** (chosen by the descriptive paired mean Δ_R1 and Δ_R3 at 100 comparisons, no test):
  - if mean Δ_R1 < −0.5 s or mean Δ_R3 < −0.5 s: "Given the true trade-off, [the hybrid / BO of the simulated outcomes]
    ended ahead of PM-PBO-SD (X ± SE s), so on the trusses the advantage lies in learning the trade-off, not in a better
    use of the simulator."
  - if both are > +0.5 s: "PM-PBO-SD also ended ahead of these oracle references (X1, X3 ± SE s)."
  - otherwise: "The oracle references ended within 0.5 s of PM-PBO-SD on average (X1, X3 ± SE s)."
- *Equivalent:* "PM-PBO-SD and the guessed-trade-off simulator hybrid were level after 100 comparisons (X ± SE s; 90 %
  interval within ±0.5 s). The confirmatory truss advantage over preference-only BO is an advantage of using the
  simulator; on the trusses it is not specific to our method."
- *SD worse:* "The guessed-trade-off simulator hybrid ended ahead of PM-PBO-SD after 100 comparisons, by X ± SE s
  (Z/20 seeds; Holm-adjusted p = …). The confirmatory truss advantage over preference-only BO is due to the simulator,
  and a simpler use of it does better; we do not claim a method-specific advantage on the trusses."
- *Mixed-significant:* "PM-PBO-SD and the guessed-trade-off hybrid differed overall (X ± SE s, Holm-adjusted p = …), but
  [the difference is below 0.5 s / it does not hold on four of six cells / it reverses when [truss] is left out]; we make
  no directional claim."
- *Inconclusive / incomplete:* "The comparison with the guessed-trade-off hybrid was inconclusive (X ± SE s; 90 %
  interval [a, b]) [/ incomplete: k seeds missing]. Whether the truss advantage is specific to our method is open."

**H2 (vs BOPE-then-refine)** and **H3 (vs Theiner AR1, guessed)**, each one sentence, same five forms:
- *SD better:* "It was also ahead of [B] (X ± SE s, Holm-adjusted p = …)."
- *Equivalent:* "It was level with [B] (X ± SE s; within ±0.5 s)."
- *SD worse:* "[B] was ahead of it (X ± SE s, Holm-adjusted p = …)."
- *Mixed-significant / inconclusive / incomplete:* "Against [B] the comparison was [mixed: reason / inconclusive /
  incomplete] (X ± SE s)."

**Combined outcomes (the sentence that goes into the abstract-level summary of the truss block):**
- *All three SD better:* "On the trusses, PM-PBO-SD beat preference-only BO and the simple simulator baselines without
  oracle information," followed by the same oracle clause as H1 *SD better*.
- *H1 SD better, H2 or H3 not:* "On the trusses, PM-PBO-SD beat preference-only BO and the guessed-trade-off hybrid, but
  not [B] ([class])." The word "simple simulator baselines" is not used as a group claim.
- *H1 equivalent or SD worse (whatever H2, H3):* "On the trusses, using the simulator beat preference-only BO; our method
  was [level with / behind] the simplest simulator hybrid." The confirmatory pass is then described in the paper as
  evidence for simulator use, not for PM-PBO-SD specifically, in the abstract, introduction and conclusion.
- *H1 SD worse and H2 or H3 SD better:* the H1 sentence, then the others; no summary sentence ranks PM-PBO-SD above
  "simulator baselines" as a group.
- *H1 inconclusive/mixed:* the H1 sentence; the abstract does not say the truss advantage is method-specific.

**References, every outcome (descriptive only, no test):**
> "Given the true trade-off (an oracle), proxy-plus-residual and Theiner's model ended at X1 and X2 s against
> PM-PBO-SD's Y s (paired Δ = a1 ± SE and a2 ± SE s; PM-PBO-SD ahead in w1/20 and w2/20 seeds); BO on the simulated
> outcomes with an equal-weight Chebyshev scalarisation and no human (≈ the true g, ignoring the unmeasured part) ended
> at X3 s (paired Δ = a3 ± SE s; w3/20)."

**In every outcome:** "at 100 comparisons" is mandatory, the n = 20 values are shown beside it, inference is across
seeds on these three trusses only, and no claim covers other structures, load cases, utilities or budgets. The H cells
are described with the wording of notes/47 §6.

## 8. Smoke test, reproduction checks, compute and launch layout

**Smoke.** Each of the six arms once on TRUSS120-R (the largest d; worst case for memory), **dev seed 0**, budget 100,
output `/pscratch/sd/i/istewart/prefbo_runs/v5_truss_simbase_smoke` (never analysed; only completion, wall time, peak
RSS from `/usr/bin/time -v`, counts and code hash were read; regret not opened). Debug QOS job 62352377 (limit 27.5 min
per run); the two arms it cut off were rerun to completion on interactive job 62354438. Logs:
`drivers/truss_simbase/smoke_62352377/`, `smoke2_62354438/`.

| arm | completed | wall (min) | peak RSS (GB) | counts N_S / N_O / N_D | hash |
| --- | --- | --- | --- | --- | --- |
| `residual_two_phase_lin` | yes (2nd job) | 30.2 | 3.1 | 292 / 0 / 100 | e679bc7ecea83808 |
| `residual_two_phase_trueg` | yes | 24.5 | 3.05 | 292 / 0 / 100 | e679bc7ecea83808 |
| `bope_then_refine` | yes (2nd job) | 37.4 | **8.0** | 292 / 20 / 80 | e679bc7ecea83808 |
| `fixed_weight_mobo` | yes | 25.1 | 0.8 | 292 / 0 / 0 | e679bc7ecea83808 |
| `theiner_ar1_lin` | yes | 8.7 | 0.64 | 292 / 0 / 100 | 8f7ab65da6dee973 |
| `theiner_ar1_trueg` | yes | 7.3 | 0.64 | 292 / 0 / 100 | 8f7ab65da6dee973 |

No error lines; no `.failed` file. The same Theiner arms on native RE33 (d = 4, reproduction runs) peaked at 2.9–3.1 GB,
five times their TRUSS120 peak, so 3.1 GB is used for packing (≈ 4.8× the TRUSS120 peak). Theiner's earlier OOM kills
were on native d = 4 target_then_min/priority cells (notes/37); here g is Chebyshev and d ≥ 25 (notes/32 measured
≤ 0.92 GB at d = 20–50). Memory on TRUSS25/72 and other seeds is not measured.

**Reproduction checks (all bit-identical: every query, every checkpoint regret, final regret, counts, u_opt, s).**

| arm (copy) | cell, seed | reference log (hash) | result |
| --- | --- | --- | --- |
| `residual_two_phase_lin` (resid) | RE33 native Chebyshev λ 0.821, 0 | `v5_heldout_knownS_baselines` (86f912d7d92840dd) | 160/160 queries, max diff 0 |
| `residual_two_phase_trueg` (resid) | same | same | identical |
| `fixed_weight_mobo` (resid) | same | `suite_baselines` (86f912d7d92840dd) | 60/60, identical |
| `bope_then_refine` (resid) | same | `suite_baselines2` (10a46bf5a1de6943) | 160/160, identical |
| `theiner_ar1_lin` (named) | same | `v5_named` (2def10121bfe58ae) | 160/160, identical |
| `theiner_ar1_trueg` (named) | same | same | identical |
| `pbo_v3` (resid) | TRUSS25-R, 10 | `v5_truss_conf` (9f44b6cd13255cf5) | 100/100, identical |
| `pbo_v3` (named) | same | same | identical |

**Runs.** 6 arms × 6 cells × 20 seeds = **720 runs** (120 per arm). Task files in
`/global/u2/i/istewart/prefBO/results_v5/tasks_truss_simbase/` from
`/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_simbase/make_tasks.py` (sha256
`0844a5a3de8e3e6db0bc1ff6c6e3ae18bb6ba63b90d3ec59d73ea0e2cab25d9d`), lines ordered TRUSS120, TRUSS72, TRUSS25
(slowest first). (Two earlier files from the same generator, before the node layout, were moved unused to
`superseded_before_layout/`.)

| file | node | arms | lines | code copy | NPAR | memory at NPAR (smoke peak × NPAR) |
| --- | --- | --- | --- | --- | --- | --- |
| `N1_btr.tasks` | 1 | `bope_then_refine` | 120 | resid | **32** | 32 × 8.0 = 256 GB (≈ 1.9× headroom) |
| `N2_residual.tasks` | 2 | `residual_two_phase_lin`, `_trueg` | 240 | resid | 96 | 96 × 3.1 = 298 GB |
| `N3a_fwm.tasks` | 3 (driver a) | `fixed_weight_mobo` | 120 | resid | 40 | 40 × 0.8 = 32 GB |
| `N3b_theiner.tasks` | 3 (driver b) | `theiner_ar1_trueg`, `_lin` | 240 | named | 80 | 80 × 3.1 = 248 GB (node 3 total ≈ 280 GB, ≈ 1.75×) |

**Compute estimate.** Measured on TRUSS120 (one seed): 133 process-minutes for one run of each of the six arms. TRUSS72
and TRUSS25 are not measured; taken as ≤ 0.5× and ≤ 0.2× of TRUSS120 (fewer simulations: 196 and 102 vs 292). Total
≈ 40 × 133 × (1 + 0.5 + 0.2) min ≈ **150 process-hours**. Wall per node: about one TRUSS120 wave (≈ 25–40 min) plus the
smaller cells, ≈ 1–2 h (node 1 longest: two BtR TRUSS120 waves at NPAR 32); requested the interactive maximum, 4 h,
because TRUSS72/25 times, contention at high NPAR and the heavy-tailed Theiner times (notes/37: 3–20× estimates) are
unmeasured. (A 4th node for BtR was not used: another 1-node interactive job, `mopta_screen`, holds the second slot, so
the block runs as one 3-node job.)

**Launch.** One `salloc -A m1266 -C cpu -q interactive -N 3 -t 04:00:00 -J pmpbo_simbase`, running
`drivers/truss_simbase/launch_simbase.sh`, which starts three `srun -N1 -n1 -c 256 --cpu-bind=none` steps (one per node),
each with stdout/stderr to `slurm_logs/simb_<N>_<jobid>.log` (`> … 2>&1`):
- node 1: `NPAR=32 node_run.sh workcopies/v5_truss_simbase_resid simb_N1 N1_btr.tasks`;
- node 2: `NPAR=96 node_run.sh workcopies/v5_truss_simbase_resid simb_N2 N2_residual.tasks`;
- node 3: one step running `bash -c 'NPAR=40 node_run.sh …resid simb_N3a N3a_fwm.tasks > …simb_N3a_<jobid>.log 2>&1 &
  NPAR=80 node_run.sh …named simb_N3b N3b_theiner.tasks > …simb_N3b_<jobid>.log 2>&1 & wait'`.
No per-run timeout. Unfinished runs at the wall limit are missing and go to the single rerun allocation (§6).

**Afterwards (operator, before any analysis)** reads, and only reads: log counts per arm × cell (20 each) against task
lines; `FAILED:` lines in `slurm_logs/simb_*_<jobid>.log` (driver stderr, where `FAILED:` and "Killed" appear) and in
`slurm_logs/simb_*_<jobid>.runs.err`; `.failed` files in the output dir; `sacct -j <jobid>
--format=JobID,State,MaxRSS,Elapsed` and Slurm's "oom_kill events" lines; the data-cache sha256 (§1 check 6).
Missing = no log, whatever the reason.
