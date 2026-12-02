# 61 — Adversarial review: embedding baselines (notes/58a) and draft pre-registration (notes/58) (2026-12-01)

Scope: notes/58a, `results_v7_embed/DEV_LEDGER.md`, notes/58 DRAFT, `baselines/tasks_embed/`, frozen snapshot
`code_snapshots/v7_embed`. Context: notes/26, 29–31, 34, 55. No edits to the targets, no runs, nobody contacted.
The aim was to show that the baseline is a strawman, or that the test can be read selectively.

## Verified (OK)
- **Hash.** `code_version()` was recomputed independently over `v7_embed/pmpbo/**/*.py` minus tests. It gives
  **b71bd8bcdfc23a1b**, and the same method gives e450d3c649c72ddc for v5_R3. `sha256sum -c v7_embed_files.sha256`:
  25/25 OK. The snapshot is read-only (`dr-xr-x---`).
- **Diff against v5_R3** (`diff -rq --exclude=__pycache__`) matches the description:
  - new `embed.py`, `methods/v7_embed.py` and `tests/test_embed.py`;
  - `core.py` adds only the 6 default-off fields;
  - `methods/__init__.py` adds only the `_v7` factory and registry entries.
  - The pbo_v3 / ours / PM-PBO-SD code paths are textually unchanged, so reusing the v5_R3 held-out comparison logs is
    sound. The prereg should cite this diff as well as the RE37 identity check.
- **Task files.**
  - E1 has 340 lines and E2 has 460, all unique. sha256 prefixes are 1b3fd7c5 and 7a5aa52f, as stated.
  - Every line equals a K1 `pbo_v3_knownS` line after removing `--method`/`--out`.
  - Every (arm, cell) has 10 seeds. The oracle arms cover exactly the 17 lifted cells and the E2 arms cover all 23.
  - Budget 100 and checkpoint 10 are as in K1. Run counts in §3 (170/170/230/230 = 800) are consistent.
- **The oracle is implemented as described.**
  - It uses W = A / ls_e, with A = `task.A` (fixed, rows on the simplex, disjoint group supports) and ARD lengthscales
    on z = A x under the dimension-scaled prior for d0.
  - Told-𝒥 adds ρ·RBF_ARD(x_𝒥), and the not-told arm is ARD(x) + ρ_e·RBF(A x).
  - Kernel input is x, and the search, pair rule, recommendation and seeds are those of `V3Engine`.
  - Optimiser effort is not below pbo_v3: L-BFGS maxiter is 100 for the oracle and 200 for embedG, against pbo_v3's 60.
- **SAAS argument (58a §4.4) is correct on its own terms.** `Task._lift_matrix` assigns every variable to one group
  with weight U(0.5, 1.5), normalised. So every variable's weight is between 1/3 and 3 times its group mean, and no
  axis-aligned lengthscale can switch a variable off for g∘h. The only possible gain from SAAS is finding 𝒥, and
  notes/34 (pbo_v4) shows that recovering 𝒥 does not help PBO. The baseline ARD prior is already the dimension-scaled
  prior that Hvarfner et al. (2024) show matches SAAS in high d, so cite that.
- **Compute.** The estimate is plausible: E1 is 3 waves × ≈35–60 s and E2 is 4 waves × ≤ 200 s. That is one CPU node
  in under 30 min, and it fits interactive QOS.

## MUST-FIX (before freezing)

**M1. No v7 arm has ever run under the frozen hash.** Logs by hash:
- `v7_embed_dev_smoke`: 15 × pbo_v3_oracleA at b71bd8bc;
- `v7_embed_dev_r2`: embedG / embedG_knownS / ardembed at e4e15054;
- round-1 `oracleA_knownS` (the dev number 0.92 behind the PRIMARY arm): c4a689bb.

The round-2 and entry-7 edits touched `embed.py` (gauss prior, the `ard` block with P). The identity check in §1
covers only pbo_v3 / pbo_v3_knownS. Replacement text for §1:
> "Before launch, `pbo_v3_oracleA_knownS` (RE37 L50, seeds 0 and 1) and `pbo_v3_embedG_knownS` and `pbo_v3_embedG`
> (seed 0) are re-run in the held-out working copy. Every checkpoint's x_rec and regret must equal the development logs
> (c4a689bb, e4e15054). Any difference is recorded in an addendum before the held-out launch, and the development
> numbers quoted in §5 are replaced by the frozen-code reruns."

