# 70 — Adversarial review of notes/67 (DRAFT pre-registration: simple simulator baselines on the truss cells) (2026-12-01)

Reviewer: independent methodologist agent. No edits to notes/67, no runs, no contact with anyone. I read result content only
where it was already disclosed (notes/49, 56, 31, 37). From the smoke logs I read only `code_version`, `task_key`, `u_opt`,
`noise_scale_s`, the counts and the checkpoint field *names*. I opened no regret value of any baseline truss run.

Verdict: **not ready to freeze**. There are 5 MUST-FIX items, all wording, disclosure or operations. Arm code, cells, seeds
and the test are sound. After the fixes it can be frozen without a rerun of any check.

---

## A. Verification of the working copies (task item 0)

| check | how | result |
| --- | --- | --- |
| resid copy = truss_conf + baselines3 family only | `diff -rq` (excl. pycache) of `workcopies/v5_truss_simbase_resid` vs `workcopies/v5_bopeprobs_truss_conf` | only `methods/baselines{,2,3}.py`, `methods/__init__.py`, `tests/test_baselines{,2,3}.py`, `tests/fixture_decided_pairs.json`, `tests/test_methods.py` (4 tests + fixture, as claimed) |
| named copy = truss_conf + v5_named family only | same | only `methods/{theiner,boap,named_common}.py`, `methods/__init__.py`, `tests/test_named.py`, `tests/test_methods.py` (2 tests, as claimed) |
| byte-for-byte | `cmp` of each of the 15 copied files against `code_snapshots/v2_584c521_baselines3` / `v5_named` | all identical |
| families are disjoint additions to v5_R3 | `diff -rq` v5_R3 vs v5_bopeprobs / baselines3 / v5_named (excl. data) | as §1 states. v5_bopeprobs touches `hidden.py` (adds BOPE g's only), `scoring.py` (one bound rule for native d > 20), `run.py` (`--held-back`, g choices) and `problems.py`, plus adds `eng_problems.py`. No method file is touched. |
| no shadowing | both `__init__.py` blocks refuse duplicate names (`RuntimeError` / `assert`); file names are new | no baseline file overwrites or shadows a truss-problem or task file. Task-side code (`problems, task, scoring, hidden, eng_problems, human`) is identical to truss_conf in both copies |
| data caches | `diff -r pmpbo/data` of both copies vs truss_conf | identical |
| task key / u_opt / s | smoke logs (6 arms, TRUSS120-R) and repro logs (pbo_v3, TRUSS25-R, both copies) against `v5_truss_conf` sdc s10 logs of the same cell | 8/8 equal on all three. The other 4 cells follow, because the task code and caches are identical (above) |
| task files | parsed all 720 lines | 6 arms × 6 cells × seeds 10–29, each exactly once; cells = the 6 of `tasks_truss_conf` (token-set equal); one output dir. 120 sdc comparator logs present |

One inaccuracy in the wording: `diff -rq` against `code_snapshots/v5_bopeprobs` also lists `data/{optima,refs,task_stats}.json`.
These are the confirmatory screening caches, which are expected. §1 check 1 should say "(excluding `pmpbo/data`)". Also, the
outputs of `check_cells.py` / `compare_repro.py` are **not saved** in `drivers/truss_simbase/`, although §1 says "records in"
that directory (see SHOULD-FIX S5).

---

## MUST-FIX

### M1 — Factual error: every truss has 3 measured outcomes, not "2 on TRUSS25/72"
`eng_problems.TorchTruss` sets `m_total = 3` (−weight, −KS stress, −KS displacement) for all three structures. The
`comps` tuple `(0,1)` / `(0,1,2)` lists displacement *components*, not outcomes. Every confirmatory log (TRUSS25,
TRUSS72) has `len(y) = 3`. So `p_linear` averages 3 outcomes everywhere. The definition is unaffected, but the frozen
text must be correct.
Replace in §2: "(2 on TRUSS25/72, 3 on TRUSS120)" → **"(3 on every truss: weight, KS peak-stress utilisation, KS
peak-displacement utilisation, each negated and normalised)"**. In the Expectation, replace "Chebyshev over 2–3 outcomes
(weight, stress/displacement)" → **"equal-weight Chebyshev over 3 outcomes (weight, peak stress, peak displacement)"**.

