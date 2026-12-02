# 28 — Pre-flight review of the frozen `ours_v3_knownS` held-out run (2026-11-30)

Reviewer scripts and outputs: `code/review_checks_v5/` (`p1_scan`, `p1_tasks`, `p3_knobs`, `p4_identity`, `p5_table`,
`p5_structure`, `p6_heldout_structure`). Nothing in the snapshot `code_snapshots/v5_R3` was modified. The only method
run made for this review was one RE37 rerun (lifted d = 20, `sim_design_composite_v3`, seed 0). On held-out problems
only method-free task properties were computed (hidden functions + scipy; `p6_heldout_structure.py`).

## Verdict: GO WITH NAMED CHANGES

No change to our method is required: no bug, no leakage and no protocol violation by the development agent was found,
and the development result reproduces. The named changes are all added baseline arms or reporting (section 7); none
breaks the freeze. The held-out job (K1–K3, K5; K4 optional) can be launched now, provided the ledger entry of
section 7-A is written before anyone reads K1 results.

The main caveat is about what the result will mean, not whether it is trustworthy: see section 5.

## 1. Protocol

**(a) No v3 method on a held-out problem.** Every run log (JSON with `task` + `method`) modified since 15:25 under
`prefBO/` and `prefbo_runs/` was scanned (`p1_scan.out`). Logs carrying the v3 code hashes (`0bd649727a0cbe74`,
`e450d3c649c72ddc`) exist only in `results_v5/{debug, dev_r1, dev_r2, dev_final, debug_r3}`, `v5_R3_dev` and
`warm_v5_R3_dev`, and every one has `task.problem = RE37`. 309 logs + 3 warm-up logs; 0 on any other problem.

6,089 logs on non-RE37 problems were written in the same period, all with other code hashes and from other
workstreams, not from the development agent's directories:
- `diag_RE33/runs_pred` (v2 code `584c521…`, 15:25–15:38): `ours_v2_beta1` / `pbo_v2_beta1` on **RE34 and RE41 lifted
  d = 50** (bump on 0–3, λ = 1, budget 60), 40 logs. This is not in the disclosure of notes/26 section 0.4, which lists
  only RE33 E2, lifted RE41 from the suite and the native breadth tasks.
- `audit/work/rerun_*` (v2 code): single reruns on RE34, RE41, RE42, RE61.
- `suite_baselines` (`86f912d7…`, 15:56–16:35) and `suite_baselines2` (`10a46bf5…`, 17:18–17:24, still being written
  while I scanned): baseline families on the native breadth tasks of all held-out problems, including
  `residual_two_phase_lin` / `_trueg` — the two K5 arms — and newer variants (`_sched`, `_wlin`, `bope_then_pick_k30`).
  So K5 on the six native held-out cells repeats existing runs, and baseline variants are currently being compared on
  held-out native tasks. That favours the baselines, not ours, but it must be disclosed.

I cannot attribute files to an agent other than by directory and code hash (one Unix user).

**(b) Logs map to earlier ledger entries.** First log mtime per directory against the entry time:
debug 15:36:04 (entry 2, 15:35:50); dev_r1 15:37:42 (entry 4, 15:37:12); dev_r2 16:12:34 (entry 6, 15:56:21);
dev_final 16:28:15 (entry 8, 16:26:59); debug_r3 17:00:29 (entry 14, 16:58:22; timing-run addendum 17:00:08);
v5_R3_dev 17:15:17 (entry 15, 17:13:38). Counts: 8 + 45 + 8 + 11 = **72** (as ledgered); round 3: **12** login-node
logs (6 smoke, 2 identity, 4 timing) + **225** node logs. The ledger says 13 + 225 = 310 runs; I count 12 + 225, total
**309**. Ledger entry times are self-reported; the file was last written 17:22.

**(c) Round 3 = entry 14 and nothing else.** `v5_R3` and `code_v5` both hash to `e450d3c649c72ddc` (recomputed).
`methods/v3.py` has not been modified since 15:32:51 (before round 1). The files changed for round 3 (mtime 16:58:23:
`laplace.py`, `methods/core.py`, `methods/__init__.py`, `methods/v2.py`) were diffed against `v2_584c521`: the round-3
content is the SAAS prior, the `a_dims` restriction of k_a and six registry entries, all behind `ka_saas` /
`ka_known_S` (default False). No snapshot of the round-1/2 state `0bd6…` was kept, so rounds 2 → 3 cannot be diffed
directly; behaviourally, `ours_v3` and `pbo_v3` (d = 20, seed 0) from `e450…` equal the `0bd6…` round-1 logs query by
query (192 / 100 queries, coordinate and regret differences exactly 0), and my own rerun of the third arm,
`sim_design_composite_v3` (d = 20, seed 0, 204 s, 0.60 GB), also equals its round-1 log exactly (`p4_rerun.out`).

