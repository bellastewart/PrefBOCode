# 71 — Analysis: simple simulator baselines on the confirmatory truss cells (per notes/67 FROZEN) (2026-12-01)

Analyst: an independent agent, not the author of notes/67 or of any method. I made no edits to code, snapshots or results. I ran
no runs and contacted no one. I wrote the analysis script before I opened any baseline result value. Before that I read only
the schemas of the comparator logs and the dev-seed-0 smoke logs (field names, counts and hashes). I recorded the script's
sha256 and ran it once on the complete set. Anything after that one run is labelled EXPLORATORY.

- Pre-registration: `notes/67_prereg_truss_simbaselines_FROZEN.md`. sha256 = `ef0b4355c63172f16cb1dac3be26923256c6fac4c60dd35a0c2f796380da2fd2`, which **matches**.
- Script: `analysis/analyse_truss_simbase.py`, sha256 `892758177adbe28ee40af3af0d4383e39d20fb4ee3d4ddd651cd52e392d89213`
  (also in `analysis/truss_simbase_out/script.sha256`). It reads the JSONs directly.
- Output: `analysis/truss_simbase_out/report.txt` (459 lines, empty stderr). Environment: `envs/prefbo`, scipy 1.18.1.

## 0. Reconciliation, pairing, validity

| check | result |
| --- | --- |
| Task files | 720 lines (N1 120, N2 240, N3a 120, N3b 240) = 6 arms × 6 cells × seeds 10–29, each once. All flags match §3. One `--out` dir. |
| Results vs tasks | 720/720 present; 0 missing; 0 without a task; 0 duplicates |
| Failures | 0 `.failed` files. 0 `FAILED:`/`Killed`/oom lines in `slurm_logs/simb_*_62357905.{log,runs.err}`. No rerun was needed. |
| Comparator | 120 `sim_design_composite_v3` logs in `v5_truss_conf`, hash 9f44b6cd13255cf5, all valid. Cell means 3.66–5.85 s, as in notes/49. |
| Pairing | For each cell, `task_key`, `u_opt`, `s`, `refs.s` and `x_opt` are bit-identical across all 140 runs (6 baseline arms + SD), so they agree across both directories |
| Hashes | B1, B2, R1, R3: e679bc7ecea83808. B3, R2: 8f7ab65da6dee973. All 720 runs match; no run is voided. |
| Budget/CLI | budget 100, last checkpoint `n_human` = 100, and CLI method and seed match in 840/840 runs. final.regret = the checkpoint-100 regret. The R3 checkpoints are flat. |
| Counts (mapped) | B1, B3, R1, R2: N_O 0, N_D 100. B2: 20/80. R3: 0/0. N_S = 102/196/292 for every baseline run. SD: 102/196/290–292. All as registered. |
| Data caches | sha256 before launch = after (`data_sha256_after_62357905.txt`) = now, for both copies |

Complete-case seeds per test: 20/20 for H1, H2 and H3. **No seed was dropped, so the missing-data/imputation rule does not
apply.** No test is incomplete.

## 1. Registered tests (n = 100 comparisons)

P_B,j is the structure-weighted mean of Δ = regret(B) − regret(SD), in s. A positive value means PM-PBO-SD is better. Each
test is a two-sided exact Wilcoxon over 20 seeds, with Holm correction over {H1, H2, H3}.

| test | mean P ± SE | t95 / t90 | HL [exact 95 %] [90 %] | seeds P>0 | raw p | Holm p |
| --- | --- | --- | --- | --- | --- | --- |
| H1 vs B1 `residual_two_phase_lin` | **+4.153 ± 0.485** | [+3.14, +5.17] / [+3.31, +4.99] | +4.11 [+3.14, +5.10] [+3.33, +4.89] | 20/20 | 1.9e-6 | **5.7e-6** |
| H2 vs B2 `bope_then_refine` | **−1.096 ± 0.225** | [−1.57, −0.63] / [−1.49, −0.71] | −1.24 [−1.59, −0.64] [−1.52, −0.79] | 3/20 | 3.9e-4 | **3.9e-4** |
| H3 vs B3 `theiner_ar1_lin` | **+9.302 ± 2.194** | [+4.71, +13.90] / [+5.51, +13.10] | +7.71 [+5.45, +9.61] [+5.66, +9.08] | 20/20 | 1.9e-6 | **5.7e-6** |

