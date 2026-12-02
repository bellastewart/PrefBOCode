# v7 embedding-baseline development ledger (append-only; notes/58a)

Code: /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed_dev (copy of frozen v5_R3, hash e450d3c649c72ddc, copied 2026-12-01).
Development problem ONLY: RE37 chebyshev, bump on 0-2 (the notes/26 dev task): native (lam 3.93), L20 (lam 3.14), L50 (lam 3.12).
Held-out problems (RE33, RE34, RE35, RE41, RE42, RE61) are never run here.

## Entry 0 (before any run) — protocol
- Arms: pbo_v3_embed (r = 10), pbo_v3_embed_knownS (r = 10, + ARD on x_S), sensitivity r = 4 (= RE37's native dimension, i.e.
  an oracle rank on the dev task; a held-out problem has d0 in 3..7, so r = 4 cannot be the frozen choice by itself),
  pbo_v3_oracleA_knownS (ORACLE: the true lift matrix as fixed projection; ceiling of any linear-embedding PBO).
- r = 10 chosen a priori: >= d0 + |S| for every held-out problem (max 7 + 3), the dimension of the subspace U depends on.
- Everything else = pbo_v3 (same loop, candidates, pair rule, beta = 1, recommendation, budget 100, checkpoints 10, seeds).
- Sanity criterion (fixed now): on RE37 L50, seeds 0-9 paired, pbo_v3_embed_knownS beats pbo_v3_knownS by >= 1 s and >= 2 SE
  at 100 comparisons (and the not-told arm beats pbo_v3 likewise). If the ORACLE arm does not beat pbo_v3_knownS, no
  linear-embedding PBO can be expected to, and the sanity check is reported as "not applicable" rather than tuned for.
- At most 2 development rounds. Round 2 only if r = 10 fails the sanity criterion while the oracle passes; one change, stated here first.
- Identity check: pbo_v3 and pbo_v3_knownS from the v7 copy must reproduce v5_R3 logs (same x_rec / regret) on RE37.

## Entry 1 — functional test (login node, 16 s): pbo_v3_embed_knownS RE37 L20 seed 0, budget 10 -> runs, logs embed diagnostics. Code hash c4a689bb36bde7ba.
## Entry 2 (before) — round 1 batch, tasks results_v7_embed/tasks/r1_dev.tasks (88 runs): L50 seeds 0-9 x {embed, embed_knownS, embed_r4,
   embed_r4_knownS, oracleA_knownS}; L20 seeds 0-4 x {embed, embed_knownS, oracleA_knownS}; native seeds 0-4 x {embed (r = min(10, 4) = 4), embed_knownS};
   pbo_v3 L50 seeds 0-5 and pbo_v3_knownS L50 seeds 0-1 (identity vs v5_R3_dev logs for seeds 5 / 0-1; seeds 0-4 complete the pbo_v3 pairing).
   Expectation: oracle << pbo_v3_knownS (3.65 s) at L50, near native-level (<1 s); embed_knownS between; r4 better than r10 if MAP overfits.

## Entry 3 (after round 1; 83 runs, not 88 as written in entry 2; debug job 62348970, 3 min wall, 0 failures, hash c4a689bb36bde7ba)
RE37 L50, R100 in s (mean ± SE, seeds 0-9 unless noted): embed (r10) 15.68 ± 2.54 = 5.51 + 10.17; embed_knownS 20.74 ± 0.65;
embed_r4 17.73 ± 3.54; embed_r4_knownS 21.62 ± 0.53; ORACLE oracleA_knownS 0.92 ± 0.13 = 0.63 + 0.29; pbo_v3 (v7 code, s0-5) 3.77 ± 0.70;
pbo_v3_knownS (v5_R3 logs, s0-9) 3.65 ± 0.37. L20 (s0-4): embed 14.42, embed_knownS 12.40, oracle 0.80. Native (s0-4): embed 0.55, embed_knownS 0.52.
Identity: pbo_v3 s5, pbo_v3_knownS s0/s1 from v7 reproduce v5_R3_dev logs exactly (all checkpoints x_rec/regret and all queries).
Diagnosis from logs: learned directions never approach the lift subspace (share_A 0.04-0.18 vs 0.08 for a random metric), the 10 ls_e
stay equal near the prior mode, s2 runs to 30-160 (overconfident fit), 85-90 % of hyperparameter fits stop at the 100-iteration limit.
Sanity criterion FAILED by the learned embedding; the ORACLE passes it (by +2.7 s). Round 1 learned-embedding variant = not faithful/strong.
Next: offline check (no new runs) whether the evidence prefers the true subspace on logged duels (optimisation vs identifiability).