This is 4 runs on the dev task, a few minutes.

**M2. "Ceiling" / "bounds every linear-embedding PBO from above" is false as stated.**
- The oracle is one fixed-A kernel, MAP-fitted, inside the pbo_v3 loop with search in the full 50-D space.
- It is not a bound on:
  - methods that search in a low-dimensional subspace (REMBO, HeSBO, ALEBO, BAxUS);
  - fully Bayesian embedding models;
  - finite-sample effects.
- Replace every occurrence (notes/58 header bullet 3, §3 table, the "always state" sentence) with:
> "The oracle arms use the task's ground-truth lift matrix A in pbo_v3's kernel. They show what this preference-only BO
> loop achieves when told the exact relevant linear subspace. They are a reference, not a competing method and not a
> formal upper bound."

**M3. The information asymmetry is described one-sidedly.**
- "which no practical method has" tells the reader that ours has less information than the oracle.
- In fact ours is told 𝒥 and runs 2(d+1) + 50 ≈ 152 simulations of h at d = 50 (verify the count from the logs). From
  these, A, and h0 as well, are identifiable.
- So the oracle gets something ours lacks (exact A, at no simulation cost). Ours gets something the oracle lacks (h0
  and an outcome-space model of g).

Replacement P1 = A sentence:
> "Preference-only BO told 𝒥 and the true lift matrix (which no method observes; our method instead runs [N]
> simulations of h) ends [D₁] ± [SE] noise scales behind PM-PBO at d = 50 ([k]/5 problems, p = [p]). The true linear
> subspace closes [G] of the gap. The remainder reflects what the simulations give beyond the subspace (the non-linear
> map h0 and modelling g in outcome space), together with every other difference between the two methods."

**M4. The Outcome B sentence over-claims.** "reaches PM-PBO's regret … therefore about learning the embedding" is
written for any non-significant result with n = 10. Split it into two sentences:
- **B-eq** (the whole 95 % interval inside (−0.5, 0.5)):
  > "Preference-only BO told 𝒥 and the true lift matrix matches PM-PBO within 0.5 noise scales at d = 50 (difference
  > [D₁], 95 % CI [..]). The gap to PBO is accounted for by knowing the lift subspace, which our method obtains from
  > simulations."
- **B-inc** (otherwise):
  > "We could not distinguish preference-only BO told the true lift matrix from PM-PBO at d = 50 (difference [D₁],
  > 95 % CI [..]); the data do not decide whether the subspace explains the gap."

**M5. S1 has holes in its sentence rules.** There is no sentence for:
- better with p ≤ 0.05 but by less than 1 s;
- significantly worse, which is the dev outcome.

The mechanism clause also cites dev evidence as if it were held-out evidence. Replacement:
- **worse** (one-sided p ≤ 0.05 for embedG − pbo_v3 > 0):
  > "A learned rank-10 linear-embedding PBO (MAP, Gaussian prior on the projection) was worse than ARD-PBO by [S1]."
- **no difference**:
  > "… did not differ detectably from ARD-PBO ([S1], 95 % CI [..])."
- **better by < 1 s, or not significant**: as "no difference", plus the signed mean.
- **better by ≥ 1 s with p ≤ 0.05**: the existing sentence.
- Add "in the held-out runs the fitted metric's share in the lift subspace stayed at chance (median share_A [x] vs
  [rank/D])" only if the held-out median share_A is ≤ 2 × chance. Otherwise give the mechanism as dev-only (notes/58a).
- The "failed its development sanity check" disclosure stays mandatory.

**M6. The development-protocol deviation is not disclosed.**
- Ledger entry 0 allowed round 2 to make "one change, stated here first". Round 2 (entry 5) made three: a new W prior
  (Gaussian), a new model family (ARD + embedding), and L-BFGS maxiter 100 → 200.
