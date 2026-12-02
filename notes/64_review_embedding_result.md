# 64 — Adversarial review of the embedding result (notes/63) against the frozen pre-registration notes/62 (2026-12-01)

Reviewer: independent. I tried to refute notes/63 in both directions. Scripts and outputs are in `analysis/embed_review/`:
- `review_embed.py` / `.out`: P1, P2, P3, S1 and S5 from the raw JSON logs. It uses its own exact Wilcoxon (enumerating all
  2^10 sign patterns), its own Holm and its own bootstrap. It does not use `analyse_embed.py`.
- `re41_oracle.py` / `.out` and `re41_queries.py` / `.out`: diagnosis of the RE41 oracle cell.
- `share_A.out`: share_A per problem against its chance level.
- `hesbo_recheck.py` / `.out`: re-optimisation of the three lowest d_e = 10 floors with a heavier search.

I made no edits to existing files, launched no jobs (login-node checks only, each under a minute) and contacted nobody.

**Bottom line.**
- I found no CONFIRMED-ERROR in the numbers or the verdicts. Every registered number reproduces exactly.
- There is one error in the pre-registration's wording: the share_A chance reference of 0.2. It must be corrected and
  disclosed in the paper.
- There are two concerns that change how the paper must word its sentences:
  - P1 is fragile;
  - the S5 sentence over-generalises.

## 1. Integrity — OK
- **Pre-registration.** sha256(notes/62) = `82776b1a…225239c`, equal to the `.sha256` file.
- **Timeline.** notes/62 was made read-only with mtime 01:51:43. The `.sha256` file was written at 01:51:48. Job 62350410
  was submitted and started at 01:51:58 (sacct); step .0 started at 01:52:03, and the first log was written at 01:52:53.
  The freeze therefore precedes the job by 15 s, consistent with DEV_LEDGER entry 14 ("frozen at 01:51; launch 01:52").
- **Inputs frozen before the job.** The task files (E1 `ec535706…`, E2 `ce138cec…`) have mtime 01:50:31, and
  `hesbo_floor.py` (`dd3bc315…`) has mtime 01:50:19. All three hashes equal the hashes in notes/62.
- **Frozen code.** The working copy against the snapshot: `diff -rq` is empty. `code_version()` = b71bd8bcdfc23a1b. All
  200 d = 50 v7 logs carry b71bd8bc, and all 150 comparison logs carry e450d3c6.
- The 15 s margin is tight but sufficient. The ordering is attested by mtimes, ledger and sacct, which agree with one
  another. Nothing suggests that any outcome was visible before the freeze.

## 2. Recomputed registered tests — OK (all reproduce exactly)
| Test | Mine | notes/63 | Verdict |
| --- | --- | --- | --- |
| P1 D₁ | +0.619 ± 0.162, 9/10, one-sided p = 0.0020, CI [+0.33, +0.93], 4/5 problems with mean > 0 | same | **A** |
| P2 D₂ | +0.596 ± 0.150, 9/10, p = 0.0020, CI [+0.32, +0.88], 4/5 | same | **A** |
| P3 | D₃ +4.08 ± 0.15; pbo 5.33 → oracle 1.25 (ours 0.63); G = 0.868, CI [0.805, 0.927] | same | **Supported** |
| S1 | +4.69 ± 0.92, 10/10, p = 0.001 | same | **Worse** |
| S5 (d_e = 10) | floor > ours' cell mean in 50/50 cell-seeds, 5/5 cells; median 5.81 s, min 2.84 s | same | **first branch** |

Additional checks:
- Every final regret equals the regret at the 100-comparison checkpoint, and seeds match the file names.
- The per-problem Holm values match notes/63.

## 3. P1 fragility — CONCERN (the verdict stands; the wording must change)
- **Verdict.** Outcome A is met as registered. The "≥ 3/5 problems" rule counts problems whose mean D₁ is positive (4/5).
- **Concentration in two problems.** Per problem:
  - RE41 (+1.98, 10/10 seeds) and RE61 (+0.86, 10/10 seeds) are significant after Holm (p = 0.005 each).
  - RE34 (+0.22, only 4/10 seeds positive) and RE35 (+0.09) are positive by small amounts; RE42 is −0.05.
  - RE41 alone contributes +0.40 of the pooled +0.62.
- **Leave-one-out** (exploratory):
  - without RE41: +0.28, p = 0.080, CI [−0.02, +0.57];
  - without RE34, RE35, RE42 or RE61: p ≤ 0.003 in every case.
- **Robust summaries** (exploratory):
  - The per-seed median over the five problems is still positive (p = 0.0098).
  - D₁ > 0 in 34/50 cell-seeds.
- **So:** the direction "the oracle is behind PM-PBO" is robust. Its size, and any claim that it holds per problem, are
  not. "(4/5 problems, …)" in the registered sentence would be read as "in 4 of 5 problems the oracle is significantly
  behind", which is false.
