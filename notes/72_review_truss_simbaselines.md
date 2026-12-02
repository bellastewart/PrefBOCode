# 72 — Adversarial review of notes/71 (simple simulator baselines on the confirmatory truss cells) (2026-12-01)

Reviewer: independent of notes/67, 70 and 71 and of method development. I made no edits to code, results or earlier notes.
I ran no jobs, only login-node reads of the JSONs (a few seconds), and contacted no one. I tried to refute the result in
both directions.

Own scripts (read the JSONs directly; they share no code with `analysis/analyse_truss_simbase.py`):
- `analysis/truss_simbase_review/recompute.py` → `recompute.out`: H1–H3, R1–R3, Holm, the classification items, n = 20,
  counts from both the `counts` field and the `queries` list, capped sensitivity, above-centre counts.
- `analysis/truss_simbase_review/oc_noise.py` → `oc_noise.out`: how informative BtR's outcome comparisons are.

## 0. Provenance

| check | result | class |
| --- | --- | --- |
| sha256 of `67_..._FROZEN.md` | `ef0b4355…2fd2`, which matches the `.sha256` file and the brief | OK |
| Frozen before launch | FROZEN mtime 03:57:38.18 (file `r--`). `sacct 62357905`: Submit = Start = 03:57:41, End 05:26:26. The earliest result file is later than 03:57:57. The note was frozen 3 s before the job started. | OK |
| Analysis script | sha256 `892758…9213` = the recorded value. mtime 05:29:23 is after the runs ended (05:26:26) and before report.txt (05:30:03). I cannot verify that no result was opened before 05:29; nothing contradicts it. | OK (cannot be verified further) |
| Hashes, pairing, budget | All 720 baseline runs carry the registered hash (e679… for resid, 8f7a… for named). The 120 SD runs carry 9f44…. `task_key`, `u_opt` and `s` are identical per (cell, seed) across all arms. Every run reaches n_human = 100. | OK |

## 1. Recomputation (all reproduce)

| | mine | notes/71 |
| --- | --- | --- |
| H1 P (B1 − SD) | +4.153 ± 0.485; 20/20; raw p 1.91e-6; Holm 5.7e-6 | same |
| H2 P (B2 − SD) | −1.096 ± 0.225; 3/20 SD ahead; raw = Holm 3.95e-4; cells all < 0; LOSO −0.99 / −1.10 / −1.20 | same |
| H3 P (B3 − SD) | +9.302 ± 2.194; 20/20; Holm 5.7e-6; LOSO +13.67 / +4.58 / +9.65 | same |
| H1 cells / LOSO | −1.04, −0.64, +1.35, +0.52, +11.36, +13.36 / +6.65, +5.76, **+0.048** | same |
| R1 / R2 / R3 | −0.841 ± 0.224 (4/20) / +4.763 ± 0.719 (19/20) / +4.619 ± 0.396 (20/20) | same |
| Levels (structure-weighted) | SD 4.69, B1 8.84, B2 3.60, B3 13.99, R1 3.85, R2 9.45, R3 9.31 | same |
| n = 20 | B1 +7.27 ± 1.07, B2 +8.19 ± 3.84 (15/20), B3 +14.63 ± 4.41, R1 −3.33 ± 0.46, R2 +3.13 ± 1.59, R3 −0.01 ± 0.40 | same |
| Capped | B1 +2.68 (LOSO without T120 +0.048), B2 −1.10, B3 +5.04 | same |
| B2 − R1 (exploratory) | −0.255 ± 0.273, exact p 0.19 | same |

The t-intervals match. My HL interval endpoints differ in the second decimal (H1 95 %: mine [3.21, 5.09], notes/71
[3.14, 5.10]). The difference comes from an off-by-one in **my** order-statistic index (I used W₍₅₄₎ where W₍₅₃₎ is
correct). notes/71's endpoints are the standard ones. → **OK.**