### M2 — "the simple simulator baselines of the lifted study, unchanged" is false for B2 and R3
The arms were checked against the run directories:
- **Lifted-study BtR (K6)** = `bope_then_refine_knownS`. It is **told S**, hash a7c52214b133bf5b, `v5_K6_baselines`, and it
  is the source of the paper's "BtR … 3.88 of 4.70". **K6b** = `bope_then_refine_knownS_o40`, also told S, hash
  74a8875478106ae5, a sensitivity arm that was not validated. The not-told `bope_then_refine_v3` was never run (excluded in
  notes/21 R3.7).
- **Round-2 `bope_then_refine`** (B2, not told, hash 10a46bf5a1de6943) was run **only on the native suite**
  (`suite_baselines2`, 480 runs, all `_dnat_`). No not-told BtR exists on any lifted cell.
- **`fixed_weight_mobo`** (R3) was run only on the native suite (`suite_baselines`).
- Apples to apples with the lifted not-told study holds only for **B1/R1** (`v5_heldout_knownS_baselines`, hash 86f912d7…,
  reproduced bit-for-bit from the resid copy) and **B3/R2** (`v5_named` not-told `theiner_ar1_{lin,trueg}` at L10/L20/L50).

Replace the context sentence (§7) with:
> "On the same six confirmatory truss cells and seeds (10–29), we also ran simple simulator baselines, all frozen before any
> truss data existed and none told which members carry the unmeasured part: the proxy-plus-residual hybrid with a guessed
> equal-weight linear trade-off and Theiner et al.'s AR1 model with the same guess (both as run, not told, on the lifted
> problems), and BOPE-then-refine in its not-told form (the round-2 arm, previously run only on the native problems; the
> lifted-problem BtR was told the members). As references we report the first two with the true trade-off (oracle) and
> BO of the simulated outcomes under a fixed equal-weight Chebyshev scalarisation with no human. PM-PBO-SD's results on
> these cells were already known when this comparison was registered; the baselines' were not."

In §2 "Why these arms", add: "B2 is not the lifted-study BtR (K6/K6b were told S). No not-told BtR was ever run on a
lifted cell, so B2 has no cross-study counterpart." In §5, last bullet, add: "for B1, R1, B3, R2 only. B2 and R3 have no
lifted not-told counterpart, and the told-S K6/K7 numbers are not printed beside them."

**Recommended BtR: keep round-2 `bope_then_refine` (20 outcome + 80 design comparisons).** Reasons:
1. It is the only not-told BtR that was validated and run (native: 3/3 clean in development, 480 suite runs).
2. Its information setting is the comparator's (PM-PBO-SD not told S).
3. It uses the same residual engine and v2 pool search as B1, and it reproduces its frozen log bit-for-bit from the resid
   copy.
4. `_knownS`/`_o40` need S. Giving S to the baseline would change the question the referee asked, and the told-S arm was a
   different study.
5. `_v3` and `_o40` were never validated (R3.7; K6b had one smoke run). Using either here would mean picking a version on
   trusses.

Add to the disclosures: "20 outcome comparisons may be too few for a 3-outcome Chebyshev trade-off (the notes/21 reviewer's
caveat, which led to K6b); this can only favour PM-PBO-SD and is not changed here."

