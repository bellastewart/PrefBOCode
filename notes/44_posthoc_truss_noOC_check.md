# 44 — Independent check of notes/43 finding 4: simulator arms without outcome comparisons vs preference-only BO on the trusses (2026-11-30)

Verifier: independent and skeptical. I did not write notes/33, 36 or 39–43, and I tried to refute the claim. Nothing in
`code/`, the snapshots, the results or earlier notes was changed. I contacted nobody. Compute: about 3 s of login-node
CPU, reading JSONs only.

**Scripts** (in `analysis/posthoc_truss/`; neither uses summarize_v2, compact_tables or cost_table):
- `load.py` reads every result JSON in `v5_bopeprobs_C`, `v5_bopeprobs_B`, `v5_heldout_knownS` and `v5_breadth_knownS`
  (4,520 runs) and writes `runs_posthoc.csv`. That file has the regret in s at n = 20, 50 and 100, plus N_S, N_O and N_D.
- `stats.py` writes `stats.out` (every number below) and `comparisons.csv` (all 378 tests looked at).

**Conventions**
- Δ = regret(comparator) − regret(arm), in noise scales s. **Δ > 0 means the arm is better.**
- Seeds are paired. Values are mean ± SE over 10 seeds.
- Wins are counted as (arm better / worse).
- pW is the exact one-sided Wilcoxon p, computed by full enumeration (minimum 1/1024 = 0.00098). pSign is the exact sign-test p.
- "POOL3" is the registered pool: per-seed mean over TRUSS25, TRUSS72 and TRUSS120 with Chebyshev g. "POOL5" adds the
  grouped cells 25g and 72g. "ttm" is the two secondary target_then_min cells.
- The two budgets are n = 20 and n = 100 comparisons. These are the two budgets the paper reports, and both are
  checkpoints in every log.

**Reconciliation**
- All 630 block-C runs match `analysis/bopeprobs_out/runs.csv`: max relative difference 5e-6, which is CSV rounding.
- The checkpoint at n = 100 equals `final` in every run.
- Within each cell there is one value of s.
- Every block-C run carries code hash `9f44b6cd13255cf5`; every held-out run carries `e450d3c649c72ddc`.

---

## 1. Which arms qualify? The referee's arm list is wrong

The labels in notes/43 do not match the logs. I counted the outcome comparisons actually asked (N_O) in every truss log:

| arm | told S? | simulator | N_O per run (min–max) | qualifies as "simulator, no outcome comparisons"? |
| --- | --- | --- | --- | --- |
| `sim_design_composite_v3_knownS` ("sdc_knownS") | **yes** | yes | **0–0** | **yes** |
| `sim_design_composite_v3` ("sdc") | **no** | yes | **0–0** | **yes** |
| `ours_v3` | no | yes | 12–50 (12–20 by n = 20) | **no**: uses outcome comparisons (`V3_KINDS` types "OD") |
| `ours_v2_beta1` | no | yes | 1–58 | **no**: uses outcome comparisons (types "OD") |
| `ours_v3_knownS` | yes | yes | 14–50 | no (frozen method) |
| `bope` | — | yes | 100 (no design comparisons) | no (outcome comparisons only) |
| `pbo_v3`, `pbo_v2_beta1`, `pbo_v3_knownS` | no / no / yes | no | 0 | preference-only comparators |

So only **two** arms qualify, one told S and one not.

notes/43's table lists `ours_v3` and `ours_v2_beta1`, both of which ask outcome comparisons, under the heading "every
simulator + design-comparison arm *without* the outcome-comparison stage". That is a labelling error.

The correct reading is different, and it matters for the story (finding 9(ii) of notes/43):
- Arms **with** outcome comparisons but **not told S** (`ours_v3`, `ours_v2_beta1`) also end ahead of PBO at n = 100
  (§2.3).
- The collapse at n = 100 is specific to **outcome comparisons together with the told-S model** (ours_v3_knownS).
- At n = 20, however, `ours_v3` also collapses on the 72-bar cells (TRUSS72 mean regret 157 s, TRUSS72 ttm 869 s), as
  notes/41 finding 5 says.