**(d) Task files.** `frozen_heldout.json` was last written 16:38, before round 3. K1 = 23 cells × 10 seeds × 8 arms =
1,840; K2 = 460; K3 = 14 native bump breadth tasks × 10 × 3 = 420; K4 = 690; K5 = 460. Total 3,180 + 690. No duplicate
lines, seeds 0–9, budget 100, checkpoint 10, target error 0.3 everywhere; every K1/K2/K4/K5 cell is one of the 23 frozen
cells with the frozen λ and none is missing; K3 contains no frozen cell; no stray tasks. Deviations from notes/26 0.5,
both reductions: the four plain-v3 ablations (`_pool`, `_costaware`, `_nosim`, `_O30`) are not in any K file, and K3
has no plain v3 arms.

## 2. Leakage in the knownS path

The method receives exactly the index set: `S = list(self.task.cfg.a_coords)` at `methods/v2.py:147`, one line shared by
all three knownS arms. Nothing else from the task reaches a model or an acquisition: the other `self.task` /
`self.scorer` uses in `v2.py` / `v3.py` are the simulator call (`v2.py:371`), scoring after the recommendation is
chosen (`v2.py:394`), and the diagnostics block (`v2.py:396–433`, includes `task.A` at 419–427), whose results go only
into the log. No use of the bump centre, a, λ, c_a, s, A, x* or u_opt.

In lifted tasks `a` is evaluated on the first d0 coordinates of x itself (`task.py:156–165`), so S = {0, 1, 2} is the
true dependence set in x and says nothing about the grouping of the other variables in A. Recommendation is the
maximiser of the posterior mean only (`v2.py:383–391`).

## 3. Fairness of `pbo_v3_knownS`

Implementation is symmetric. It is the joint kernel with y := x (`v2.py:152–153, 182–183`): s²[k_all(x) + ρ·k_S(x_S)],
k_all with the dimension-scaled prior for D, k_S with the prior for |S|, ρ ~ LogNormal(0, 1.5) — the same priors,
bounds, two-start 60-iteration fit, candidate search and recommendation as `ours_v3_knownS`. The logged method
configurations of the knownS arms are identical field by field (`p3_knobs.py`). Fitted ρ at d = 50: median 27, range
13–120, not at a bound; k_S lengthscales 0.53–0.56 (ours: 0.45–0.54); 5 % of its fits hit the iteration limit (ours 0 %).

The small gain from S at d = 50 is inherent, not an implementation weakness. Mean regret parts of `pbo_v3_knownS` by
checkpoint at d = 50: the a part is 0.19 s by comparison 40 and 0.16 s at 100 — the same level as ours (0.22 s). The
whole deficit is the g∘h part: 5.4 s at 10 comparisons, 3.49 s at 100, still falling. S carries no information about
that part.

I did not identify a preference-only use of S that should do materially better, and I did not run one; no additional
preference-only arm is required. Required instead (reporting): show `pbo_v3` and `pbo_v2_beta1` beside it and report D
against the best preference-only arm per cell.

## 4. Bugs that could inflate ours at high d

- **Scoring.** Final U, regret and both parts recomputed from the task for all 270 budget-100 logs: maximum difference
  from the logged values 0.0 (same task code, so this checks the log, not the task). Independently: a(x) coded by hand
  agrees exactly; rows of A sum to 1; 128 L-BFGS starts on U at d = 20 and 50 do not beat the cached optimum (−0.0000 s).
- **Simulations.** `ours_v3_knownS` and `sim_design_knownS` use 152 at d = 50 (102 initial + 50), 87–89 at d = 20,
  45–52 at d = 4. BOPE (rescored logs): 152 at comparison 100. Residual baselines: 60 at native d = 4 (same cap). Equal.
- **Confound check.** Fires rarely: stage-2 outcome duels in `ours_v3_knownS` total 4 / 0 / 2 over ten seeds at
  d = 50 / 20 / 4. N_O = 9.4 at d = 50. Logic at `v3.py:178–185` matches the description.
- **Fallbacks.** `fit_failures` = 0 and no `refresh_failed` entry in any of the 270 logs. Share of fits at the
  iteration limit at d = 50: knownS arms 0 / 0 / 5.1 % (ours / sim_design / pbo); plain v3 ≤ 0.7 %; sparse 37–47 %.
  Reporting gap: outcome-GP non-convergence messages are counted in `M.FIT_FAILURES` but not written by the v2/v3
  result (`v2.py:506` copies only `count`).
- **Determinism.** Login-node and compute-node runs of seed 0 at d = 50 are identical query by query for
  `ours_v3_knownS` (252 queries), `pbo_v3_knownS` and `ours_v3_sparse`.
