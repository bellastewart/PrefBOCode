# Hidim side study: report (2026-12-03)

Side study only; nothing goes into the paper. Paper repo, existing outputs, caches and workcopies untouched (new workcopies
`workcopies/v14_hidim{,_btr}` are `cp -a` of v8_mopta08{,_btr} plus `pmpbo/hidim_problems.py` and 10 appended lines in
`eng_problems.py`). No contact with anyone. Only my own Slurm jobs touched (m1266 CPU; interactive first, then regular;
whole nodes, no arrays). Mazda binaries: sha256 verified against PROVENANCE.txt every process, private copy, fresh temp dir,
`unshare -rn`, refuses to run without a Slurm job (never on the login node).

Pre-registration: `PREREG.md` (sha256 372c1094…, recorded in `PREREG.sha256` before any screening number). Changes after
recording: `PREREG_CHANGES.md` (Mazda thread-lock fix before any screening row; gate/sync step in pilot_job.sh; run order
changed on the user's request to put p35, p38, p39 ahead of Mazda/Truss200; remaining loose-rule CEC tasks launched after).
Analysis scripts hashed in `ANALYSIS.sha256` before results were opened (`summary_hidim.py` added later, it only re-tabulates).

## 1. Exclusions before screening
- CEC2020 p26 gearbox: discrete in effect (BOCoDe rounds every input).
- CEC2020 p7: constraints vacuous (|h| − 1e12), one meaningful outcome left.
- PowerElectronics (EngiBench): extra package not installed (would need new downloaded code).
- AntennaArray, ORPD: mixed/discrete inputs (user rule).
- Rover, Portfolio, CifarAttack, HPO/LassoBench, NAS, control, synthetic, feed ration p51–p57: user rule.
- Truss25/72/120, MOPTA08, BikeBench: already done.

## 2. Mazda choices (fixed before any method result)
Constraints sign-flipped (binary writes g ≥ 0 feasible; c = −g). Total mass dropped (exact sum of car masses). Common-gauge
count dropped: integer step function (values 1–20 SCA, 0–5 3-car on 512 Sobol designs); a random single-coordinate step
changes it in 0 % / 1.6 % / 17 % of cases at step 1e-6 / 1e-2 / 1e-1 (SCA; 3-car 0 / 0 / 1.6 %) — piecewise constant with jumps,
not GP-smooth (same reason MOPTA08 drops its integer count). Outcomes: SCA (−mass_SUV, −mass_SV, −KS50, −viol), m = 4;
3-car (−mass_SUV, −mass_LV, −mass_SV, −KS50, −viol), m = 5. FD step 1e-3 (outputs printed to 1e-8; stable 1e-2…1e-4, fails at 1e-6).

## 3. Repro gate
MOPTA08 cell A seed 10 (pbo_v3, ours_v3_knownS, bope_then_refine_knownS) rerun in the new workcopies: every query, every
checkpoint U_rec and the final result identical to v9_mopta08_full (`repro_gate.jsonl`). Gate checked again at every pilot launch.

## 4. Screening (MOPTA08 procedure, cell 0 1 2; no fallback needed)
`strict5` = (i)–(v) all pass; `MOPTA rule` = rule MOPTA08 was admitted under (λ matched; fails ⊆ {(ii), centre, (v)}); gate = MOPTA rule.
Power problems: cube centre is NaN (physical 0 at x = 0.5 gives NaN constraints); reported, not used.

| problem | d | m | cells | λ | (i) cost | (ii) min near-max | (iii) corner | (iv) sdU/s | (v) uopt chk | centre | strict5 | MOPTA rule | fails |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HD_CEC_p33 | 30 | 3 | [0, 1, 2] | None | – | – | – | – | – | – | False | False | cost at lambda=20 is -780341780.86 s < 10 s |
| HD_CEC_p34 | 118 | 3 | [0, 1, 2] | 0.85 | 10.10 | 0.72 | 9.94 | 5.69 | 0.045 | nan | False | True | min cost over near-maximisers >= 3 s; cube centre >= 3 s; cached optimum not beaten (> 0.01 s) |
| HD_CEC_p35 | 153 | 3 | [0, 1, 2] | 1.96 | 9.98 | 7.30 | 14.12 | 6.82 | -0.006 | nan | True | True | cube centre >= 3 s |
| HD_CEC_p36 | 158 | 3 | [0, 1, 2] | 0.928 | 10.08 | 1.06 | 6.46 | 4.38 | -0.085 | nan | False | True | min cost over near-maximisers >= 3 s; cube centre >= 3 s |
| HD_CEC_p37 | 126 | 3 | [0, 1, 2] | 1.09 | 10.13 | 1.06 | 8.29 | 3.95 | -0.075 | nan | False | True | min cost over near-maximisers >= 3 s; cube centre >= 3 s |
| HD_CEC_p38 | 126 | 3 | [0, 1, 2] | 0.848 | 10.04 | 5.78 | 6.05 | 3.81 | -0.034 | nan | True | True | cube centre >= 3 s |
| HD_CEC_p39 | 126 | 3 | [0, 1, 2] | 0.875 | 10.07 | 6.37 | 6.09 | 3.80 | -0.040 | nan | True | True | cube centre >= 3 s |
| HD_CEC_p40 | 76 | 3 | [0, 1, 2] | 3.52 | 10.04 | 4.34 | 31.94 | 22.85 | -0.033 | nan | True | True | cube centre >= 3 s |
| HD_CEC_p41 | 74 | 3 | [0, 1, 2] | 1.31 | 10.09 | 4.32 | 16.15 | 5.46 | -0.028 | nan | True | True | cube centre >= 3 s |
| HD_CEC_p42 | 86 | 3 | [0, 1, 2] | 2.48 | 10.05 | 0.74 | 23.09 | 16.75 | -0.025 | nan | False | True | min cost over near-maximisers >= 3 s; cube centre >= 3 s |
| HD_CEC_p43 | 86 | 3 | [0, 1, 2] | 0.515 | 10.06 | 0.26 | 8.68 | 6.12 | -0.037 | nan | False | True | min cost over near-maximisers >= 3 s; cube centre >= 3 s |
| HD_CEC_p44 | 30 | 3 | [0, 1, 2] | 5.64 | 10.59 | 10.59 | 85.62 | 14.93 | 0.235 | 357.84 | False | True | cached optimum not beaten (> 0.01 s) |
| HD_CEC_p45 | 25 | 3 | [0, 1, 2] | 10.2 | 9.96 | 9.96 | 42.04 | 25.01 | 0.041 | 11.96 | False | True | cached optimum not beaten (> 0.01 s) |
| HD_CEC_p46 | 25 | 3 | [0, 1, 2] | 2.38 | 10.01 | 0.26 | 15.25 | 6.59 | 0.003 | 3.01 | False | True | min cost over near-maximisers >= 3 s |
| HD_CEC_p47 | 25 | 3 | [0, 1, 2] | 6.16 | 10.18 | 2.53 | 32.44 | 15.99 | 0.023 | 9.99 | False | True | min cost over near-maximisers >= 3 s; cached optimum not beaten (> 0.01 s) |
| HD_CEC_p48 | 30 | 3 | [0, 1, 2] | 2.43 | 10.12 | 0.34 | 15.28 | 6.48 | -0.025 | 6.29 | False | True | min cost over near-maximisers >= 3 s |
| HD_CEC_p49 | 30 | 3 | [0, 1, 2] | 3.84 | 10.11 | 7.10 | 25.51 | 9.79 | -0.098 | 5.73 | True | True |  |
| HD_CEC_p50 | 30 | 3 | [0, 1, 2] | 4.04 | 10.15 | 1.27 | 25.43 | 10.03 | -0.097 | 8.02 | False | True | min cost over near-maximisers >= 3 s |
| HD_CEC_p6 | 38 | 3 | [0, 1, 2] | 1.28 | 10.07 | 4.94 | 4.06 | 4.14 | -0.002 | 10.68 | True | True |  |
| HD_MAZDA | 222 | 5 | [0, 1, 2] | 1.42 | 10.15 | 3.15 | 6.92 | 4.48 | 0.048 | 24.13 | False | True | cached optimum not beaten (> 0.01 s) |
| HD_MAZDA_SCA | 148 | 4 | [0, 1, 2] | 1.56 | 10.04 | 1.89 | 6.17 | 4.83 | -0.003 | 18.88 | False | True | min cost over near-maximisers >= 3 s |
| HD_TRUSS200 | 200 | 2 | [0, 1, 2] | 1.26 | 10.28 | -0.27 | 28.26 | 5.50 | -0.101 | 14.22 | False | True | min cost over near-maximisers >= 3 s |

Excluded at screening: p33 only (λ cannot be matched; g∘h has a huge spike). All other 21 pass the gate; strict5 passes:
p6, p49, p35, p38, p39, p40, p41.

## 5. Pilot (6 arms × seeds 0–9, budget 100; 1,200 runs, 0 failed)
Run order (after the user's priority change): Mazda_SCA → p35 → p38, p39 → Mazda, Truss200 → p34, p37, p36, p42, p43
(small CEC tasks p6, p44–p50, p40, p41 ran earlier). **HD_MAZDA**: 20/60 done (PBO arms only); its regular job 62518856 is
still running (started 13:56, 14 h limit; MOCHI arms at d = 222 with 496 simulations, ETA roughly 19:00–21:00 by scaling Mazda_SCA).
Add it with `python summary_hidim.py HD_MAZDA` / `python analyze_hidim.py results_mazda.md HD_MAZDA` when it finishes.

Regret / s at n = 100 (mean over 10 seeds) and one-sided exact Wilcoxon p (MOCHI < PBO), from `summary_all.md`:

| task | Joint+S | Staged+S | PBO+S | Joint | Staged | PBO | p J+S<PBO+S | p S+S<PBO+S | p J<PBO | p S<PBO |
|---|---|---|---|---|---|---|---|---|---|---|
| HD_MAZDA_SCA | 3.43 | 6.08 | 13.36 | 12.71 | 9.75 | 14.47 | 0.001 | 0.003 | 0.138 | 0.003 |
| HD_TRUSS200 | 89.58 | 4.62 | 6.54 | 7.13 | 7.11 | 5.73 | 0.999 | 0.019 | 0.812 | 0.577 |
| HD_CEC_p6 | 0.86 | 1.39 | 2.60 | 2.28 | 2.28 | 2.54 | 0.002 | 0.080 | 0.423 | 0.461 |
| HD_CEC_p44 | 5.96 | 6.29 | 8.32 | 8.31 | 8.16 | 9.66 | 0.116 | 0.080 | 0.161 | 0.278 |
| HD_CEC_p45 | 4.39 | 5.65 | 9.36 | 5.57 | 4.26 | 6.03 | 0.001 | 0.042 | 0.246 | 0.007 |
| HD_CEC_p46 | 5.90 | 3.82 | 7.95 | 4.73 | 4.39 | 6.37 | 0.014 | 0.003 | 0.032 | 0.002 |
| HD_CEC_p47 | 4.37 | 4.48 | 7.61 | 5.88 | 4.47 | 6.63 | 0.010 | 0.001 | 0.188 | 0.007 |
| HD_CEC_p48 | 4.72 | 3.81 | 7.13 | 5.34 | 3.92 | 8.14 | 0.010 | 0.002 | 0.002 | 0.001 |
| HD_CEC_p49 | 5.13 | 4.90 | 7.63 | 5.92 | 4.37 | 7.97 | 0.007 | 0.014 | 0.014 | 0.001 |
| HD_CEC_p50 | 4.14 | 3.59 | 7.28 | 5.19 | 3.84 | 7.24 | 0.014 | 0.005 | 0.065 | 0.003 |
| HD_CEC_p34 | 3.22 | 3.90 | 5.64 | 3.81 | 3.55 | 5.68 | 0.002 | 0.019 | 0.002 | 0.002 |
| HD_CEC_p35 | 1.53 | 1.57 | 3.01 | 6.34 | 9.31 | 3.50 | 0.005 | 0.001 | 0.993 | 1.000 |
| HD_CEC_p36 | 2.18 | 2.72 | 2.64 | 3.32 | 3.62 | 2.94 | 0.138 | 0.423 | 0.754 | 0.990 |
| HD_CEC_p37 | 3.68 | 5.04 | 8.42 | 6.70 | 7.42 | 7.93 | 0.001 | 0.001 | 0.065 | 0.216 |
| HD_CEC_p38 | 2.22 | 2.21 | 5.08 | 4.34 | 4.53 | 5.08 | 0.001 | 0.001 | 0.161 | 0.161 |
| HD_CEC_p39 | 1.93 | 2.69 | 4.76 | 4.25 | 5.87 | 4.97 | 0.001 | 0.001 | 0.188 | 0.615 |
| HD_CEC_p40 | 3.03 | 4.40 | 4.70 | 4.72 | 6.10 | 4.78 | 0.005 | 0.278 | 0.539 | 0.920 |
| HD_CEC_p41 | 1.94 | 1.89 | 4.36 | 5.07 | 3.32 | 4.78 | 0.001 | 0.001 | 0.577 | 0.003 |
| HD_CEC_p42 | 3.89 | 5.15 | 6.18 | 5.39 | 5.03 | 6.85 | 0.005 | 0.080 | 0.024 | 0.010 |
| HD_CEC_p43 | 4.98 | 6.08 | 6.53 | 5.69 | 5.97 | 6.58 | 0.014 | 0.348 | 0.007 | 0.097 |
pbo_v3_knownS - ours_v3_knownS: MOCHI better in 19/20 tasks
pbo_v3_knownS - bope_then_refine_knownS: MOCHI better in 19/20 tasks
pbo_v3 - ours_v3: MOCHI better in 16/20 tasks
pbo_v3 - bope_then_refine: MOCHI better in 15/20 tasks

Full per-task tables (SE, median, regret_gh / regret_a, collapses), pooled and leave-one-task-out: `results_all.md`;
strict5 subset `results_strict5.md`; d ≥ 74 subset `results_hi_d.md`.

### Pooled (per-seed mean over tasks; Δ = other − MOCHI, s; one-sided exact Wilcoxon over 10 seeds)
| comparison | all 20 | all but Truss200 (19) | strict5 (7) |
|---|---|---|---|
| PBO+S − Joint+S | −1.40 ± 1.93, 6/10, p 0.42 | 2.90 ± 0.22, 10/10, p 0.001 | 2.22 ± 0.28, 10/10, p 0.001 |
| PBO+S − Staged+S | 2.44 ± 0.25, 10/10, p 0.001 | 2.47 ± 0.28, 10/10, p 0.001 | 1.87 ± 0.32, 9/10, p 0.002 |
| PBO − Joint | 0.76 ± 0.12, 10/10, p 0.001 | 0.87 ± 0.10, 10/10, p 0.001 | 0.10 ± 0.22, 4/10, p 0.42 |
| PBO − Staged | 1.03 ± 0.19, 9/10, p 0.002 | 1.16 ± 0.16, 10/10, p 0.001 | −0.31 ± 0.26, 3/10, p 0.88 |
| Joint+S vs Staged+S | Staged+S better by 3.84 (Truss200) | Joint+S better by 0.43, p 0.010 | Joint+S better by 0.34, p 0.10 |

## 6. Refutation
- **Told the list (+S):** MOCHI beats PBO+S in 19/20 tasks for each variant, p ≤ 0.014 per task in 17 (Joint) / 11 (Staged).
  Staged+S vs PBO+S: every leave-one-task-out pool 2.19–2.57 s, p 0.001. Joint+S vs PBO+S: every pool containing Truss200 is
  negative (≈ −1.5 s, p ≈ 0.42); dropping Truss200 alone gives 2.90 s, p 0.001. Top-2 seed share ≈ 0.3 (excl. Truss200): not a few seeds.
- **Truss200 (d = 200) breaks Joint+S:** 4/10 collapses (> 50 s; 285, 321, 100, 65 s), mean 89.6 s vs PBO+S 6.5 s. Its
  regret is regret_gh (87 s), not regret_a: the recommendations put 41–70 % of the 200 coordinates within 0.02 of the box
  bounds in the collapsed seeds (Staged+S 3–25 %, PBO+S 2–9 %, Joint not told 0–10 %), and the checkpoints oscillate (seed 0: 9 → 266 s between n = 50 and 80). No fit
  failures. Staged+S is fine there (4.6 s, beats PBO+S, p 0.019). Single task, but it is one of the three largest.
- **Not told the list:** the pooled win over PBO (0.8–1.2 s) does not survive the strict5 subset (≈ 0, p 0.42 / 0.88), and it is
  negative on p35 (Joint 6.3 / Staged 9.3 vs PBO 3.5 s, all regret_a: the bump is not found, as designed). It is carried by the
  loose-rule tasks where (ii) fails, i.e. tasks where a near-maximiser of g∘h already nearly avoids the bump cost.
- Remaining MOCHI regret is mostly regret_gh (finding the g∘h optimum in high d), not regret_a.

## 7. Deviations / caveats
Gate = MOPTA rule (MOPTA08 itself fails strict5); Mazda FD step 1e-3; zero-span outcome rule (Truss200 keeps 2 outcomes);
power problems give NaN constraints at x = 0.5 exactly (cube-centre check unusable; no pilot run failed); thread-lock fix
before screening; run order changed on request. Pilot only: 10 seeds, no multiplicity correction.
