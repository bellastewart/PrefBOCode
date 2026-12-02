# 29 — Held-out evaluation of ours_v3_knownS: addendum declared before the run

Written 2026-11-30 17:31 PST by the manager, BEFORE launching K1–K5 and before any held-out log of the v3 code exists.
Pre-flight review: notes/28_preflight_review_v3.md (verdict GO WITH NAMED CHANGES; none touches our method).
Frozen method, cells, primary test and predictions: notes/26_method_v3.md (code hash e450d3c649c72ddc, snapshot code_snapshots/v5_R3). Unchanged.

Declared now, in addition to notes/26:
1. Besides the primary difference pbo_v3_knownS − ours_v3_knownS, report D against the BEST preference-only arm per cell
   (pbo_v3_knownS, pbo_v3, pbo_v2_beta1, whichever has the lower mean regret in that cell).
2. Report per cell whether g∘h is unimodal and whether the task is separable (reviewer's method), and show RE35 (multimodal) separately.
   A pass supports "simulator + design comparisons + known S on separable lifted tasks" and nothing wider.
3. K5 (residual baselines, run from code copy v2_584c521_baselines) : check its u_opt per cell against K1's; rescore if they differ.
4. Disclose: other workstreams ran v2-code arms on held-out problems before this run (diag_RE33/runs_pred: v2 arms on lifted RE34 and RE41 at d = 50;
   suite_baselines*: baseline arms on native held-out tasks). The v3 development agent did not see those results. No v3-code run on any held-out problem exists before this launch.
5. Baseline arms told S (residual_two_phase_{lin,wlin,trueg}_knownS, bope_then_refine_knownS) are being built by a separate agent on lifted RE37 only,
   were commissioned before this launch, and will be run on the same 23 cells and seeds from separately frozen code. Their code is frozen without
   that agent seeing any K1–K5 result.
6. K2 is run with NPAR=96 (memory); logs are counted against the task files afterwards; missing runs are reported, not silently dropped.
7. The sparse family (K4) is secondary: it missed its development criterion and cannot replace the primary result.
8. Outcome-GP non-convergence is not logged by the frozen code (reporting gap noted by the reviewer); not fixable without breaking the freeze.
