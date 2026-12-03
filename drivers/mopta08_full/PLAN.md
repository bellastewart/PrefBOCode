# MOPTA08 full run (frozen 2026-12-02, before any result)
- Task: identical to the 4-seed smoke (MOPTA08, chebyshev, bump on coords 0 1 2, lam 1.31, target_err 0.3, budget 100).
- Seeds 10-29 (20 new seeds; the smoke used dev seeds 0-3, which are NOT pooled).
- Code: workcopies/v8_mopta08 (hash 4f5e74095dde2415) and workcopies/v8_mopta08_btr (hash c63ff1826c031624), as in the smoke.
- Methods: MOCHI-Joint (ours_v3[_knownS]), MOCHI-Joint without outcome comparisons (sim_design_composite_v3[_knownS]),
  MOCHI-Staged (bope_then_refine[_knownS]), PBO (pbo_v3[_knownS]), MPBO (bope), Guess-g (residual_two_phase_lin[_knownS]),
  Given-g (residual_two_phase_trueg[_knownS]).
- Report: regret/s after 100 comparisons, mean +- SE over 20 seeds; paired differences vs PBO and Joint vs Staged; also
  the g∘h / a split. Table 1 MOPTA columns are replaced by these numbers whatever they show.