## Entry 4 — offline checks on logged duels (no method runs; d1_offline_evidence.{py,out}, d2_offline_variants.{py,out})
- d1: rank-r sphere-prior kernel on the 100 duels of pbo_v3_knownS (RE37 L50, seeds 0-4): MAP from random starts reaches the same
  penalised evidence as MAP started at the TRUE lift directions (difference -3..+4 nats, either sign), and the fit started at the truth
  drifts away from it (share_A 1 -> 0.1-0.5). The evidence does not identify the 4-dim lift subspace from 100 duels: the round-1 failure is
  an identifiability limit of a MAP-fitted embedding, not an optimiser bug.
- d2: posterior-mean correlation with the true U on 512 uniform + 512 group-spread test designs (40 / 100 duels): ARD (pbo_v3_knownS
  kernel) 0.84-0.96; ORACLE 0.80-0.96; V1 (round-1 sphere prior) -0.3..0.71; V2 (Gaussian W prior, Garnett et al. 2014) 0.0..0.92, better at
  100 duels; V3 (active subspace of the ARD model) ~ARD but its subspace is random (share_A 0.05-0.10 vs 0.08 chance).
## Entry 5 (before) — round 2 (last round). Code hash e4e15054e2122428. Variants (all r = 10, 200 L-BFGS iterations per start):
  pbo_v3_embedG(_knownS) = Gaussian prior on W (Garnett et al. 2014) alone; pbo_v3_ardembed(_knownS) = the pbo_v3(_knownS) ARD kernel
  + rho_e * Garnett embedding (unit-tested: rho_e -> 0 gives exactly the pbo_v3_knownS kernel and prior), so it cannot be worse in model
  class than pbo_v3. Runs: L50 seeds 0-9 x 4 arms; L20 and native seeds 0-4 x ardembed(_knownS); 1 identity rerun of round-1
  pbo_v3_embed_knownS s0. Expectation: ardembed ~ pbo_v3 (+-0.5 s), embedG worse than pbo_v3; neither reaches the oracle (0.92 s).
  Freeze rule (fixed now): the family (embedG or ardembed) with the lower mean R100 of its told-S arm at L50 (seeds 0-9) is frozen as
  THE embedding baseline (both told/not told). The oracle arm is frozen as a diagnostic ceiling in either case.