The classes follow from the frozen §4 rules: H1 **SD better**, H2 **SD worse**, H3 **SD better**. The oracle-clause selector
is mean Δ_R1 = −0.84 < −0.5, so clause A with "the hybrid"; this is correct. With two cells per structure, the
structure-weighted mean equals the 6-cell mean, so the clause's "mean Δ_R1" is the P value. → **OK.**

The filled sentences in notes/71 §2 match the frozen §7 text word for word, and every number in them checks
(3.85 / 9.45 vs 4.69; 4/20, 19/20; 9.31, +4.62 ± 0.40, 20/20). → **OK**, with one cosmetic point in §6.

## 2. H2: is BtR given anything PM-PBO-SD lacks, or the reverse?

**Simulations: matched exactly.** Counted from the `queries` lists, not only from `counts`:
- every BtR run has S = 102 / 196 / 292, O = 20, D = 80 (120/120 runs);
- SD has S = 102 / 196 / 292, O = 0, D = 100, except **one** TRUSS120 run with 290.

notes/71 §5 item 2 says "some TRUSS120 runs". It is 1 of 40. → **CONCERN (wording only).**

The timing of simulations differs, as registered. BtR runs all its simulations before its first design comparison: on
TRUSS72, 146 Sobol, then 50 qLogNEI placed by BOPE's ĝ while it asks its outcome comparisons. SD interleaves them (DSD…).

**The split is exactly 20 outcome + 80 design comparisons.**
- Code (`baselines2.py::BopeRefine.run`): n_O = round(0.2 · 100) = 20. Then `self.budget = budget − n_O` for `_phase2`.
- Logs: `method.frac_outcome = 0.2` and `n_outcome = 20`.
- `cli.frac_outcome` shows 0.5. That is the CLI default; BopeRefine uses its own FRAC_O_REFINE, and the logged counts confirm 20.
- The checkpoint axis is O + D, so final = checkpoint 100 = 20 O + 80 D.

**No oracle information reaches BtR's decisions.**
- `task.g`, `task.U`, `task.h`, `task.a`, `u_opt` and `task.s` appear in `baselines.py`, `baselines2.py` and `core.py`
  only in diagnostics (`gh_test`, `a_test`, `floor`) and in log fields.
- `proxy_uses_true_g = False`. The proxy is BOPE's posterior-mean ĝ, `M.pairwise_mean(gm, ·)`.
- No method file reads `task.s`.
- The candidate sets are the v2 residual engine's, the same engine as B1 and R1.
- The human is the same Bradley–Terry model with the same s for both query types (`human.py`).

I found no bug that flatters BtR. → **OK.**

**What BtR has that SD does not: a different query type.** This is the substantive asymmetry, and it is by design.
- An outcome comparison is answered with the **true g** on two outcome vectors. These are posterior samples of ĥ at
  EUBO-chosen designs, after 3 random simulated pairs. The answer involves **no a**. The noise s is the same s that was
  calibrated so that design comparisons among the top 10 % of designs err 30 % of the time.
- Measured on all 2,400 BtR outcome comparisons (`oc_noise.out`): median |g(y₁) − g(y₂)|/s = 6.4–6.9; 72–75 % of pairs
  have |Δg| > 3 s; **only 5.5–6.2 % of answers disagree with g**.
- So in this simulated-human model, each outcome comparison is a nearly noiseless reading of g. PM-PBO-SD by construction
  never asks one.
- "Equal budget" holds only for the **count** of human queries (100 = 100). It does not hold for query type, information
  per query or human cost.
- notes/67 §2 calls BtR's "information setting … the comparator's". That is true only for S (neither arm is told S).

→ **CONCERN (must be stated in the paper).** It is not an error: the comparison was registered this way, and notes/71 §5
item 5 flags it.

**PM-PBO-SD has nothing BtR lacks**, apart from interleaving simulations with comparisons, which is a design choice of each method.

## 3. H1 rests on TRUSS120

