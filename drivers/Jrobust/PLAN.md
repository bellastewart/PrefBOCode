# Relevant-variable robustness (frozen 2026-12-02, before any result)
Question: how do MOCHI-Joint (ours_v3_knownS), MOCHI-Staged (bope_then_refine_knownS) and PBO (pbo_v3_knownS) do
when the list of relevant variables they are told is wrong? True list: {0,1,2}. Test problems RE34/35/41/42/61 at d=50,
seeds 0-9, budget 100, identical task settings to the reported d=50 runs (v5_heldout_knownS, v5_K6_baselines).
Told lists (fixed by random.Random(20261202) over 3..49 before any run):
  superset6  {0,1,2,7,39,40}; superset10 {0,1,2,6,7,8,15,21,39,40}; partial2 {0,1}; wrong3 {19,26,31}.
Code: workcopies/v10_J_R3 (= code_snapshots/v5_R3 + --told-S), workcopies/v10_J_btr (= v2_584c521_baselines3 + --told-S).
Repro gate: seed 0 of every problem and method, run (a) with no --told-S and (b) with --told-S 0 1 2; both must match the
logged final regret of the reported runs exactly; if not, the robustness numbers are not used.
Report: regret after 100 comparisons, mean +- SE over problems x seeds, next to the true-list and no-list results.
Reported whatever they show.