- **Required paper wording.** Use the registered sentence, with "4/5 problems" made literal and the test named, and follow
  it immediately with a disclosure sentence (pre-registered S4 / exploratory material):

> "Preference-only BO told 𝒥 and the true lift matrix (which no method observes; our method instead runs ≈ 150
> simulations of h) ends 0.62 ± 0.16 noise scales behind PM-PBO at d = 50 (mean difference positive in 4/5 problems;
> one-sided exact Wilcoxon p = 0.002 over 10 seeds). The true linear subspace closes 0.87 of the gap. The remainder
> reflects what the simulations give beyond the subspace (the non-linear map h0 and modelling g in outcome space),
> together with every other difference between the two methods."
>
> "The difference is concentrated in two problems: RE41 (+1.98) and RE61 (+0.86) are the only ones significant after
> Holm correction; RE34 and RE35 are positive by ≤ 0.22 s and RE42 is −0.05 s. Without RE41 the pooled difference is
> +0.28 s (one-sided p = 0.08, exploratory)."

- **Prohibitions.** The paper must not say that the oracle is "consistently" or "uniformly" behind, and must not speak of
  "4 of 5 problems" without the word "mean".

## 4. RE41 oracle non-monotone in d — genuine, not a bug (OK, with a disclosure)
I rebuilt A from the frozen `Task` for RE41 at L20 and L50 and checked the following.

**The oracle uses the correct A.**
- The oracle kernel uses `self.task.A` of the same Task object (`methods/v7_embed.py`), so a mismatch between cells is
  impossible by construction.
- Every log has lift_seed = 0 and lift_d equal to its cell.
- Rescored U(x_rec) equals the logged regret.
- `share_A` = 1.000 in every oracle run.
- A at L50 has shape 7 × 50, rows on the simplex, and disjoint groups of sizes 8/7/7/7/7/7/7: the documented construction.

**The oracle never queried near-optimal designs (exploration failure, not a recommendation bug).**
- At L50, the best design it ever queried already has regret 0.37–5.38 s (median about 1.2). The final recommendation is
  only slightly worse.
- At L20, the best queried regret is 0.13–0.92 s.

**Mechanism.**
- The RE41 optimum lies at a corner of z = A x: z_opt = (0.04, 0.49, 0.03, 1, 1, 1, 0). Five of the seven coordinates
  are at their bounds.
- The bump term pins x_0 and x_2 at about 0.3, which forces z_0 and z_2 slightly above 0.
- Seeds 2, 6 and 9 (regret 2.5, 5.9 and 4.3) sit in a different basin, with z_0 ≈ 0.9. They query designs with z_0 < 0.2
  only 18–58 times out of 200, against 95–149 times for the good seeds.
- At d = 50, each z_j is an average over about 7 variables, so reaching a z-corner needs about 7 coordinated moves in
  x-space. The oracle is told A in its kernel only; its acquisition and recommendation still search x ∈ [0,1]^50.
- Ours queries z_0 < 0.2 in about 90 % of its design duels at d = 50.
- The other preference-only arms show the same d-trend on RE41: pbo_v3_knownS 1.59 / 2.32 / 5.43 and oracleA (not told 𝒥)
  1.11 / 3.48 / 4.98 at d = 10 / 20 / 50.

**Consequence.** The result is genuine behaviour of "this preference-only BO loop". The registered reference statement
already says so. The paper should add one clause where the oracle is introduced:

> "The oracle is given A in its kernel only; its acquisition and recommendation still search the full d-dimensional
> design space, and on RE41 at d = 50 it repeatedly fails to reach the corner of the lift subspace where the optimum lies
> (best queried design 0.4–5.4 s from the optimum)."

## 5. share_A chance level — CONFIRMED-ERROR in the pre-registration's reference value (report as a correction)
- **What is wrong.** notes/62 §4 S4 and §5 give the reference as "rank/D = 0.2" (embedding rank 10 / 50). That is the
  wrong quantity. share_A = tr(Q_Aᵀ M Q_A)/tr(M). For an isotropic random metric of any rank, its expectation is
  rank(A)/D = d0/D. The code (`embed.py` `subspace_diag`) logs exactly this: 0.10 (RE34), 0.14 (RE35, RE41), 0.12 (RE42)
  and 0.06 (RE61).
- **Held-out values.** embedG_knownS has median share_A 0.103; the median ratio to its own chance level is 0.83. Per
  problem, the ratio is 1.16, 1.07, 0.78, 0.93 and 0.56.
- **The registered gate is unaffected.** It requires share_A ≤ 2 × 0.2 = 0.4, and 0.103 meets it. Under the correct
  reference, 2 × d0/D ≈ 0.24, and it is still met. So the mechanism clause is included either way.
- **The literal fill is misleading.** "0.10 vs 0.2" suggests that the fitted metric is half as aligned as chance.
- **Required wording** (fixed reference plus disclosure):