- Outcome comparisons therefore hurt in both information settings early on. Only the told-S model fails to recover.

## 2. Results

### 2.1 Told S: `sdc_knownS` vs preference-only BO

| comparison | n | POOL3 Δ | seeds | pW | per problem (25 / 72 / 120) | leave-one-out POOL3 (−25 / −72 / −120) |
| --- | --- | --- | --- | --- | --- | --- |
| vs matched `pbo_v3_knownS` | 100 | **+1.28 ± 0.73** (median +2.05) | 9/1 | 0.042 | −1.65 / +2.32 / +3.17 | +2.75 / +0.76 / **+0.34** |
| vs best PBO per cell (post hoc, any arm) | 100 | +0.51 ± 0.81 | 8/2 | 0.053 | −1.65 / +0.62 / +2.57 | +1.60 / +0.46 / **−0.51** |
| vs matched `pbo_v3_knownS` | 20 | **−0.97 ± 0.90** | 3/7 | 0.88 | −1.00 / +1.52 / −3.43 | |
| vs best PBO per cell | 20 | **−3.74 ± 0.60** | 1/9 | 0.999 | −3.82 / −1.01 / −6.41 | |

Other pools at n = 100, against the matched arm:
- POOL5: +0.88 ± 0.48, 9/1, p 0.032.
- ttm: +6.63 ± 0.96, 10/0, p 0.001.

Per cell at n = 100, against `pbo_v3_knownS`:

| cell | Δ | seeds | pW |
| --- | --- | --- | --- |
| 25g | +0.82 ± 0.51 | 7/3 | 0.097 |
| 25 | −1.65 ± 2.06 (median −0.15) | 5/5 | 0.58 |
| 72g | −0.26 ± 0.40 | 3/7 | 0.72 |
| 72 | +2.32 ± 0.86 | 7/3 | 0.024 |
| 120 | +3.17 ± 0.78 | 8/2 | 0.005 |
| 72 ttm | +9.38 ± 0.78 | 10/0 | — |
| 120 ttm | +3.87 ± 1.69 | 8/2 | — |

Problem-level sd of the three POOL3 means: 2.57 s. On TRUSS25 the negative mean comes from one seed of sdc_knownS
(seed 2: 23.4 s; its other seeds are 2.0–6.6).

**Verdict (told S): fragile, and not supported at n = 20.**
- The +1.28 reproduces, but it is positive on only 2 of the 3 structures.
- It falls to +0.34 without TRUSS120.
- It is not significant against the best preference-only arm.
- At 20 comparisons it is *behind* every PBO comparator, by 1.0–3.7 s.

### 2.2 Not told S: `sdc` vs preference-only BO

| comparison | n | POOL3 Δ | seeds | pW | per problem (25 / 72 / 120) | leave-one-out |
| --- | --- | --- | --- | --- | --- | --- |
| vs matched `pbo_v3` | 100 | **+2.66 ± 0.44** | 10/0 | 0.001 | +3.35 / +0.96 / +3.66 | +2.31 / +3.50 / +2.16 |
| vs best not-told PBO per cell (`pbo_v2_beta1` on 25 and 120) | 100 | **+1.47 ± 0.32** | 10/0 | 0.001 | +0.24 / +0.96 / +3.19 | +2.08 / +1.72 / **+0.60** |
| vs `pbo_v3_knownS` (PBO told S) | 100 | +2.12 ± 0.27 | 10/0 | 0.001 | −0.11 / +2.67 / +3.79 | +3.23 / +1.84 / +1.28 |
| vs best PBO per cell (any) | 100 | +1.35 ± 0.32 | 10/0 | 0.001 | −0.11 / +0.96 / +3.19 | +2.08 / +1.54 / +0.43 |
| vs matched `pbo_v3` | 20 | −0.33 ± 0.84 | 5/5 | 0.69 | +0.53 / −0.45 / −1.08 | |
| vs best not-told PBO | 20 | −1.55 ± 0.83 | 3/7 | 0.96 | −1.15 / −1.33 / −2.17 | |

