# Hidim side study: pre-registration (2026-12-03)

Side study only. Nothing here goes into the paper. Written before any screening number of any candidate existed
(only the method-free feasibility checks in §1 had run). Its sha256 is in `PREREG.sha256`, recorded before screening.

## 1. Candidates and exclusions decided before screening
BOCoDe 1.0.1 problems ('Engineering (standalone)', 'CEC2020 RW-Constrained', EngiBench), engineering design,
continuous inputs, d ≥ 20. Already done elsewhere and skipped: Truss25/72/120, MOPTA08, BikeBench.

| candidate | name here | d | status before screening |
| --- | --- | --- | --- |
| Mazda_SCA (2 cars) | HD_MAZDA_SCA | 148 | screen |
| Mazda (3 cars) | HD_MAZDA | 222 | screen |
| Truss200D | HD_TRUSS200 | 200 | screen |
| CEC2020 p33 topology optimisation | HD_CEC_p33 | 30 | screen |
| CEC2020 p44 wind-farm layout | HD_CEC_p44 | 30 | screen |
| CEC2020 p6 blending-pooling-separation | HD_CEC_p6 | 38 | screen |
| CEC2020 p45–p50 SOPWM inverters | HD_CEC_p45..p50 | 25–30 | screen |
| CEC2020 p34–p43 power systems | HD_CEC_p34..p43 | 74–158 | screen |
| CEC2020 p26 four-stage gearbox | – | 22 | **excluded, discrete in effect**: BOCoDe rounds every input (`X = np.round(X)`, teeth counts / catalogue indices); all FD derivatives are 0 (feas_generic.jsonl, fd_zero_frac = 1.0) |
| CEC2020 p7 separation | – | 48 | **excluded, fails construction**: BOCoDe implements its equality constraints as abs(h) − 1e12 (always "satisfied"), so both constraint outcomes are float64 rounding noise around −1e12; one meaningful outcome is left (cf. RE21 in the paper) |
| PowerElectronics (EngiBench) | – | 20 | **excluded, not available**: needs `engibench[electronics]` (circuit simulator), not installed; installing it means downloading new code, not done |
| AntennaArray, ORPD | – | – | **skipped**: mixed / discrete inputs (user rule) |
| CEC2020 p51–p57 feed ration, Rover, Portfolio, CifarAttack, HPO, NAS, control, synthetic | – | – | **excluded** by the user's rule (not engineering design) |

Feasibility (compute node, method-free; `feas_generic.jsonl`, `feas_mazda.jsonl`, `fdstep_mazda.out`):
all screened candidates are finite on 1,024 Sobol designs, and FD derivatives are non-zero and agree with central differences.

## 2. Task construction (copied from MOPTA08, notes/68a §2–3)
- Designs in [0,1]^d, mapped onto the benchmark's bounds (BOCoDe's; Mazda: the xlsx "Optimization" bounds as BOCoDe reads them).
- Measured outcomes h, larger is better: the objective(s) in BOCoDe's maximisation sign; −KS₅₀(c); −Σᵢ 0.05·softplus(cᵢ/0.05).
  Constraints c raw, in BOCoDe's convention (c ≤ 0 feasible), as for MOPTA08. Normalisation: the package's 0.5/99.5 %
  percentile rule over the fixed 2¹⁶ Sobol sample.
- **Zero-span rule:** an outcome whose 0.5–99.5 % percentile span is 0 on that sample is dropped (Truss200D: every Sobol
  design is feasible by a large margin, so the violation sum is identically 0; it keeps −weight and −KS). A task needs ≥ 2
  outcomes.
- **Mazda (decided from the feasibility check, before any screening or method number):**
  - The binaries write constraints in the benchmark's form g ≥ 0 feasible (xlsx "≧"; the production design has all values
    ≥ 0, 4 exactly 0), so c = −g. (BOCoDe 1.0.1 passes g as c, which would call the production design infeasible.)
  - Objectives: total mass is exactly the sum of the car masses (max |diff| 1e-8 over 512 designs), so it is dropped as
    redundant. The common-gauge-parts count is an integer step function: on 512 Sobol designs it takes the values 1–20
    (SCA) and 0–5 (3 cars); a random single-coordinate step changes it in 0 % (step 1e-6), 1.6 % (1e-2) and 17 % (1e-1) of
    cases for SCA (0 %, 0 %, 1.6 % for 3 cars), i.e. piecewise constant with jumps. Dropped (MOPTA08 also drops the
    integer violated-constraint count as "not GP-smooth").
  - Measured outcomes: SCA (−mass_SUV, −mass_SV, −KS₅₀(c), −viol), m = 4; 3 cars (−mass_SUV, −mass_LV, −mass_SV, −KS₅₀(c), −viol), m = 5.
    The car masses carry the trade-off between cars that the total hides.
  - FD step 1e-3 instead of MOPTA08's 1e-6: outputs are printed to 1e-8, and forward differences are stable for steps
    1e-2…1e-4 (within 0.5 %) but fail at 1e-6 (`fdstep_mazda.out`). Same principle as MOPTA08 (step in the stable range).
  - Binaries: sha256 checked before the first call of every process against PROVENANCE.txt (mazda_mop d16a1d8a…a782,
    mazda_mop_sca bab88679…5115); private executable copy; fresh temp dir per call under untrusted_binaries/run_tmp_hidim;
    `unshare -rn`; timeout; refuses to run without a Slurm job (compute nodes only).