## Entry 6 (after round 2; debug job 62349511, 4 min, 65 runs, 0 failures, hash e4e15054e2122428)
RE37 L50 R100 (s0-9): embedG 34.58 ± 5.63; embedG_knownS 6.92 ± 0.80 = 4.73 + 2.19; ardembed 28.28 ± 3.26; ardembed_knownS 10.75 ± 1.23.
L20 (s0-4): ardembed 26.34, ardembed_knownS 18.47. Native (s0-4): ardembed 0.84, ardembed_knownS 0.18. pbo_v3 L50 s6-9 3.94 (s0-9 pooled 3.84 ± 0.41).
Identity: round-1 pbo_v3_embed_knownS s0 rerun under the round-2 code gives the same 100-comparison regret (20.76).
Mechanism (logs): the MAP drives the embedding into the "large amplitude x long lengthscale" limit (rho_e 30-140, |W rows| 0.02-0.3), i.e.
an almost linear/quadratic model in W x; the recommendation goes to a corner of the cube (66-100 % of coordinates at a bound, x_S at
0/1 while the optimum's x_S is interior) and stays there (embedG: identical x_rec from comparison 20 to 100). share_A stays at chance.
Verdict: NO learned-embedding variant passes the sanity check; all are WORSE than pbo_v3(_knownS) at L50. Dev rounds exhausted (2/2).
Freeze rule (entry 5) selects the embedG family (told-S 6.92 < 10.75). It is frozen as the "learned-embedding PBO" arm WITH this dev
failure stated. The ORACLE arm (true A) passes the sanity check (0.92 vs 3.65) and becomes the informative ceiling.
## Entry 7 (before) — smoke test, no design change: add the not-told ORACLE arm pbo_v3_oracleA = pbo_v3's ARD kernel + rho_e RBF_ARD(A x)
(fixed true A; a(x_S) can only be learned through the ARD part, as for pbo_v3). RE37 L50 s0-9, L20 s0-4. Not a development round.

## Entry 8 (after smoke) — pbo_v3_oracleA (not told S): L50 2.78 ± 0.40 (pbo_v3 − oracleA +1.06 ± 0.68, 7/10); L20 1.51. Code hash b71bd8bcdfc23a1b.
## Entry 9 — FREEZE: code_snapshots/v7_embed (read-only), hash b71bd8bcdfc23a1b, diff -r vs v7_embed_dev empty, data caches byte-identical
to v5_R3. Tests: 11 passed (test_embed.py, test_models.py). Held-out task files: baselines/tasks_embed/E1_oracle.tasks (340),
E2_learned_embedding.tasks (460). NOT launched. Pre-registration draft: notes/58; implementation note: notes/58a.

## Entry 10 (before; review notes/61 M1) — rerun under the frozen hash b71bd8bcdfc23a1b in the held-out working copy
workcopies/v7_embed_heldout (cp -a of the snapshot; diff empty): RE37 L50 oracleA_knownS s0,s1; embedG_knownS s0; embedG s0
(tasks/M1_rerun.tasks). Must equal the dev logs (c4a689bb / e4e15054) at every checkpoint.
## Entry 11 (after M1 rerun; debug job 62350208) — all 4 reruns under b71bd8bcdfc23a1b are IDENTICAL to the dev logs at every checkpoint
(x_rec, regret) and in every query: oracleA_knownS s0 1.475 s, s1 0.391 s (dev logs c4a689bb); embedG_knownS s0 10.497 s, embedG s0
46.627 s (dev logs e4e15054). The development numbers in notes/58a therefore stand for the frozen code. Workcopy caches still
byte-identical to v5_R3.
## Entry 12 — protocol deviations (review notes/61 M6), recorded: entry 0 allowed ONE change in round 2; round 2 changed three things
(Gaussian projection prior, ARD + embedding family, L-BFGS limit 100 -> 200). The freeze rule was written before round-2 results. The
not-told oracle arm was added after round 2 and its dev result seen before freezing. Entry 2 planned 88 runs; 83 ran (counting error).
## Entry 13 — HeSBO floor script results_v7_embed/hesbo_floor/hesbo_floor.py (sha256 dd3bc315...), functional test on the DEV task only
(RE37 L50, seed 0, d_e = 10, login node, 2 s): floor 3.88 s (g∘h 3.88 + a 0.00). Held-out floors not computed before freezing notes/62.
## Entry 14 — notes/62 FROZEN (sha256 82776b1a..., read-only) at 01:51; held-out launch 01:52, interactive job 62350410 (nid200015),
driver drivers/node_run.sh TAG v7_embed_heldout, 800 runs + S5 HeSBO floor. Outcomes not opened.
## Entry 15 — held-out job 62350410 finished 02:00 (8 min): 800/800 logs (oracleA_knownS 170, oracleA 170, embedG_knownS 230, embedG 230),
all hash b71bd8bcdfc23a1b, 0 FAILED lines; S5 HeSBO floor 150/150 rows, exit 0. Workcopy diff vs snapshot empty; caches identical to v5_R3.
Outcomes NOT opened (left for the independent analyst).