Classification criteria (margin 0.5 s):

| | (i) Holm p ≤ .05, sign | (ii) mean ≥ 0.5 in the direction | (iii) cells in the direction ≥ 4/6 | (iv) LOSO all in the direction (without T25 / T72 / T120) | **class** |
| --- | --- | --- | --- | --- | --- |
| H1 | PASS (+) | PASS (+4.15) | PASS (4/6: T72-R, T72-H, T120-R, T120-H) | PASS (+6.65 / +5.76 / **+0.048**) | **SD better** |
| H2 | PASS (−) | PASS (−1.10) | PASS (0/6 > 0; 6/6 < 0) | PASS (−0.99 / −1.10 / −1.20) | **SD worse** |
| H3 | PASS (+) | PASS (+9.30) | PASS (6/6) | PASS (+13.67 / +4.58 / +9.65) | **SD better** |

Equivalence fails for all three, because adj p ≤ 0.05.

**Verdicts: H1 SD better (PASS). H2 SD worse: BOPE-then-refine is ahead of PM-PBO-SD. H3 SD better (PASS).**

Per-cell mean Δ (SD wins/20):

| cell | B1 | B2 | B3 | R1 | R2 | R3 |
| --- | --- | --- | --- | --- | --- | --- |
| T25-R | −1.04 (3) | −1.04 (4) | +0.55 (11) | −1.11 (3) | +1.43 (16) | +3.83 (16) |
| T25-H | −0.64 (8) | −1.57 (5) | +0.57 (11) | −1.74 (2) | +2.35 (15) | +9.39 (19) |
| T72-R | +1.35 (15) | −0.64 (5) | +16.83 (19) | −0.90 (4) | +3.92 (12) | +2.67 (16) |
| T72-H | +0.52 (13) | −1.54 (4) | +20.65 (19) | −1.25 (5) | +8.64 (15) | +4.75 (18) |
| T120-R | +11.36 (20) | −0.85 (7) | +10.05 (20) | +0.16 (9) | +6.89 (19) | +6.68 (14) |
| T120-H | +13.36 (20) | −0.94 (7) | +7.16 (20) | −0.21 (9) | +5.35 (19) | +0.40 (9) |
| R-only / H-only | +3.89 / +4.42 | −0.84 / −1.35 | +9.14 / +9.46 | −0.62 / −1.07 | +4.08 / +5.45 | +4.39 / +4.85 |
| LOSO (−T25/−T72/−T120) | +6.65/+5.76/+0.05 | −0.99/−1.10/−1.20 | +13.67/+4.58/+9.65 | −0.55/−0.72/−1.25 | +6.20/+4.00/+4.08 | +3.62/+5.07/+5.16 |

References at n = 100. These are descriptive only and none is tested:

| arm | mean P ± SE | SD ahead |
| --- | --- | --- |
| R1 (true-g hybrid) | **−0.841 ± 0.224** | 4/20 |
| R2 (true-g Theiner) | +4.763 ± 0.719 | 19/20 |
| R3 (fixed-weight MOBO) | +4.619 ± 0.396 | 20/20 |

Oracle-clause selector: mean Δ_R1 = −0.84 < −0.5, so **clause A** applies (R1 is ahead; R3 is not).

## 2. Selected pre-written sentences (verbatim from notes/67 §7, with values filled in)

Context sentence, every outcome:
> "On the same six confirmatory truss cells and seeds (10–29), we also ran simple simulator baselines, all frozen before any
> truss data existed and none told which members carry the unmeasured part: the proxy-plus-residual hybrid with a guessed
> equal-weight linear trade-off and Theiner et al.'s AR1 model with the same guess (both as run, not told, on the lifted
> problems), and BOPE-then-refine in its not-told form (the round-2 arm, previously run only on the native problems; the
> lifted-problem BtR was told the members). As references we report the first two with the true trade-off (oracle) and
> BO of the simulated outcomes under a fixed equal-weight Chebyshev scalarisation with no human. PM-PBO-SD's results on
> these cells were already known when this comparison was registered; the baselines' were not."