> "… in the held-out runs the fitted metric's share in the lift subspace stayed at chance (median share_A 0.10 vs the
> chance level d0/D = 0.06–0.14; median ratio 0.83). [Footnote: the pre-registration stated the chance level as
> rank/D = 0.2; the correct expectation for a random metric is d0/D. The pre-registered inclusion condition
> (≤ 0.4) holds under either value.]"

- **S1 sentence.** Add the units: "worse than ARD-PBO by 4.69 noise scales (one-sided p = 0.001; 10/10 seeds)". Keep the
  mandatory disclosure, and keep the arm to an appendix row only.

## 6. HeSBO floor (S5) — construction OK; "lower bound" holds empirically; the sentence over-reaches (CONCERN)
**Construction.** The construction matches Nayebi et al. 2019, rescaled to [0,1]:
- each variable gets a uniform bucket and a ±1 sign;
- x_v = y_b or 1 − y_b;
- d_e = 10 is primary;
- the seeds are as registered.

u_opt equals the frozen value in every cell, and the g∘h and a parts sum to the floor.

**Validity as a lower bound.**
- The computed value is the regret of the best design *found* in the subspace. It is a valid lower bound on in-subspace
  regret only if the maximisation is global; a missed optimum would overstate the floor.
- I re-optimised the three lowest d_e = 10 floors with a heavier search: 2^16 Sobol points (a different seed) + 2^14
  uniform points, 64 starts, L-BFGS-B with maxiter 2000. The results reproduce to three decimals:

  | Cell-seed | Original floor | Heavier search |
  | --- | --- | --- |
  | RE61 s5 | 2.837 | 2.837 |
  | RE61 s0 | 3.100 | 3.100 |
  | RE35 s1 | 3.263 | 3.263 |

- The margin over ours' largest cell mean (1.38 s) is at least 1.46 s. The floors therefore look near-global, and the
  conclusion is not at risk from optimisation error.

**Scope.**
- The bound holds only for a search *and recommendation* confined to one fixed count-sketch subspace. It says nothing about:
  - REMBO-type Gaussian embeddings;
  - ALEBO;
  - BAxUS, which grows d_e;
  - methods that resample the embedding.
- The pre-written sentence says "Embedded-search PBO with d_e = 10 … whatever its model", which reads as covering all of
  these.
- The registered scope qualifier (§5) already says that nothing is claimed about REMBO, HeSBO, ALEBO or BAxUS. That
  contradicts an unqualified "embedded-search PBO cannot match". The paper must narrow the sentence to HeSBO:

> "A random HeSBO subspace of dimension 10 does not contain a design within ours' regret in 50/50 cell-seeds (median
> floor 5.81 s; minimum 2.84 s against ours' largest cell mean of 1.38 s). PBO restricted to a single such HeSBO
> subspace with d_e = 10 therefore cannot match our method on these tasks, whatever its model. This check does not
> cover other embeddings (REMBO, ALEBO) or methods that enlarge or resample the subspace (BAxUS)."

- **Sensitivity.** Report it as well: at d_e = 20, the median floor is 4.08 s, the minimum 1.03 s, and the count is still
  50/50.

## 7. Other sentences — OK
- **P2 (A).** "… (which no method observes; PM-PBO-SD instead runs ≈ 151 simulations of h) ends 0.60 ± 0.15 noise scales
  behind PM-PBO-SD at d = 50 (mean difference positive in 4/5 problems; one-sided p = 0.002)." The same concentration
  applies: only RE41 is significant after Holm (RE61 Holm p = 0.098).
- **P3 (Supported).** "Giving PBO the true linear subspace reduces its d = 50 regret from 5.33 to 1.25 (share of the gap
  to PM-PBO closed: 0.87, 95 % CI [0.80, 0.93])." This is correct and literal.
- **Mandatory statements.** The reference statement, the information-asymmetry text and the scope qualifier must appear
  verbatim beside the oracle (notes/63 §3 has them correctly).
- **Cosmetic.** In `analyse_embed.out`, the exploratory label "oracleA_knownS − oracleA" prints a value that is actually
  oracleA − oracleA_knownS (the D line states the direction). notes/63 §5 states it correctly.
- **Comparisons the paper should not report.** The exploratory comparison "oracleA_knownS − sim_design_composite_v3 (not
  told)" compares arms with unequal information. Do not use it in the paper.

## 8. Summary of findings
| Item | Status |
| --- | --- |
| Freeze before launch, hashes, frozen code | OK |
| P1/P2/P3/S1/S5 numbers and verdicts | OK (reproduced exactly) |
| P1 "4/5 problems" wording; concentration in RE41/RE61; leave-RE41-out p = 0.08 | CONCERN: reword plus a mandatory disclosure sentence (§3) |
| RE41 oracle non-monotone | OK: genuine exploration failure in x-space, not an A or lift bug; add a clause (§4) |
| share_A reference 0.2 | CONFIRMED-ERROR in the pre-registration text; correct it to d0/D and footnote it (§5) |
| HeSBO floor | Construction OK; near-global (rechecked); the sentence must be restricted to a single HeSBO subspace (§6) |