Other pools at n = 100:
- Against `pbo_v3`: POOL5 +1.79 ± 0.34 (10/0); ttm +5.60 ± 1.11 (9/1).
- Against the best not-told PBO: POOL5 +1.00 ± 0.21 (10/0).

Per cell at n = 100, against the best not-told PBO:

| cell | Δ |
| --- | --- |
| 25 | +0.24 (n.s.) |
| 72 | +0.96 |
| 120 | +3.19 |
| 25g | +0.96 |
| 72g | **−0.33** |
| 72 ttm | +3.72 |
| 120 ttm | +7.48 |

**Verdict (not told S): holds at n = 100, but not at n = 20.**
- It holds against every preference-only comparator, including PBO told S and the per-cell best, and in every seed.
- The effect is concentrated on TRUSS120 (about 3 s). Against the strongest comparator it is small on TRUSS25 and
  TRUSS72 (0.2–1.0 s).
- The matched +2.66 is inflated by `pbo_v3`'s weak TRUSS25 result (7.92 s, against 4.81 for `pbo_v2_beta1`), as
  notes/39 finding 8 noted for `ours_v3`.
- At 20 comparisons there is no advantage.

### 2.3 notes/43's [R43] numbers: all reproduce exactly; only the labels are wrong

| [R43] row | my value |
| --- | --- |
| sdc_knownS vs PBO told S | +1.28 ± 0.73, 9/10, p 0.042; per truss −1.65 / +2.32 / +3.17 ✔ |
| sdc_knownS vs best PBO | +0.51 ± 0.81, p 0.053 ✔ |
| `ours_v3` vs PBO told S | +1.33 ± 0.43, 8/10, p 0.010 ✔ (**uses outcome comparisons**) |
| `ours_v3` vs best PBO | +0.56 ± 0.40, p 0.16 ✔ |
| sdc vs PBO told S | +2.12 ± 0.27, 10/10, p 0.001 ✔ |
| sdc vs best PBO | +1.35 ± 0.32 ✔ |
| `ours_v2_beta1` vs best PBO | +1.11 ± 0.22, p 0.002 ✔ (**uses outcome comparisons**) |

The registered D also reproduces: −43.02 ± 16.05, 0/10.

### 2.4 Multiplicity

The comparisons were chosen after the primary test failed. They are counted here as looked at, not as confirmatory.

**What this note computed: 378 tests** (all in `comparisons.csv`):

| family | tests |
| --- | --- |
| no-OC truss arms, pooled | 48 (2 arms × 2–5 comparators × 3 pools × 2 budgets) |
| no-OC truss arms, per cell | 112 |
| reference-arm tests (ours_v3, ours_v2_beta1, ours_v3_knownS) | 160 |
| held-out, block B and breadth | 58 |

On top of these come the referee's 4 rows and the secondary tests of notes/36, 39 and 41.

**Holm over the 36 pooled "no-OC arm vs a preference-only comparator" tests**: 14 tests survive, at adjusted p
0.035–0.047. All 14 are at n = 100:
- 12 are `sdc` (not told S) against every PBO comparator, in POOL3, POOL5 and ttm.
- 2 are `sdc_knownS` against PBO, **only in the ttm pool**.
- None at n = 20 survives.
- The told-S POOL3 result (p 0.042) does not survive (adjusted 0.88).

**This survival is an artefact of how the family is drawn.**
- With 10 seeds the smallest attainable p is 1/1024.
- Any family of **52 or more** tests therefore cannot survive Bonferroni or Holm (52/1024 > 0.05).
- My own looked-at set (378) is far beyond that. So is the 160-test no-OC family that includes the per-cell tests
  (Bonferroni threshold 0.0003, below the attainable minimum).
- No correction covers the post hoc choice of arms and comparators.

**Bottom line on multiplicity:** nothing here is confirmatory. The not-told-S result at n = 100 is the only pattern
strong enough to be worth a confirmatory test (notes/45).

### 2.5 Held-out lifted problems: does dropping outcome comparisons cost anything there?

The data are `v5_heldout_knownS`: 23 cells, seeds 0–9. Δ is defined as in §2.