### M3 — Claim sentence for "H1 SD better" overreaches; the references must condition it
Beating the *guessed-linear* hybrid shows that PM-PBO-SD beats simulator use with a *wrong* trade-off. The lifted told-S
guessed hybrid failed in the same way (RE41 14.4, RE42 4.1; notes/56 F1) while the true-g hybrid beat ours. "Not explained
by the use of the simulator alone" is therefore not licensed if R1 or R3 are ahead of PM-PBO-SD. Replace the second
sentence of H1 *SD better* with:
> "The confirmatory truss advantage is therefore not explained by using the simulator with a guessed trade-off."

Add one pre-written reference clause, chosen by the descriptive paired Δ (mean ± SE, no test, at 100 comparisons):
- If mean Δ_R1 < −0.5 s **or** mean Δ_R3 < −0.5 s: append "Given the true trade-off, [the hybrid / BO of the simulated
  outcomes] ended ahead of PM-PBO-SD (X ± SE s), so on the trusses the advantage lies in learning the trade-off, not in a
  better use of the simulator."
- If both are > +0.5 s: append "PM-PBO-SD also ended ahead of these oracle references (X1, X3 ± SE s)."
- Otherwise: append "The oracle references ended within 0.5 s of PM-PBO-SD on average (X1, X3 ± SE s)."

The combined "All three SD better" sentence must take the same clause. The §7 references sentence must give **paired Δ ±
SE and wins/20**, not only the levels.

### M4 — R3 is a reference, not an arm that spends comparisons; fix the description
§2 says "All arms … spend the full budget of 100 comparisons", but R3 asks none (logs: N_O = N_D = 0). Replace with "All
arms except R3 spend the full budget of 100 comparisons. R3 asks none." R3's description is otherwise correct, and I
checked it in code:
- `FixedWeight` uses `p_chebyshev` = −(max_j w l_j + 0.05 Σ w l_j) with w = 1/3 and ideal point 1.
- The task's g is the same with max replaced by τ·logsumexp(·/τ), τ = 0.05. Default weights are equal, and the gap is
  ≤ τ log 3 ≈ 0.055 in g units.
- It runs qLogNEI on the outcome GPs for N_def = 2(d+1)+50 simulations, recommends the best *simulated* design, and logs a
  flat line at every slot.

**Keep it**: it is exactly the referee's Q1 "BO on ĝ∘ĥ (true g, ignoring a)". Add "(it ignores the unmeasured part a, so
its regret includes all of a's share; it logs no g∘h/a split)". This is because R3's checkpoints carry only `regret`.

### M5 — OOM/failure detection reads the wrong file (notes/37 repeated)
`node_run.sh` writes Python's stderr to `<TAG>_<job>.runs.err`, but the `FAILED:` lines and the shell's "Killed" notices go
to the **driver's** stderr. This is exactly why notes/37 found an empty `.runs.err` despite 27 OOM kills. The §8 launch gives
no output file for each `srun`. Replace the §8 "Afterwards" and launch lines with:
> Each step's stdout/stderr goes to `slurm_logs/simb_<N>_<jobid>.log` (`srun … > … 2>&1`). Afterwards the operator reads,
> and only reads: log counts per arm × cell (20 each) against task lines; `FAILED:` lines in `slurm_logs/simb_*.log`;
> `.failed` files; and `sacct -j <jobid> --format=JobID,State,MaxRSS,Elapsed` plus Slurm's "oom_kill events" lines.
> Missing = no log, whatever the reason.

---

## SHOULD-FIX

### S1 — Guessed trade-off on trusses: not degenerate, but pre-state its truss-specific behaviour (do not change it)
`p_linear` is identical in definition and normalisation to the lifted study:
- It is the same function (`baselines.p_linear` ≡ `named_common.p_linear`), applied to the package's 0.5/99.5-percentile
  normalised, larger-is-better outcomes from the same `outcome_ranges` cache.
- It was fixed in round 1 (notes/21), before any truss data.
- On the lifted cells it averaged the measured outcomes after the held-back one. Here `--held-back none` averages all 3,
  which is the same rule ("all measured outcomes").