Per-structure Δ_B1: T25 **−0.84** (B1 ahead, SD wins 11/40 cell-seeds), T72 +0.94, T120 **+12.36**. Without TRUSS120 the
value is **+0.048 s**, uncapped and capped alike. B1 is above the cube-centre regret in 0/80 T25/T72 runs, but in 7/20
T120-R and 20/20 T120-H runs. SD is above it in none. So H1's margin is a TRUSS120 collapse of the guessed-trade-off
hybrid. On TRUSS25 and TRUSS72 together, the two arms are level in mean, and on TRUSS25 the hybrid is ahead.

"With any one truss left out" is literally licensed (criterion iv passes), but on its own it misleads. → **CONCERN.**
The frozen H1 sentence must stay verbatim, so the paper must add, immediately after it:

> "The difference comes from the 120-bar truss, where the guessed-trade-off hybrid ended above the box-centre regret in
> 27 of 40 runs (structure mean +12.4 s). With the 120-bar truss left out, the mean difference is +0.05 s; on the 25-bar
> truss the hybrid was ahead (−0.84 s)."

Also, the clause "The confirmatory truss advantage is therefore not explained by using the simulator with a guessed
trade-off" must not be generalised. It holds on these three trusses at 100 comparisons, and it holds through one structure.

## 4. What can be said about outcome comparisons on trusses

The facts, all at 100 comparisons on the six confirmatory cells, seeds 10–29, mean regret in s:

| arm | told S? | outcome comps | mean (6 cells) | worst cells |
| --- | --- | --- | --- | --- |
| `ours_v3_knownS` (frozen PM-PBO) | yes | yes (stage 1) | 35.70 | T72-R 99.7, T72-H 87.5 |
| `sim_design_composite_v3` (PM-PBO-SD) | no | none | 4.69 | — |
| `bope_then_refine` (B2) | no | 20, then ĝ frozen | **3.60** | — |
| `residual_two_phase_trueg` (R1, oracle) | no | none (given true g) | 3.85 | — |
| `residual_two_phase_lin` (B1) | no | none (guessed g) | 8.84 | T120 17–19 |

- There is **no not-told `ours_v3` run on the confirmatory cells**. The earlier exploratory block C (notes/36) has one.
  It used different seeds (0–9) and 10 runs per cell: ours_v3 4.06 / 4.82 / 5.57 vs SD 4.57 / 3.23 / 4.28 on T25 / T72 /
  T120, and plain BOPE 9.5 / 71.2 / 22.3.
- At n = 20, BtR has asked only its 20 outcome comparisons, and its recommendation is poor (T72 cells 19.2 / 25.5 s;
  SD ahead in 15/20 seeds). This matches the stage-1 ĥ-overshoot poisoning diagnosed in notes/40–41. 44 % (T25) and
  81–83 % (T72 / T120) of BtR's outcome-comparison pairs contain a predicted outcome above 1.1.
- BtR then recovers with 80 design comparisons. Its residual GP covers all design coordinates.

Literal statements the data support:
1. "On the trusses, outcome comparisons as such did not cause failure: an arm that spent 20 of its 100 queries on
   outcome comparisons, without being told which variables carry the unmeasured part, ended with the lowest mean regret
   of all non-oracle arms (3.60 s against 4.69 s for PM-PBO-SD)."
2. "The told-S PM-PBO, which also asks outcome comparisons, failed on the 72-bar cells (87–100 s). Its failure is
   therefore not explained by outcome comparisons alone. It is consistent with the mechanism diagnosed earlier: ĥ
   overshoots, outcome comparisons on the predicted profiles reward the overshoot, and the told-S model has no
   design-space term to correct it."
   - This is consistent with that mechanism; it is not a test of it.
3. "Within the same residual engine, the guessed linear trade-off (8.84 s), BOPE's learned trade-off from 20 outcome
   comparisons (3.60 s) and the true trade-off (3.85 s) give the ordering learned ≈ true ≪ guessed."
   - This is exploratory.
   - It is **not** a clean ablation of g alone. BtR also differs in where 50 of its simulations go (placed by ĝ) and in
     how many design comparisons it asks (80 vs 100).
   - B2 − R1 = −0.26 ± 0.27, p = 0.19. That is "no detectable difference", not "level": no equivalence test was registered.

