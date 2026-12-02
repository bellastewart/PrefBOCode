# 50 — Adversarial review of the truss confirmatory analysis (notes/49) (2026-12-01)

Reviewer independent of notes/49 and of `analysis/analyse_truss_conf.py` (not read beyond a grep for the test call;
not reused). No runs, no code changes, nothing deleted, no external contact.

Own scripts and outputs (read the 720 JSONs directly):
- `analysis/truss_conf_review/review_recompute.py` → `review_recompute.out` (validity, arm identity, primary, S1,
  criteria 1–5, n = 20, descriptive, `ours_v3_knownS` D)
- `analysis/truss_conf_review/review_cap.py` → `review_cap.out` (runs above cube centre; capped sensitivity)
- `analysis/truss_conf_review/review_desc.py` → `review_desc.out` (best-PBO comparison, R/H splits, n = 20 per cell,
  exploratory S1 without seed 20)

## Findings

**1. OK: the frozen file and the timeline.**
- `notes/47` sha256 = `d2681f8d…882384`. It matches the brief and the `.sha256` file.
- notes/47: mtime 23:15:16, ctime 23:15:19.45 (the chmod to `r--r-----`); no later change.
- `.sha256` written at 23:15:19.
- Screening job 62343797: 23:15:25–23:18:31. `screen_rows.json` was written at 23:18:26, and its sha256 matches notes/48.
- Task files written at 23:18:51.
- sacct gives job 62344020 as Start 23:19:13, End 00:13:59.
- So the pre-registration was frozen 4 min before the first method run. λ was fixed in `screen_rows.json` and in the task
  files before that run.
- The wrapper (`3b5615fc…`) and `make_tasks.py` (`4f5d6664…`) hashes match notes/47.

**2. OK: code identity and the working copy.**
- `code_version()` = 9f44b6cd13255cf5 for both the snapshot and the working copy. Every one of the 720 logs carries
  that hash.
- `diff -rq --exclude=__pycache__` of snapshot vs copy finds only `pmpbo/data/{optima,refs,task_stats}.json`. In each,
  only keys were added: 6, 3 and 3 keys, all for the three new member sets. No existing key was changed or removed.
- The cache files were last written 23:17–23:18, during screening, and not during the method runs.
- Minor point (CONCERN-level wording only): notes/47 §1 calls the snapshot "read-only". Its permissions are
  `rw-rw----`. Its data mtimes (19:40–19:53) and its code hash show it was not written.

**3. OK: validity and missing data.**
- 720/720 JSONs. 20 per (cell, arm) for all 36 pairs. Seeds 10–29.
- CLI method, seed, budget 100, `held_back none`, `threads 1` all match.
- Checkpoints are n_human 10…100, and final.regret equals the checkpoint-100 regret.
- No seed is dropped from either test.

**4. OK: arm identity.**
- The method config of each arm is a single value, byte-identical to the same arm's config in the discovery runs
  (`v5_bopeprobs_C`, seeds 0–9).
- `ka_known_S` is False for `sdc`, `pbo_v3` and `pbo_v2_beta1`, and True for the three told-S arms.
- I checked zero outcome comparisons in three independent ways: `counts.N_O`, `action_split.O`, and query types in the
  `queries` list. Over all 240 runs of `sdc` / `sdc_knownS` the query types are only S and D (N_O = 0 at every
  checkpoint).
- `ours_v3_knownS` has 3,392 O queries, as intended.
- In code, `a_coords` reaches a method only via `ka_known_S` (`methods/v2.py` l.147, 182).
- Within each cell, `u_opt` and `noise_scale_s` take one value across all 120 runs.
- The R-cell `u_opt` and s equal those of the discovery runs. The H-cell `u_opt` equals the working copy's `optima.json`.

**5. OK: freshness.**
- Outside `v5_truss_conf`, no file under `/pscratch/sd/i/istewart` or `~/` named `TRUSS*` has seed ≥ 10.
- R-cell shorts (`de7e12`, `7a4185`, `254d3c`) appear elsewhere only with seeds 0–9: `v5_bopeprobs_C`, `truss_diag`,
  and `warm_Q8/Q9/Qa`.
- H-cell shorts (`121ee4`, `6c0a38`, `05db47`) appear only in `warm_trconf_N*` (`pbo_v2_beta1`, seed 0, b5; allowed by
  §4 and not analysed).
- The member sets 9 11 13 / 16 18 22 / 60 61 62 appear in no other snapshot's or work copy's cache, and in no task file
  other than this block's.
- The member sets were fixed by rule in notes/45 (23:03), before screening.

**6. OK: screening honesty, including the failed near-maximiser check.**
- All three H rows have `matched: true` (cost 10.00 / 10.09 / 10.03 s).
- The only failed check in each row is "min cost over near-maximisers >= 3 s". This is inside the allowed set of
  notes/47 §3.
- The other checks all hold:
  - corner 17.8 / 15.2 / 15.3 s, each ≥ 4 s (bound only);
  - sd(U)/s 10.4 / 14.4 / 5.0;
  - uopt_check ≤ 0.01 (all are ≤ 0, so the cached optimum was not beaten; notes/49 §5 reads the sign correctly).
