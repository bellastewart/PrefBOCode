# Task 1 pre-specification (written 2026-12-01 BEFORE any checkpoint curve or first-hit time was computed)

Status: EXPLORATORY / descriptive. Not part of any pre-registration.
What the author had already seen: final (100-comparison) means at d=50 in the paper (Table 3, Fig. 2); not the
checkpoint curves and not any per-run hitting time.

Data: held-out five problems (RE34, RE35, RE41, RE42, RE61), d in {native (3-7), 10, 20, 50}, seeds 0-9,
v5_heldout_knownS (+ v5_K6_baselines for BtR). Checkpoints every 10 comparisons (10..100). Regret in noise scales
(regret / noise_scale_s); RE35-native rescoring shift (+0.0943 s) applied as in the paper's figure scripts.
RE33 excluded (its d=50 cell failed; not in the paper's held-out set).

Targets eps in {1, 2, 3} noise scales (the referee's values; chosen before looking). Justification:
 - 1 s: a utility gap the simulated engineer orders correctly with prob sigma(1)=0.73 (eq. bt), i.e. about the
   resolution of one comparison;
 - 3 s: 30% of the 10-s cost of ignoring a (set by construction), so a run below 3 has captured most of a's value;
 - all three are well below the 10-s regret of argmax g∘h, so they can only be reached by learning a.
Figure target: eps = 2 (the middle value), fixed now. eps = 1, 3 in tables only.

Per run: T_eps = first checkpoint budget n in {10,...,100} with regret(n) <= eps; censored at 100 if never.
Sensitivity: "settled" time = first n after which regret stays <= eps through 100.
Summary per method x d level (pooled 5 problems x 10 seeds = 50 runs; also per problem in CSV):
 (a) fraction reaching eps by 100 (Wilson 95% CI);
 (b) Kaplan-Meier median of T_eps (">100" if the KM curve never drops to 0.5).
Methods: ours_v3_knownS (PM-PBO), sim_design_composite_v3_knownS (PM-PBO-SD), bope_then_refine_knownS (BtR),
pbo_v3_knownS (PBO told J), pbo_v3 (PBO not told), bope (BOPE); tables also sim_design_composite_v3 and ours_v3
(not told). Figure: PM-PBO, PM-PBO-SD, BtR, PBO told, PBO not told; panel (a) KM median, panel (b) fraction reached.
Secondary (d range): suite_lift (v2 arms; RE37 dev problem + RE41; d native/10/20) reported in the note only.