**CONCERN on notes/71 §4.** "BOPE's 20 outcome comparisons recovered a trade-off about as good as the true one" overreads
an unregistered, non-equivalence result that is confounded by simulation placement. Replace it with statement 3 and its
caveats.

What may **not** be said:
- that PM-PBO-SD is the best way to learn the trade-off on trusses. Two arms ended ahead of it: R1 with the oracle and B2
  without it;
- that outcome comparisons help in general. There is one arm, one engine, these cells and 100 queries, and the n = 20
  value goes the other way;
- anything that relies on the told-S lifted result (ours ahead of told-S BtR by +0.82 s, notes/31). That is a different
  setting and a different comparator, and it is not to be set beside H2.

## 5. The wrong pre-stated cliff expectation

notes/67 expected B1 to do worst on TRUSS72. Instead:
- B1 had no TRUSS72 run above the centre, and collapsed on **TRUSS120** (27/40 runs above the centre).
- Theiner-lin collapsed on **TRUSS72**: 16/40 above the centre, up to 142 s.

Implications:
- **For validity: none.** The expectation was labelled "not a test". Criterion (iv) leaves out each structure in turn,
  not only T72, so it applied symmetrically. It caught exactly the T120 dependence: it passed by +0.048. → **OK.**
- **For the paper's explanations: real.** notes/40's mechanism (KS plateau-plus-cliff, ĥ overshoot) was diagnosed on
  TRUSS72 for `ours_v3_knownS`. B1's TRUSS120 collapse has **not** been diagnosed. Its loss is in the g∘h part (15.1 / 15.8
  vs SD 4.9 / 4.4), so it is a bad recommended design, not a.
  - Do not attribute B1's collapse to "the TRUSS72-type cliff", and do not write that it was anticipated.
  - Do not describe TRUSS72 as the single "hard" truss. Different arms fail on different structures (T72: ours_v3_knownS,
    Theiner-lin; T120: B1). Write: "failures of individual arms were structure-specific and were not predicted in advance".
- The prediction failed for the arm whose test it was meant to protect. This is one more reason to put §3's TRUSS120
  sentence in the paper.

## 6. Smaller points

- Combined-outcome sentence: the template's "([class])" is filled as "(SD worse)", which is internal jargon. Literal
  alternative that keeps the template: "…but not BOPE-then-refine (which ended ahead of it)." → **CONCERN (cosmetic).**
- The n = 20 table must be printed beside H2. At n = 20 SD is ahead of BtR (+8.19 ± 3.84, 15/20), because BtR has not
  yet asked any design comparison. The paper must say that BtR's n = 20 value is its pre-refinement recommendation.
- Oracle clause A ("…the advantage lies in learning the trade-off, not in a better use of the simulator") is the frozen
  text and is correctly selected. Read together with H2, it implies that SD's trade-off learning is beaten by BtR's.
  The paper must not present clause A as a strength of PM-PBO-SD specifically.

## 7. Verdict

**No CONFIRMED-ERROR.** All registered numbers, classes and filled sentences reproduce. H2 is not flattered by any bug,
by extra simulations or by any oracle access.

CONCERNs for the paper:
1. **H2:** BtR wins at an equal number of queries, but 20 of them are outcome comparisons. SD never asks these. They are
   answered with the true g, without a, and are about 94 % consistent with g. Required sentence after the frozen H2
   sentence:

   > "BOPE-then-refine spends 20 of its 100 queries on outcome comparisons, which PM-PBO-SD does not ask; the comparison is
   > matched in number of queries and simulations (102/196/292), not in query type."

2. **H1:** the result rests on TRUSS120. Add the §3 sentence.
3. Replace notes/71 §4's "as good as the true one" with §4 statement 3 and its caveats.
4. Correct notes/71 §5 item 2 from "some" to "1 of 40".
5. Do not reuse the TRUSS72 cliff story for B1. Do not call any truss the single hard case.
6. Use the plain-word fill of the combined sentence. Show n = 20 beside H2.