- The R cells were admitted under the same rule with the same failure (TRUSS72-R and TRUSS120-R; `rows_C1/C2.json`).
- No fallback was screened, so there was no choice to make.

**7. CONCERN (interpretation; the verdict is unaffected): what the near-maximiser failure means.**
- `cost_min_s` is below 3 s on 5 of 6 cells, including all three H cells. It is about 0 on four of them (TRUSS72-R/H
  and TRUSS120-R/H) and 2.27 s on TRUSS25-H; only TRUSS25-R passes (5.58 s). Some near-maximisers of g alone are also
  near-optimal for U, so the unmeasured part is not separated from g's own optimum set.
- This is allowed, and `sdc` ends at 3.7–5.9 s, well below the 10 s cost of the g-optimum. So it is not just optimising
  g.
- But the paper should not explain the advantage as "learning the unmeasured preference". The registered sentence says
  only "simulator + design comparisons … ahead", which is fine.
- The simulator arm also makes about 196 simulator queries per run that the PBO baselines do not. The budget is
  comparisons only, and the sentence names the simulator, so this is acceptable.

**8. OK: the primary test, recomputed.**
- With `wilcoxon(alternative='greater', method='exact', zero_method='wilcox')` on the structure-weighted per-seed means
  (weight 1/3 per structure; mean over R and H inside each structure):
  - P1 = +1.984 ± 0.288 s, 20/20 seeds > 0, p = 9.54e-7.
  - P2 = +0.942 ± 0.271 s, 15/20 seeds > 0, p = 0.001356.
  - t95 [+0.37, +1.51]; HL +0.914.
- Primary p = max = 0.001356.
- Holm: the smaller p (primary) is compared with 0.025 and rejects. Adjusted p: primary 0.0027, S1 max(0.0027, 0.0884)
  = 0.0884.
- Criteria:
  - C1 PASS.
  - C2 PASS.
  - C3: Δ1 and Δ2 > 0 in 6/6 cells (≥ ⌈12/3⌉ = 4). PASS.
  - C4: R-only Δ2 +0.943, H-only Δ2 +0.941. PASS.
  - C5: leaving out TRUSS25 / TRUSS72 / TRUSS120 gives Δ2 +1.081 / +1.064 / +0.679. PASS.
- Every number in notes/49 §1 matches to the digits shown. Robustness, not registered: sign test p 0.021; one-sided
  t-test p 0.0013.

**9. OK: S1, recomputed.**
- (a) p 0.0884, Holm 0.0884 > 0.05: FAIL.
- (b) mean −2.038 ± 2.876 s: FAIL.
- (c) structure means +1.355 / −8.124 / +0.656, so 2 of 3 > 0: PASS. TRUSS72 must be named.
- (d) R +1.155, H −5.230: FAIL.
- S1 FAIL. The outcome is **P-pass + M4**, the correct category of notes/47 §7. notes/49 §2 matches.

**10. CONCERN: notes/49 understates how often the told-S composite failed.**
- notes/49 describes "one cliff-type collapse" plus "smaller late jumps".
- In fact `sdc_knownS` ended **worse than the cube centre in 5 of 120 runs, in 4 of 6 cells**:
  - TRUSS72-H s20 at 332.8 s (centre 17.4);
  - TRUSS72-H s25 at 46.3 s;
  - TRUSS25-H s11 at 22.7 s (centre 14.3);
  - TRUSS120-R s21 at 18.1 s (centre 16.8);
  - TRUSS72-R s14 at 14.9 s (centre 12.1).
- `pbo_v3_knownS` and the not-told `sdc` did this in 0/120 runs.
- notes/49 §4 says "only the one collapse moves" the capped value. That is wrong as worded: capping touches all 5 runs.
  The capped value itself is right: P^S +0.936 ± 0.385, unadjusted p 0.022.
- The M4 [values] and the paper should say "5/120 told-S composite runs ended worse than the cube centre (one at
  333 s)", not "one collapse".

**11. CONCERN: be honest in both directions about how fragile S1 is.**
- Dropping seed 20 is exploratory and not allowed; the run is valid, with N_O = 0. Without it, S1 would meet all four
  conditions:
  - p 0.030 (Holm 0.030 ≤ 0.05);
  - mean +0.79;
  - structures +1.39 / +0.03 / +0.95;
  - R +1.31, H +0.28.
- So the S1 failure turns on one run. That run is a real failure of the method (worse than the trivial centre by
  20×), and four more runs also ended above the centre.
- notes/49 says "on the Holm p it would fail even without the mean criterion". That is true, but it can be read as a
  robust failure. Even without seed 20, TRUSS72's ΔS is only +0.03, and the per-cell medians are positive everywhere.
- Suggested wording for the paper: told S, the composite is usually ahead (median +1.45, 15/20 seeds), but it is
  unstable late in the run on these trusses, and the registered test fails. Do not rescue it, and do not describe it as
  "clearly worse".