It is **not degenerate**: all three terms vary, and it is not constant or monotone towards a trivial corner (all-lower-bound
TRUSS72 gives y ≈ (3.24, −9.4, −0.3), mean ≈ −2.2). But notes/39–41 imply a predictable truss-specific behaviour, which
should be written down now so that it cannot be invoked selectively later. Add to the Expectation:
> "On TRUSS72 the two KS outcomes are compressed near the top of their range over most of the box (medians 0.95, 0.88) and
> fall off a cliff of 10–40 normalised units near the lower area bound (notes/39–41); normalised outcomes leave [0, 1] (the
> g-optimum has y_weight ≈ 2.75). Over the bulk, the linear mean then behaves mostly as weight, which pushes the guessed
> hybrid towards the cliff where ĥ overshoots (notes/40). I expect B1 to do worst on TRUSS72; this is why the
> leave-one-truss-out condition (iv) is part of 'SD better'. The guessed trade-off is not changed for this or any other
> truss property, and no cell is excluded for it. The same out-of-range outcomes enter BOPE's ĝ in B2."

### S2 — Missing-data bound (a) is not reliably "unfavourable"
The cube-centre regret is *below* some observed regrets on these trusses: cliff collapses reached 20–90 s against a centre
of 12 s (notes/39 §3, notes/49 §5). Replace (a) with: "**(a)** the larger of that cell's cube-centre regret and the worst
regret the baseline reached in that cell over the observed seeds (unfavourable to the baseline)".

### S3 — State the precision now, so that "inconclusive" is not later read as "level"
In notes/49 the paired SE of comparable P quantities was 0.27–0.29 s (20 seeds). That gives a 90 % t half-width of
≈ 0.48 s, so "equivalent" (both 90 % intervals inside ±0.5 s) is reachable only if the mean is ≈ 0. A single cliff collapse
can push the SE to ~3 s (S1 in notes/49). Add to §4:
> "At the precision seen in notes/49 (SE ≈ 0.3 s), 'equivalent' needs a mean near 0. A non-significant result will usually
> be 'inconclusive', and then the inconclusive sentence is used, never 'level'."

### S4 — Compute and launch
- **Wall: request `-t 04:00:00`** (the interactive QOS maximum) instead of 3 h. Several things are unmeasured: TRUSS72/25
  times (the 0.5×/0.2× factors are guesses), contention at NPAR 96 (the smoke ran ≈ 14 processes per node), and the
  heavy-tailed run times of the named family (notes/37: 3–20× the estimate). Runs cut by the wall limit are the slowest
  ones, which makes them missing not at random. The extra hour costs nothing within the QOS.
- **BtR memory.** 40 × 8.0 GB = 320 GB is the single-seed peak, and all 40 TRUSS120 BtR runs start together (lines are
  ordered slowest first). That leaves ≈ 1.5× headroom on a ~490 GB usable node. Either use **NPAR = 32** (256 GB,
  ≈ 1.9×), or use the 4th node the QOS allows: split `N1_btr.tasks` into TRUSS120 (40 lines) and TRUSS72+25 (80 lines) on
  two nodes. I prefer the 4th node, since it keeps the wall time low.
- **Concurrent steps on node 3.** Two `srun` steps on one node may serialise or stall with "step creation temporarily
  disabled" unless CPUs and memory are split (`--exact -c 64 --mem=…`) or `--overlap` is used. Simpler: one `srun -N1 -n1`
  on node 3 that runs `bash -c 'NPAR=40 node_run.sh …N3a… & NPAR=80 node_run.sh …N3b… & wait'`.
- **Theiner packing.** Clarify "room for 4×": packing at 3.1 GB per run is ≈ 4.8× its TRUSS120 peak (0.64 GB). Node 3
  totals ≈ 280 GB, which is ≈ 1.75× headroom on that packing. This is fine, because the notes/37 OOMs were native d = 4,
  target_then_min/priority (here Chebyshev, d ≥ 25; notes/32 measured ≤ 0.92 GB at d = 20–50).