H1, SD better, with oracle clause A (the hybrid):
> "PM-PBO-SD ended ahead of the guessed-trade-off simulator hybrid after 100 comparisons, by 4.15 ± 0.49 s
> (20/20 seeds; Holm-adjusted p = 5.7 × 10⁻⁶), on at least four of six cells and with any one truss left out. The confirmatory
> truss advantage is therefore not explained by using the simulator with a guessed trade-off." "Given the true trade-off, the hybrid
> ended ahead of PM-PBO-SD (0.84 ± 0.22 s), so on the trusses the advantage lies in learning the trade-off, not in a better
> use of the simulator."

H2, SD worse:
> "BOPE-then-refine was ahead of it (1.10 ± 0.23 s, Holm-adjusted p = 3.9 × 10⁻⁴)."

H3, SD better:
> "It was also ahead of Theiner et al.'s AR1 model with the guessed trade-off (9.30 ± 2.19 s, Holm-adjusted p = 5.7 × 10⁻⁶)."

Combined outcome ("H1 SD better, H2 or H3 not"). The phrase "simple simulator baselines" must not be used as a group claim:
> "On the trusses, PM-PBO-SD beat preference-only BO and the guessed-trade-off hybrid, but not BOPE-then-refine (SD worse)."

References (every outcome):
> "Given the true trade-off (an oracle), proxy-plus-residual and Theiner's model ended at 3.85 and 9.45 s against
> PM-PBO-SD's 4.69 s (paired Δ = −0.84 ± 0.22 and +4.76 ± 0.72 s; PM-PBO-SD ahead in 4/20 and 19/20 seeds); BO on the simulated
> outcomes with an equal-weight Chebyshev scalarisation and no human (≈ the true g, ignoring the unmeasured part) ended
> at 9.31 s (paired Δ = +4.62 ± 0.40 s; 20/20)."

Levels are structure-weighted mean regret in s. The other levels are B1 8.84, B2 3.60 and B3 13.99.

The n = 20 values are mandatory beside the claim (descriptive only):

| arm | mean P at n = 20 | SD ahead |
| --- | --- | --- |
| B1 | +7.27 ± 1.07 | 20/20 |
| B2 | +8.19 ± 3.84 | 15/20 |
| B3 | +14.63 ± 4.41 | 19/20 |
| R1 | −3.33 ± 0.46 | 1/20 |
| R2 | +3.13 ± 1.59 | 14/20 |
| R3 | −0.01 ± 0.40 | 14/20 |

At n = 20, B2 has asked only its 20 outcome comparisons and no design comparison yet (N_D = 0), so its n = 20 value is the
recommendation made before refinement.

Scope, as required by §7: "at 100 comparisons", inference across seeds on these three trusses only, and no claim about other
structures, load cases, utilities or budgets.

## 3. Other registered descriptives (§5)

- **Capped at cube-centre regret** (n = 100), P mean ± SE:
  - B1 +2.68 ± 0.25 (20/20)
  - B2 −1.10 ± 0.23 (unchanged)
  - B3 +5.04 ± 0.31 (20/20)
  - R1 −0.84 ± 0.22 (unchanged)
  - R2 +3.73 ± 0.49
  - R3 +3.71 ± 0.37

  Every direction survives the cap. B1's capped LOSO without TRUSS120 is still only +0.05.
- **Regret split**, g∘h part / a part, mean s, cells in order T25-R, T25-H, T72-R, T72-H, T120-R, T120-H:

  | arm | T25-R | T25-H | T72-R | T72-H | T120-R | T120-H |
  | --- | --- | --- | --- | --- | --- | --- |
  | SD | 3.7/0.8 | 4.6/0.3 | 3.1/0.6 | 3.5/0.5 | 4.9/0.9 | 4.4/0.9 |
  | B1 | 3.1/0.4 | 4.0/0.3 | 4.2/0.8 | 4.0/0.5 | **15.1/2.1** | **15.8/2.8** |
  | B2 | 3.1/0.4 | 2.9/0.4 | 2.2/0.9 | 2.2/0.3 | 4.1/0.9 | 3.1/1.2 |
  | B3 | 4.1/1.0 | 4.2/1.3 | **15.4/5.1** | **17.8/6.8** | 12.0/4.0 | 11.0/1.4 |
  | R1 | 3.0/0.4 | 2.9/0.2 | 2.1/0.6 | 2.5/0.3 | 5.1/0.9 | 4.1/1.0 |
  | R2 | 4.5/1.4 | 4.0/3.2 | 5.4/2.2 | 7.9/4.8 | 11.2/1.6 | 9.3/1.3 |

  R3 logs no split. The baselines' losses are mainly in the g∘h part, i.e. the wrong trade-off or poor optimisation. They
  are not mainly due to a.