**12. OK, with one wording CONCERN: the P-pass sentence.**
- X ± SE = 1.98 ± 0.29 and Y ± SE = 0.94 ± 0.27 are correct (SE over the 20 per-seed structure-weighted values).
- Z = 15 is correct and the conservative choice. It is the seeds with P2 > 0, and also the seeds with both P1 and P2
  > 0.
- `pbo_v2_beta1` is indeed "the stronger one": it has lower mean regret than `pbo_v3` in all 6 cells.
- "Not at 20" holds: at n = 20, P1 +0.34 ± 0.49 and P2 −0.01 ± 0.43. At n = 20, TRUSS120 has Δ1 and Δ2 < 0 in both cells.
- The optional suffix is allowed: Δ vs `pbo_v3_knownS` is +1.165 ± 0.262, 16/20 seeds, > 0 in all 6 cells. TRUSS72-H
  is only +0.12, which is worth saying in the table.
- Wording concern: "(n = 20)" in "on fresh seeds (n = 20)" sits next to "not at 20 [comparisons]" and invites
  confusion. Clarify to "(20 seeds)" and state "ahead of both in 15/20 seeds (of the matched one in 20/20)". This is a
  clarification, not a change of claim.
- Nothing in the sentence is stronger than the data.
- Context worth showing with the discovery seeds: the confirmatory effects are about 65–75 % of the in-sample ones
  (P1 +1.98 vs +2.66; P2 +0.94 vs +1.47). This is the usual regression from post-hoc selection, and the power table
  covered it (f ≈ 0.64).

**13. OK: the M4 sentence is selected correctly.**
- It must go in the abstract-level summary of the truss block (notes/47 §7). Its [values] are correct.
- Amend [values] as in finding 10. Add that the TRUSS72 and H means are driven by the 333 s run (cell medians
  +1.06 / +1.64).

**14. OK, with a CONCERN: `ours_v3_knownS` and how the exploratory items are labelled.**
- D values reproduce:
  - TRUSS72-R mean −94.71, median −66.97;
  - TRUSS72-H mean −83.31, median −27.35;
  - structure medians of the per-seed structure means +2.48 / −100.24 / −3.93.
- Under the alternative "median over pooled runs" reading, the medians are +2.63 / −35.5 / −3.35. Either way D < 0 on
  2/3 structures, so "replicates" is right under the registered rule.
- `ours_v3_knownS` ends above the cube centre in 37/120 runs (TRUSS72 30/40; TRUSS120-H 7/20).
- Concern: on TRUSS120, D ≈ −4 s is a loss, not a cliff. notes/49 §5 calls the whole pattern "the known cliff failure
  (notes/40–42)". That cause has not been diagnosed on these runs, so it is an attribution and should be labelled
  exploratory. Say "replicates (median D < 0 on 2/3 structures; cliff-scale only on TRUSS72)".
- The `sdc_knownS` late-instability note is correctly in §6 as exploratory, with no claim. Its trajectory figures
  (s20: 14.7 → 11.6 → 35.2 → 332.8 s; regret_gh 332.7, regret_a 0.13) are verified.

**15. CONCERN (cannot be verified): when the analysis script was written.**
- The script's mtime is 00:16:49, after the runs ended at 00:13:59. Its sha256 (`6a95c270…`) matches notes/49. There is
  no way to verify "written before results were opened".
- This does not matter in practice: the frozen analysis leaves no free choices, and my independent script reproduces
  every confirmatory number.
- Separately, notes/48 claims "No method run … existed when this note was written", but its mtime is 00:14:11, after the
  runs ended, because the launch record was appended then. The screening rows and λ are independently pinned by the
  timestamps and hashes of `screen_rows.json` and the task files (finding 1). Reword it to "§§ Screening–Task files
  written before launch".

**16. OK: other descriptive values.**
- `sdc` vs per-cell best PBO: +0.750 ± 0.265, 13/20 seeds. The best arm is `pbo_v2_beta1` on TRUSS25-R/H and
  TRUSS72-R, and `pbo_v3_knownS` elsewhere. > 0 in all 6 cells.
- R-only / H-only P1 +2.20 / +1.77.
- No negative regret; the minimum is 1.15 s. The `sdc` maximum is 10.75 s.
- The mean-regret table matches. Differences of 0.01 are rounding of values like 4.505.

## No CONFIRMED-ERROR found
Every registered verdict reproduces independently. Findings 10 (understated count, and an inaccurate "only the one
collapse" sentence), 14 (cliff attribution) and 15 (note wording) are corrections of wording or description. None
changes a verdict.

## Bottom line
**Usable, with corrections.**
- The registered outcome **P-pass + M4** is correct and robust: primary Holm p 0.0027, all five criteria pass, and the
  sign and t tests agree.
- Before the paper:
  1. Replace "one collapse" by "5/120 told-S composite runs ended worse than the cube centre (one at 333 s)" in the M4
     [values] and in notes/49 §4–5.
  2. Note that the S1 failure turns on one valid run, and do not rescue it.
  3. Clarify "(n = 20)" to "(20 seeds)" and give both seed counts.
  4. Label the `ours_v3_knownS` "known cliff failure" attribution as exploratory.
  5. Do not frame the primary advantage as learning the unmeasured preference: the near-maximiser check failed on
     5/6 cells.