- **Cache integrity under concurrent warm-ups.** Steps N1, N2 and N3a run warm-ups concurrently from the *same* resid copy,
  so add: "sha256 of `pmpbo/data/*.json` of both copies recorded before launch and after. Any change voids the block."
- The rerun allocation needs a wall limit and NPAR: "≤ 4 h, NPAR ≤ 32".

### S5 — Save the check outputs before freezing
`check_cells.py` and `compare_repro.py` printed their results, but no output file exists in `drivers/truss_simbase/`. Rerun
both with `| tee drivers/truss_simbase/{check_cells_<copy>,compare_repro}.out` (read-only, a few minutes), and cite the
files. My independent check (§A) agrees for 2/6 cells directly and for all 6 by code and cache identity. A cheap extra check:
reproduce one **lifted d = 50** log for `residual_two_phase_lin` (`v5_heldout_knownS_baselines`, RE33 L50 s0) and for
`theiner_ar1_lin` (`v5_named`). The engine files under the resid copy (`laplace.py`, `methods/{core,v2}.py`) differ
additively from the 86f912d7 copy, and native d = 4 does not exercise the high-d paths.

### S6 — The note says nothing is "chosen here"; some arm choices are, so give reasons
Replace "Nothing in the baselines (arm, code, setting, guessed trade-off) is chosen here" with:
> "No code, setting or guessed trade-off is chosen here. The arm list is: B2 = round-2 BtR (M2 reasons). The following are
> excluded: `residual_two_phase_cheb` (on these Chebyshev tasks it is the true g up to smoothing, i.e. ≈ R1); `_eubo`,
> `_wlin`, `_sched` (sensitivity variants, never primary anywhere); BOAP (behind ours by +11 to +22 s on every lifted
> setting, notes/37 §5; structurally cannot model a); all told-S arms (different information setting)."

### S7 — Count schema
Theiner logs use `counts = {S, O, D}`, the others `{N_S, N_O, N_D}`. R3 logs carry only `regret`, with no split. The
analysis script must map both schemas. Write this into §5 so that a schema mismatch is not "a code fault: void".

---

## OK (checked, no change needed)

- **Primary/sidedness/Holm.** Two-sided exact Wilcoxon fits a test whose author expects the baselines to be ahead. Holm over
  {H1, H2, H3} with the step-down formula written correctly, and with incomplete tests entered at p = 1, is sound. H1 leads
  the text and is not a gatekeeper. That is acceptable because Holm covers all three.
- **Structure weighting.** It is as in notes/47 §5. With exactly 2 cells per structure it equals the plain 6-cell mean;
  stating it this way is harmless.
- **Classification** is exhaustive and mutually exclusive: better / worse / equivalent / mixed / inconclusive / incomplete.
  The margin is 0.5 s (the notes/47 minimum effect). The ≥ 4/6 cells and LOSO conditions are symmetric for better/worse.
- **Missing data**: complete-case by seed and per test; >2 dropped seeds → incomplete; MNAR bounds that must agree (after
  S2); one rerun pass; no interim reading. All sound.
- **Disclosure** that the PM-PBO-SD results (and the lifted not-told hybrid results) are known is present and explicit. The
  dev-seed-0 smoke is outside seeds 10–29. An independent analyst writes the script before opening any result.
- **Simulation budgets** match: N_S = 102/196/292 for the baselines vs 102/196/290–292 for PM-PBO-SD (confirmed in logs).
  The BtR human budget is 20 O + 80 D = 100.
- **Guessed trade-off**: the identical function and normalisation, fixed in round 1 (see S1).
- **Theiner**: the same not-told arms (`theiner_ar1_lin/_trueg`, hash 2def10121bfe58ae) as on the lifted cells.
- **Compute estimate** (≈ 150 process-hours) is arithmetically right. N2 (96 × 3.1 GB) and node 3 are safe in memory.