- **Time / memory.** Longest development run 382 s (d = 50); peak 0.88 GB (agent's `mem.log`). Not measured for
  m = 3 or 5 outcomes. The driver has no per-run timeout; missing logs must be counted after the job.

## 5. The development result, and what the task rewards

Recomputed from `v5_R3_dev` + round-1 seeds (`p5_table.out`), d = 50: `ours_v3_knownS` 0.30 ± 0.07 s (0.08 + 0.22),
`sim_design_knownS` 0.16 ± 0.03, `pbo_v3_knownS` 3.65 ± 0.37; pbo − ours = **+3.35 ± 0.41 s, 10/10**, exact one-sided
Wilcoxon p = 0.001, smallest seed difference +1.22 s. d = 20: 0.29 s, difference +0.49 ± 0.11 (9/10). All reported
numbers reproduce.

Why regret is flat in d (`p5_structure.out`, method-free):
- The lifted RE37 optimum is not a vertex (49 % of the non-S coordinates of x* at a bound; best of 20,000 corners is
  1.0 s short on g∘h at d = 50; cube centre 13.1 s).
- But g∘h is unimodal for a local optimiser: all 128 L-BFGS starts (random points and corners) reach the same maximum.
- And the task is separable: x_S at the bump centre with the other coordinates maximising g∘h has regret 0.003 s.

So once S is known the problem is "maximise a unimodal g∘h with a simulator" plus "learn a 3-dimensional concave bump
from duels". BOPE's recommendations show a similar share of coordinates at bounds (0.47–0.81). The task rewards any
simulator method that is told S; it does not discriminate our method from simpler ones.

The same holds for the frozen held-out cells (`p6_heldout_structure.out`, 32 starts per cell): at d = 50, RE41, RE34,
RE42 and RE61 are unimodal (all starts reach the best g∘h) and separable to 0.000–0.003 s. **RE35 is the only
exception**: 3 % of starts reach the best local maximum found, median deficit 2.6 s, and my 32 starts did not reach the
cached x* on g∘h.

## 6. Held-out design

The pooled exact Wilcoxon over ten per-seed means is valid (smallest attainable p = 0.001) and the per-problem tests
with Holm are appropriate. Points to state with the result:
- The pooled mean is in units of s across five problems; one problem can carry it. Report all five.
- Four of the five d = 50 problems share the development task's structure (section 5), so a pass is expected by
  construction and supports "simulator + design duels + known S on separable lifted tasks", nothing wider.
- RE61's matched λ is not monotone in d (4.09 at d = 20 against 1.86 and 1.79); method-free, already noted in notes/26.
- The screening rule is method-free and was frozen before round 3; I found no reason to change the cell list.

## 7. Named changes

None concerns our method.

**A. Added baseline arms (do not break the freeze; the held-out run need not wait).** A sceptical referee will require
simple simulator methods that are also told S; K5's residual baselines and K2's `bope_then_pick` are not. Register
these in the ledger now, by name and definition:
1. `residual_two_phase_lin_knownS`, `residual_two_phase_trueg_knownS`: the existing baselines with the residual GP on
   x_S only — in `v2_584c521_baselines/pmpbo/methods/baselines.py:588`, `LP.Kern("plain", dim=|S|)` applied to
   `X[:, S]`, prior location for |S|; everything else unchanged.
2. `bope_then_refine_S`: BOPE unchanged for half the budget; then design duels with latent ĝ(ĥ(x)) as fixed prior
   mean plus a GP on x_S (same priors), v3 continuous candidate search, recommendation by the posterior mean.

They can be run afterwards from separate code on the same cells and seeds without compromising the pre-registration,
on three conditions: the definition is in the ledger before K1 results are read; their code is developed and
smoke-tested on RE37 only and its hash frozen by someone who has not seen held-out results for these arms; and the
simulated human is the same (it is, by seed: `human.py`, rng `[seed, 7919]`) with `u_opt` checked equal per cell.
The primary test does not involve them.

**B. Reporting changes, declared before the run.**
1. D against the best preference-only arm per cell (`pbo_v3_knownS`, `pbo_v3`, `pbo_v2_beta1`) as a sensitivity analysis.
2. Per-cell method-free reference levels extended by separability and unimodality of g∘h (section 5); RE35 shown separately.
3. The claim is scoped to the known-S information setting; `sim_design_composite_v3_knownS` is shown as the simpler
   method that did as well in development.
4. K5: the baselines copy caches only 8 of the 23 held-out optima; after the run, check `u_opt` per cell against K1
   logs (or rescore K5 recommendations with the v5_R3 scorer). State that K5's native cells repeat earlier runs.
5. Disclose the other workstreams' runs on held-out problems (section 1a), the dropped ablations, the 309 vs 310 run
   count, and that the `0bd6…` code state was not snapshotted.

**C. Operational.** Run K2 with NPAR=96; after the job count logs per file (1,840 / 460 / 420 / 460) and read
`slurm_logs/*.runs.err` for `FAILED:` lines; per-run time for m = 3 and 5 is unmeasured.

## 8. Not verified

- Who wrote each non-RE37 log (directory and hash only).
- Round-2 → round-3 source diff (no `0bd6…` snapshot); only behavioural identity on three arms at d = 20.
- That no stronger preference-only use of S exists — argued from the regret split, not tested.
- Time and memory on held-out problems, and BOPE memory at d = 50.
- The K5 baselines on any lifted task.