- **Mean regret table, all 12 arms × 6 cells:** the full table is in report.txt lines 354–368. The SD and notes/49 rows reproduce
  notes/49 exactly.
- **Lifted counterparts** (other study, d = 50, 10 seeds; not pooled):

  | arm | lifted, not told S | trusses |
  | --- | --- | --- |
  | B1 | SD − B1 = +1.78 ± 0.22 (SD behind) | −4.15 ± 0.49 (SD ahead) |
  | R1 | SD − R1 = +2.23 ± 0.27 | +0.84 ± 0.22 (SD still behind, by less) |
  | B3 | level 8.94 vs SD 4.37, unpaired (notes/37 / notes/56) | SD ahead by 9.30 |
  | R2 | level 8.17 vs SD 4.37, unpaired | SD ahead by 4.76 |

  B2 and R3 have no counterpart.

## 4. EXPLORATORY (not registered; for context only)

- **The pre-stated TRUSS72 cliff expectation for B1 was wrong.** notes/67 expected B1 to do worst on TRUSS72. In fact:
  - B1 ranks 4th of 7 on TRUSS72 (4.79 s vs SD 3.85) and has no run above the cube-centre regret there.
  - B1's collapse is on **TRUSS120**: 17.9 s, last of 7. 20/20 TRUSS120-H runs and 7/20 TRUSS120-R runs are above the centre.
  - The cliff behaviour on TRUSS72 appears instead in **Theiner-lin (B3)**: 16/40 runs above the centre, maximum 142 s and
    139 s. It also appears more mildly in Theiner-trueg (9/40).
  - In the recommended designs, the fraction of coordinates near the lower bound is 0.31–0.32 for B3, against 0.11–0.15 for
    SD and B1.
- **H1 rests on TRUSS120.** On TRUSS25, B1 is ahead of SD (−0.84 ± 0.34; SD wins 6/20 seeds). On TRUSS72, SD is ahead by only
  +0.94 ± 0.43. Leaving TRUSS120 out gives a structure-weighted mean of **+0.048 s**, which passes criterion (iv) by a hair.
  The "with any one truss left out" wording is literally licensed, but on TRUSS25+72 alone the two arms are level.
- **Rank by structure**, mean regret (s):

  | structure | best | second | third |
  | --- | --- | --- | --- |
  | T25 | R1 3.26 | B2 3.37 | B1 3.84 (SD 4th, 4.68) |
  | T72 | B2 2.76 | R1 2.77 | SD 3.85 |
  | T120 | B2 4.65 | R1 5.52 | SD 5.54 |

  BtR is first or second everywhere.
- **BtR vs the true-g hybrid**, computed after the registered run: B2 − R1 = −0.26 ± 0.27 s, 7/20 seeds positive, two-sided
  exact p = 0.19. BOPE's 20 outcome comparisons recovered a trade-off about as good as the true one on these 3-outcome
  Chebyshev tasks. The §0 disclosure ("20 outcome comparisons may be too few … can only favour PM-PBO-SD") did not hold.
- R3 (no human, ≈ true g, ignoring a) is behind SD by 4.6 s at n = 100, but is level with SD at n = 20 (−0.01 ± 0.40).

## 5. Anomalies and flags

1. B3 `theiner_ar1_lin` has TRUSS72 regrets above 3× the centre regret (142 s on T72-R, 139 s on T72-H). It is a real cliff
   collapse in valid runs, not a code fault: hash, counts and budget are all correct. It inflates H3's SE (2.19). The capped
   value, +5.04 ± 0.31, gives the same class.
2. SD's N_S is 290 instead of 292 in some TRUSS120 runs. This was known and disclosed in §2, and it is not a void criterion.
3. The after-runs cache-hash file is named `data_sha256_after_62357905.txt`. It equals the before-launch record.
4. No missing, voided or rerun runs, no negative regrets below −0.01 s, and no pairing mismatch.
5. Interpretive flag, not a protocol issue. B2 spends 20 of its 100 human queries as outcome comparisons, and §2 counts these
   1:1 with design comparisons. Any paper text should say that BtR's win is at equal query count, not at equal query type or
   cost.