- After round 2, a new arm (the not-told oracle) was added, and its dev result was seen before the freeze (entries 7–8).
- Entry 2 planned 88 runs; 83 ran.
- notes/58 §6 says only "two rounds … rule fixed before round 2". Add:
> "The protocol (ledger entry 0) allowed one change in round 2. Round 2 changed three things: a Gaussian projection
> prior, an ARD + embedding family, and the L-BFGS limit. The freeze rule was written before round 2's results. The
> not-told oracle arm was added after round 2, and its development result was seen before freezing."

**M7. The scope sentence must name the untested family the referee asked for.** notes/55 names REMBO. None of the v7
arms searches in an embedded subspace. Replace "What the result cannot support" with:
> "Nothing about methods that search in a random or learned low-dimensional subspace (REMBO, HeSBO, ALEBO, BAxUS),
> about fully Bayesian embedding models, about non-linear embeddings, or about problems other than the lift. SAAS-type
> axis sparsity was not run; notes/58a §4.4 argues it cannot lower g∘h's dimension here, because every variable
> carries 1/3–3 × its group's mean weight."

The paper must not say "embedding baselines do not close the gap" without this qualifier.

## SHOULD-FIX

**S1. The learned arm reads as a strawman.**
- On dev it is 3.3 s worse than ARD-PBO.
- `ardembed` nests pbo_v3, yet it is 7 s worse. Its starts never include the nested solution: ρ_e starts at the prior
  mode 1, never near its lower bound, and never from the pbo_v3 MAP. The fits have about 500 parameters, 3 starts,
  and MAP.
- Do not open a third development round. Instead, in the paper, frame it only as "a MAP-fitted learned embedding
  (Garnett et al. 2014) degenerates with 100 duels in 50-D (mechanism: notes/58a §4)". Keep it out of the main
  results table, as an appendix row next to the oracle.
- Do not call it "the embedding baseline".

**S2. A single extra item worth adding, at low cost: a HeSBO subspace-floor diagnostic** (no preference queries).
- Setup: for each d = 50 held-out cell and seeds 0–9, draw a count-sketch embedding with d_e = 10 (HeSBO; x_v = y_b or
  1 − y_b by sign).
- Compute: maximise the true U over y ∈ [0,1]^10 (multi-start L-BFGS, as for u_opt) and report the regret floor.
- Interpretation: unlike the oracle, this IS a lower bound on the regret of any method that searches that subspace. If
  the floor exceeds ours' 0.63 s in most seeds, embedded-search PBO with this d_e cannot match ours. That answers
  "REMBO" without a new method.
- If the floor is small, state that an embedded-search PBO is untested.
- Pre-register it as S5 before running. It uses only ground truth, like the u_opt computation.
- A full HeSBO-PBO arm would be new code plus a third dev round, so it is not recommended now.

**S3. Heading hierarchy.**
- §4 calls P1–P3 "primary comparisons" and then says P1 is the primary test. Add:
  > "Only P1 determines the headline sentence; P2 and P3 are always reported beside it and cannot replace it."
- P2 has no pre-written sentences ("same rules"). Write them out with "PM-PBO-SD" substituted.

**S4. P3 has only a refutation rule.** Add:
> "Supported if the bootstrap lower limit of G ≥ 0.5; inconclusive otherwise. G is reported as computed, even if it is
> > 1 or < 0."

**S5. Sidedness.** State that A and C are each one-sided at α = 0.05 (two-sided 0.10 in total), and that the
±0.25-s mean gate is applied after the p-value.

**S6. Update §5 "Development values".** After M1, quote the frozen-code reruns. State that D₁ on dev (0.62) was
measured against ours' dev value 0.30, while the held-out ours value at d = 50 is 0.63.

## Bottom line
The oracle is correct and fairly built, and the protocol is mostly clean. The main problems are:
- an untested frozen code path for both new arms (M1);
- a "ceiling" claim that is not true (M2);
- framing that hides ours' simulator information (M3);
- claim sentences that over-read null results (M4, M5);
- an undisclosed deviation from the dev protocol (M6);
- a missing caveat for REMBO, the family the referee named (M7).

The learned arm is a strawman in the sense that it is worse than its own nested model. Present it as a documented MAP
failure, not as "the embedding baseline".