| comparison | n | native | d = 10 | d = 20 (6 problems) | d = 50 (5 problems) |
| --- | --- | --- | --- | --- | --- |
| ours_v3_knownS − sdc_knownS (regret), i.e. Δ for sdc vs ours | 100 | +0.03 ± 0.06 | −0.02 ± 0.09 | −0.21 ± 0.09 (2/8) | **−0.02 ± 0.08** (4/6) |
| same | 20 | **+2.79 ± 0.73** (10/0) | +0.99 ± 0.66 | +0.26 ± 1.20 | −0.16 ± 1.02 |
| sdc_knownS vs pbo_v3_knownS | 100 | +0.05 ± 0.05 | +0.64 ± 0.10 | +1.50 ± 0.14 | **+4.68 ± 0.16** (10/0) |
| ours_v3_knownS vs pbo_v3_knownS (reference) | 100 | +0.02 | +0.66 | +1.71 | **+4.70 ± 0.15** |
| sdc vs ours_v3 (not told S) | 100 | +0.02 | +0.58 | −0.20 | −0.54 ± 0.32 (4/6, n.s.) |
| sdc vs pbo_v3 (not told S) | 100 | −0.05 | −0.19 | +0.16 | +1.54 ± 0.28 (10/0) |

Reading:
- **At n = 100, dropping outcome comparisons costs essentially nothing on the lifted tasks.**
  - Told S, d = 50: 0.02 ± 0.08. sdc_knownS keeps +4.68 of ours' +4.70 headline over PBO.
  - Told S, d = 20: about 0.2 s on 6 problems; 0.31 ± 0.11 on the 5 dimension-test problems, matching notes/31.
  - Not told S, d = 50: about 0.5 s, not significant.
- **At n = 20 it helps at native d** (+2.79, 10/10), because ours spends its early comparisons on outcome duels. At
  d = 50 it is neutral.
- On block B (BOPE problems, native d), sdc_knownS is better than ours_v3_knownS: +0.22 ± 0.09 at n = 100, +6.34 at
  n = 20.
- On the breadth block (14 native cells) it is +0.12 ± 0.06 at n = 100.

**Across everything we have run, the no-OC told-S variant is never meaningfully worse than ours_v3_knownS (worst
−0.31 s at d = 20), and on the trusses it avoids the collapse.**

## 3. Verdict on the referee's claim

| part of the claim | verdict |
| --- | --- |
| "every simulator-using arm without outcome comparisons…" | **Mislabelled.** Only sdc_knownS and sdc qualify. ours_v3 and ours_v2_beta1 ask 1–58 outcome comparisons. |
| "…beat matched PBO by about 0.5–2 s" | At n = 100: sdc **+2.66** (matched) / +1.47 (best not-told) — **confirmed and robust** in-sample. sdc_knownS +1.28 (matched) / +0.51 (best) — **fragile**: 2 of 3 structures positive, leave-one-out +0.34, p 0.042/0.053. At **n = 20: refuted** for both (−0.3 to −3.7). |
| "while ours_v3_knownS collapsed" | Confirmed (D −43.0, 0/10). Refinement: outcome comparisons also poison ours_v3 early (n = 20); only the told-S model fails to recover by n = 100. |
| survives multiplicity correction? | Only under a narrow 36-test Holm family, for sdc (not told S) at n = 100. Not under any family that includes what was actually looked at. Post hoc arm selection is uncorrectable. |

**Suggested paper wording** (if the paper uses this at all):

> "(Not registered: the two simulator arms without outcome comparisons did not collapse. At 100 comparisons, the one
> not told 𝒥 was ahead of every preference-only arm, by 1.3–2.7 s pooled, in 10/10 seeds; the one told 𝒥 was ahead of
> PBO told 𝒥 by 1.3 ± 0.7 s, but only on two of three trusses. Neither was ahead at 20 comparisons. App. C.8.)"

Do **not** write "every simulator arm without outcome comparisons beat PBO".

On the held-out lifted problems, dropping outcome comparisons costs ≤ 0.3 s at n = 100 and keeps the d = 50 headline
(+4.68 vs +4.70). That supports notes/43's recommendation 9(ii) on the evidence we have. It remains post hoc.
