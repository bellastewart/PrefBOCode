# 58a — Embedding baselines for preference-only BO: design, development log, every variant (2026-12-01)

Why: referee round 5 (notes/55, weakness 2, question 1). PBO told 𝒥 must learn g∘h over 50 ARD dimensions, while
U depends on x only through A x (d0 = 3–7 directions) and x_𝒥. Does a PBO whose kernel targets that structure close
the 4.70-s gap at d = 50?

Everything here is DEVELOPMENT on RE37 only (the notes/26 dev task: chebyshev, bump on 0–2; native λ 3.93, L20 λ 3.14,
L50 λ 3.12). It was selected, so it is not evidence. No held-out problem (RE33, RE34, RE35, RE41, RE42, RE61) was run.
Nobody was contacted. The append-only ledger is `results_v7_embed/DEV_LEDGER.md` (entries 0–7). The offline scripts and
outputs are in `results_v7_embed/` (`d1_offline_evidence.*`, `d2_offline_variants.*`).

## 1. Code
- Dev copy: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed_dev`. It is a `cp -a` of the frozen `v5_R3`
  (hash e450d3c649c72ddc). Neither `v5_R3` nor `code/` was edited.
- **Frozen: `code_snapshots/v7_embed`, hash `b71bd8bcdfc23a1b`.**
  - The hash is `pmpbo.util.code_version()`: the first 16 hex digits of SHA-256 over `pmpbo/**/*.py` minus tests,
    the same method as every earlier freeze.
  - The snapshot is read-only (`chmod -R a-w`). `diff -r` against the dev copy is empty.
  - Per-file sha256: `results_v7_embed/v7_embed_files.sha256`.
- Diff against v5_R3:
  - new `pmpbo/embed.py` (kernels and a Laplace model subclass);
  - new `pmpbo/methods/v7_embed.py` (engine);
  - 6 new `MethodConfig` fields in `methods/core.py`, all defaulting to off;
  - new registry entries in `methods/__init__.py`;
  - new `tests/test_embed.py`.
- Caches (`pmpbo/data/*.json`) are byte-identical to v5_R3, so u_opt is the same in every held-out cell.
- **Identity check.** In the v7 code, pbo_v3 (seed 5) and pbo_v3_knownS (seeds 0 and 1) on RE37 L50 reproduce the
  v5_R3 logs exactly: every checkpoint's x_rec and regret, and every query.
- **Frozen-hash rerun (review notes/61 M1; ledger entries 10–11).** In the held-out working copy, under b71bd8bcdfc23a1b,
  four dev runs were rerun on debug job 62350208. All four equal the development logs at every checkpoint (x_rec and
  regret) and in every query:

  | Arm (RE37 L50) | Seed | Regret (s) | Dev log hash |
  | --- | --- | --- | --- |
  | oracleA_knownS | 0 | 1.475 | c4a689bb |
  | oracleA_knownS | 1 | 0.391 | c4a689bb |
  | embedG_knownS | 0 | 10.497 | e4e15054 |
  | embedG | 0 | 46.627 | e4e15054 |

  The development numbers below therefore hold for the frozen code.
- **Tests.** 11 pass (`test_embed.py`, `test_models.py`):
  - kernel, diag and diag_cross agree;
  - diff_var agrees with the covariance;
  - with ρ_e → 0, the "ARD + embedding" kernel and its prior equal the pbo_v3_knownS kernel exactly.

## 2. Design (same as pbo_v3 except the kernel)
The engine is `V3Engine` of kind `pbo_v3`. It keeps everything from pbo_v3:
- design duels only, no simulator;
- the same continuous search and challengers;
- plausible set with β = 1 and max-variance pairs;
- the same recommendation search;
- a Laplace refit after every duel;
- the same seeds, budget 100 and checkpoints every 10.

So budget, seeds and candidate handling match pbo_v3 / pbo_v3_knownS by construction. The kernel input is x itself.
The kernel is assembled from blocks (`embed.EmbedKern`):

| Block | Kernel term | Prior |
| --- | --- | --- |
| embedding | s2 · exp(−½‖W(x−x′)‖²), W ∈ ℝ^{r×D} | see variants |
| told 𝒥 (`_knownS`) | + s2 ρ RBF_ARD(x_𝒥) | as pbo_v3_knownS (ρ LogNormal(0, 1.5); ls dimension-scaled for \|𝒥\| = 3) |
| ARD (`ard`) | + s2 RBF_ARD(x), embedding weighted by ρ_e | ARD as pbo_v3 (dimension-scaled for D); ρ_e LogNormal(0, 1.5) |

W, the lengthscales, s2 and ρ are fitted by MAP on the exact Laplace evidence. The objective and L-BFGS-B are the same as
pbo_v3's. The starts are the warm start, a fixed prior draw and one fresh prior draw per fit, and the best fit is kept.

**The told-𝒥 variant** uses the embedding on all coordinates plus the full ARD kernel on x_𝒥. This mirrors
pbo_v3_knownS, whose all-coordinate kernel also sees x_𝒥.

## 3. Every variant tried
R100 is the regret at 100 comparisons, in noise scales s, RE37 L50, seeds 0–9, written as mean ± SE = g∘h part + a part.
The references are from the v5_R3 logs:
- pbo_v3: **3.84 ± 0.41**
- pbo_v3_knownS: **3.65 ± 0.37**
- ours_v3_knownS: **0.30 ± 0.07**
- PM-PBO-SD (`sim_design_composite_v3_knownS`): **0.16 ± 0.03**

| # | Arm | Kernel | Round | R100 L50 | Other d |
| --- | --- | --- | --- | --- | --- |
| V1 | `pbo_v3_embed(_knownS)` | r = 10, unit directions (uniform on the sphere) × one lengthscale each (dimension-scaled LogNormal, dim r) | 1 | 15.68 ± 2.54 (told: 20.74 ± 0.65 = 5.17 + 15.57) | L20 14.4 / 12.4; native 0.55 / 0.52 |
| V1r4 | `pbo_v3_embed_r4(_knownS)` | as V1, r = 4 (= RE37's d0, an oracle rank) | 1 | 17.73 ± 3.54 (told 21.62 ± 0.53) | — |
| V2 | `pbo_v3_embedG(_knownS)` | r = 10, W_ij ~ N(0, 24/(rD)) (Garnett, Osborne & Hennig 2014); a prior draw has E‖WΔ‖² = 4, the value of the ARD kernel at its prior mode; 200 iterations | 2 | 34.58 ± 5.63 (**told 6.92 ± 0.80 = 4.73 + 2.19**) | — |
| V2+ | `pbo_v3_ardembed(_knownS)` | pbo_v3(_knownS) ARD kernel + ρ_e · V2 embedding (contains pbo_v3 as ρ_e → 0) | 2 | 28.28 ± 3.26 (told 10.75 ± 1.23) | L20 26.3 / 18.5; native 0.84 / 0.18 |
| O | `pbo_v3_oracleA_knownS` | **ORACLE (reference)**: W = the task's true lift matrix A (fixed), ARD lengthscales on A x, + told-𝒥 block | 1 | **0.92 ± 0.13 = 0.63 + 0.29** | L20 0.80 |
| O′ | `pbo_v3_oracleA` | **ORACLE, not told 𝒥**: pbo_v3's ARD kernel + ρ_e RBF_ARD(A x) | smoke (entry 7) | 2.78 ± 0.40 | L20 1.51 |
| — | V3: active subspace of the fitted ARD model, fixed, + ARD on the projections | offline only (d2), not run as a method | — | — | its subspace is random (share_A 0.05–0.10 vs 0.08 by chance) |

Paired at L50, seeds 0–9 (positive = the second-named arm better):

| Comparison | Mean ± SE | Seeds with the second arm better |
| --- | --- | --- |
| oracle_knownS − ours_v3_knownS | +0.62 ± 0.13 | 9/10 |
| oracle_knownS − PM-PBO-SD | +0.76 ± 0.14 | 10/10 |
| pbo_v3_knownS − oracle_knownS | +2.73 ± 0.44 | 10/10 |
| embedG_knownS − pbo_v3_knownS | +3.27 ± 0.80 | 9/10 (the learned embedding is worse) |
| pbo_v3 − oracleA (not told) | +1.06 ± 0.68 | 7/10 |

## 4. What was learned (faithfulness debugging)
1. **The oracle passes the sanity check, and no learned embedding does.** Told the true A, PBO closes 2.73 of the 3.35-s
   gap between pbo_v3_knownS and ours on the dev task. It still ends 0.62 s behind ours and 0.76 s behind PM-PBO-SD.
2. **Round-1 failure is identifiability, not an optimiser bug** (d1, offline, 100 logged duels × 5 seeds).
   - MAP from random starts reaches the same penalised evidence as MAP started at the true directions: the difference
     is −3 to +4 nats, with either sign.
   - Fits started at the truth drift away from it: share_A falls from 1 to 0.1–0.5.
   - So with 100 noisy duels in 50-D the evidence does not single out the 4-dim lift subspace.
   - In the runs, share_A (the fraction of the fitted metric inside rows(A)) stays at chance: 0.04–0.18 against 0.08.
3. **Round-2 failure is a degenerate MAP.** The Gaussian-W and ARD+embedding fits move to large amplitude with small
   ‖W‖ (ρ_e 30–140, row norms 0.02–0.3), which is an almost linear-quadratic model in Wx.
   - The recommendation goes to a cube corner: 66–100 % of coordinates sit at a bound, and x_𝒥 is at 0 or 1 although
     the optimum's x_𝒥 is interior.
   - It then stays there: embedG gives an identical x_rec from comparison 20 to 100.
   - This is the same failure family as MAP-SAAS in notes/34: type-II MAP over hundreds of kernel hyperparameters.
4. **Sparse-axis (SAAS) prior done by sampling was not built.**
   - The lift spreads every outcome direction over all D variables, each with a weight within 1/3–3 × its group mean
     (`Task._lift_matrix`). No axis-aligned lengthscale can switch a variable off for g∘h, so axis sparsity cannot
     lower g∘h's effective dimension.
   - Its only possible gain is finding 𝒥. The told-𝒥 arms already have 𝒥, and notes/34 found that exact
     evidence-based selection of 𝒥 (pbo_v4: 𝒥 recovered in 10/10) leaves PBO unchanged (3.81 vs 3.84).
   - The oracle arm shows what this PBO loop achieves given the exact linear subspace (a reference, not a bound).
5. **Development rounds:** 2 of 2 were used, and every variant is listed above. The freeze rule was fixed before round 2
   (ledger entry 5): freeze the family whose told-𝒥 arm has the lower L50 mean. It selected V2 (`embedG`).
   - **V2 failed the sanity criterion**: it is worse than pbo_v3_knownS by 3.27 s. It is frozen only as "the learned
     linear-embedding PBO we could build". Any report must state this failure.
   - The oracle arms are diagnostics. They use the task's ground-truth A in pbo_v3's kernel and show what this loop
     achieves when told the exact relevant linear subspace. They are a reference, not a competing method and not a formal
     upper bound (review notes/61 M2).
   - It is not a bound for methods that search in a low-dimensional subspace (REMBO, HeSBO, ALEBO, BAxUS), for fully
     Bayesian embedding models, or for finite-sample effects. None of those was tested.
   - Our method, by contrast, is told 𝒥 and runs about 150 simulations of h at d = 50 (ours_v3_knownS mean 149.5, range
     137–152 in the held-out logs). From those, A and h0 are identifiable.
6. **Presentation of the learned arm (review notes/61 S1).** It is a documented MAP failure, not "the embedding
   baseline":
   - `ardembed` nests pbo_v3 yet is about 7 s worse, because its starts never include the nested solution (ρ_e starts
     at 1, never near 0 or at the pbo_v3 MAP).
   - In the paper it appears only as an appendix row beside the oracle: "a MAP-fitted learned embedding (Garnett et al.
     2014) degenerates with 100 duels in 50-D".
7. **Protocol deviations (review notes/61 M6).**
   - Ledger entry 0 allowed one change in round 2. Round 2 changed three things: a Gaussian projection prior, an
     ARD + embedding family, and the L-BFGS limit 100 → 200.
   - The freeze rule was written before round 2's results.
   - The not-told oracle arm was added after round 2, and its dev result was seen before freezing.
   - Entry 2 planned 88 runs; 83 ran.

## 5. Settings table
| Setting | Value | How chosen |
| --- | --- | --- |
| rank r (learned) | 10 = max over held-out problems of d0 + \|𝒥\| | a priori (entry 0) |
| W prior (frozen V2) | N(0, 24/(rD)) per entry | a priori: matches the ARD prior mode's expected scaled distance |
| starts per fit | warm + fixed prior draw + 1 fresh draw | a priori |
| L-BFGS iterations | 100 (round 1), 200 (round 2 / frozen) | changed once, in round 2, because 85–90 % of round-1 fits hit the cap |
| oracle projection | the task's lift matrix A (rows on the simplex), ARD lengthscales dimension-scaled for d0 | by definition |
| everything else | identical to pbo_v3 | inherited |

## 6. Compute used
- Round 1: 83 runs. Round 2: 65 runs. Smoke: 15 runs. All on debug-QOS nodes; 3–4 minutes of wall time per batch.
- Two offline fits (d1 on the login node, about 12 min; d2 on a debug node, about 10 min).
- Run time per run at L50: oracle about 35 s; learned embeddings 30–200 s (pbo_v3 about 30 s).