- g = Chebyshev (uniform weights). a = bump (centres 0.3/0.7/0.3). s by the 0.3 rule. `--held-back none --target-err 0.3`.
- Hint set: MOPTA08's rule (notes/68a §3, cell A): variables **0 1 2**; fallback **30 31 32**, screened only if the first fails,
  and only if d ≥ 33 (no fallback below). One task per problem.
- Workcopies `workcopies/v14_hidim` (cp -a of v8_mopta08) and `workcopies/v14_hidim_btr` (cp -a of v8_mopta08_btr); the only
  change in both is the new file `pmpbo/hidim_problems.py` and 10 lines appended to `pmpbo/eng_problems.py`.

## 3. Screening (method-free; `screen_hidim.py`)
- The MOPTA08 call, unchanged: `screen_v5.screen_one(P, "chebyshev", "bump", coords, None, None, n=2**14)` with
  `TaskConfig = partial(TaskConfig, held_back=None)`; λ by bisection so ignoring a costs 10 s; optimum by the package optimiser
  (FD gradients).
- Reported per row: (i) cost matched 10 s ± 20 %; (ii) min cost over near-maximisers of g∘h ≥ 3 s; (iii) best corner (code's
  rule: exact ≥ 3 s for d ≤ 20, else random-vertex + greedy bound ≥ 4 s); (iv) 2 ≤ sd(U)/s ≤ 30; (v) independent 8-start
  polish does not beat the cached optimum by > 0.01 s; plus the cube-centre check.
- **Two verdicts:** `strict5` = (i)–(v) all pass. `mopta_rule` = the rule MOPTA08 was actually admitted under (notes/68 §0,
  `MOPTA_AMENDED=1`): λ matched and fails ⊆ {(ii), cube centre, (v)}. Under strict5, MOPTA08 itself fails ((ii) −0.03 s and
  (v) 0.022 s).
- **Gate for piloting: `mopta_rule`** (the user asked for exactly MOPTA08's criteria; MOPTA08 passed only under it). Tasks that
  also pass strict5 are marked, and results are reported separately for the strict5 subset.

## 4. Methods and runs
- `ours_v3_knownS` (MOCHI-Joint), `bope_then_refine_knownS` (MOCHI-Staged), `pbo_v3_knownS` (PBO), told S = (0,1,2) or the
  fallback; and not told: `ours_v3`, `bope_then_refine`, `pbo_v3`. Joint/PBO from `v14_hidim`, Staged from `v14_hidim_btr`
  (as MOPTA08: v8_mopta08 / v8_mopta08_btr).
- Seeds 0–9, budget 100 comparisons, `--checkpoint-every 10 --threads 1`, default simulation rule as MOPTA08: 2(d+1) initial
  simulations, then one per two comparisons (= 300 at d = 124; 348 at d = 148; 496 at d = 222; never more than 2(d+1)+50).
- Repro gate first: MOPTA08 cell A `ours_v3_knownS`, `pbo_v3` and `bope_then_refine_knownS` seed 10 rerun in these copies must
  reproduce the v9_mopta08_full logs exactly (all queries, final U_rec). If not, no pilot runs.
- Order: HD_MAZDA_SCA, HD_MAZDA, HD_TRUSS200, HD_CEC_p33, HD_CEC_p44, HD_CEC_p6, HD_CEC_p45–p50, HD_CEC_p34–p43 (passing ones
  only). Stop after Mazda_SCA + 2–3 more if compute runs long.
- Outputs `/pscratch/sd/i/istewart/prefbo_runs/v14_hidim/<task>/`. Failed run: rerun once with the same line; second failure = missing.

## 5. Analysis (`analyze_hidim.py`, written before results are opened)
- Regret = final.regret / noise_scale_s at n = 100. Mean ± SE over seeds, per task and pooled (per-seed mean over tasks,
  complete cases).
- One-sided exact Wilcoxon signed-rank paired by seed (`alternative='greater'` on Δ = regret(other) − regret(MOCHI)):
  Joint vs PBO, Staged vs PBO (told S: vs `pbo_v3_knownS`; not told: vs `pbo_v3`); Joint vs Staged and Staged vs Joint
  (both one-sided, reported as the direction with the positive mean). No multiplicity correction (pilot); p-values descriptive.
- Regret split regret_gh / regret_a (means, in s). Collapses: regret > 50 s, counted per arm.
- Refutation: leave-one-task-out pooled means and p; per-task sign of each comparison; share of the pooled mean difference
  coming from the 2 largest seed differences; medians next to means.
