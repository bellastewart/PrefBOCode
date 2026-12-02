# 33 — BOPE / LILO engineering problems and a naturally high-dimensional engineering block: mapping, screening, pre-registration (2026-11-30)

Written 19:30–20:15, **before any method run of this block** (the only method runs were one tiny smoke run per new task
wrapper, budget 6–8, plus two reproduction runs of existing logged RE37 runs; section 5). Blind to held-out results: I did
not open `v5_heldout*`, `v5_K6*`, `v5_K7*`, `v5_breadth_knownS`, `analysis_heldout*`, notes 30–32, or any log of a
held-out problem (the logged `pbo_restricted_ts` runs in `suite_repl` are all on held-out problems and were not opened).

**Scope (user's correction, relayed by the coordinator): engineering problems only.** DTLZ2, OSY, LILO's NAS-Bench-201,
its personas and its text task are out of scope and are not used in any block, not even as controls. Labels below:
every problem is either *engineering* or *synthetic*.

Code: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_bopeprobs/` = copy of frozen `v5_R3` (hash
e450d3c649c72ddc, unchanged) + task-side additions only; package hash **9f44b6cd13255cf5**. Restricted-PBO arm:
`/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_bopepbo_bopeprobs/` = copy of `v2_584c521_bopepbo` + the
same task-side files; hash **2fad0139626ac525**. Screening outputs: `prefBO/screening_bopeprobs/`. Task files:
`prefBO/results_v5/tasks_bopeprobs/`. Paper sources read: arXiv 2203.11382 (LaTeX source; supplement `sm.tex`) and the
authors' code (github.com/facebookresearch/preference-exploration, `test_functions.py`, `multi_batch_sim.py`,
`sim_helpers.py`); arXiv 2510.17671 (LaTeX source, `main.tex`, App. "Simulation setup").

---

## 1. What the two papers used (verified against source and code)

### 1.1 BOPE (Lin, Astudillo, Frazier, Bakshy, AISTATS 2022)
| Problem | Label | d, k | Where | Notes |
| --- | --- | --- | --- | --- |
| Vehicle safety | **engineering** | 5, 3 | main §5 (sim study) list; Supp. E.1 "Vehicle Safety"; Supp. Table "Complete list" | X = [1,3]^5; code `NegativeVehicleSafety`: f = −F_BoTorch(x), then (f − lo)/(hi − lo) with fixed lo = (−1704.0, −11.708, −0.26192), hi = (−1661.9, −6.2136, −0.042879) |
| Car cab design (RE9-7-1) | **engineering** | 7, 9 | same; Supp. E.1 "Car Cab Design" | "stochastic components excluded"; **the code sets the four stochastic variables X8–X11 to 0** (not to their means 0.345, 0.192, 0, 0), objectives f2–f9 are raw constraint margins c − g(x) (not RE91's max(0, ·) violations); fixed normalisation bounds (upper bounds of f8, f9 set to 0.5 "so that it is possible not to violate the constraints") |
| DTLZ2 | synthetic — out of scope | 8, 4 | **d = 8, k = 4 is correct**: Supp. Table, Supp. E.2 "For DTLZ2 (d=8, k=4)", code key `dtlz2_8d4d`; the main-text sentence "DTLZ2 (d = 4, k = 8)" is a typo | — |
| OSY | synthetic — out of scope | 6, 8 | Supp. E.1 | — |

Utilities (Supp. E.2; parameters as in the code):
- **Piecewise linear** (all problems): g(y) = Σ_i h_i(y_i), h_i(y) = β1_i·y + (β2_i − β1_i)·t_i if y < t_i, β2_i·y otherwise
  (continuous; steep below the threshold). Vehicle safety: β1 = (2, 6, 8), β2 = (1, 2, 2), t = (0.5, 0.8, 0.8). Car cab:
  β1 = (7.0, 6.75, …, 5.0) (step −0.25), β2 = (0.5, 0.4, 0.375, …, 0.225) (step −0.025 after the first), t = (0.55, 0.54,
  …, 0.47). The supplement adds "and the threshold parameter t_i = 0.75 for all i" after the car-cab t — contradicted by
  the listed t and by the code; the code's t is used.
- **Product of Kumaraswamy CDFs** (vehicle safety): g(y) = Π_i [1 − (1 − y_i^{a_i})^{b_i}], a = (0.5, 1, 1.5),
  b = (1, 2, 3), y clamped to [1e-6, 1 − 1e-6] (code; BoTorch `Kumaraswamy(concentration1=a, concentration0=b)`).
- **Linear** (car cab): g(y) = βᵀy, β = (2.25, 2, 1.75, …, 0.25).
- (L1 distance to y^PO = DTLZ2(0.5·1) and exponential-sum-with-sigmoid-constraints are DTLZ2/OSY utilities — out of scope.)

Decision maker (main §5 "simulated DMs … select the option with lower utility 10% of the time"; Supp. C: pilot error
rate ≈ 10%): **constant 10% flips, otherwise deterministic** (code `inject_comp_error`, `comp_noise = 0.1`). Probit
variant (Supp. D "Probit comparison noise"): text P(y1) = Φ((g1 − g2)/(√2 λ)); **the code uses 1 − Φ(|Δ|/λ)** (no √2);
λ per problem from `probit_noise_dict` (vehicle safety pwl 0.1587, Kumaraswamy 0.0203; car cab pwl 0.1151, linear
0.0439), set for 10% error on top-decile designs.

Schedule (main §5.2 "BOPE with multiple PE stages"; code `multi_batch_sim.py`): initial Sobol batch 16 designs (d ≤ 5,
vehicle safety) or 32; three PE stages of 25 comparisons (75 in total), the first 2k comparisons of the first stage
between random pairs of initial designs; after each stage a batch of 8 (vehicle safety) or 16 designs by qNEIUU → 40 /
80 experiments. Reported metric: the true utility of the **best evaluated design** ("max utility achieved"); 30
replications. PBO baseline (§5.2): pairwise GP on designs, DM compares outcomes of already-evaluated designs, pairs by
Thompson sampling ("PBO TS"; "a PBO AF based on EUBO … similar"), experiments by qNEI.

### 1.2 LILO (Kobalczyk et al., ICML 2026)
Main benchmark (§ "Benchmarking setup"): DTLZ2 (synthetic), **Vehicle Safety** (engineering, d = 5, k = 3, Beta-CDF
product with BOPE's a, b and a piecewise-linear utility), **Car Cab Design** (engineering; App. "Outcome functions":
"stochastic components … fixed at their original mean values" — i.e. a different deterministic reading from BOPE's
zeros; the text gives k = 11 and cites Liao 2008, which is the vehicle-crashworthiness paper — I could not reconcile
this from the text alone), Thermal Comfort (d = 8, k = 5), NAS-Bench-201. LILO's piecewise-linear formula has
(β1 − β2)t where BOPE has (β2 − β1)t — LILO's version is discontinuous; BOPE's (= its code) is used here.

### 1.3 Mapping and decisions
| Problem | Our implementation | Overlap with tasks we already use | Decision |
| --- | --- | --- | --- |
| Vehicle safety (BOPE, LILO) — engineering | `BOPE_VS`: BoTorch formula, BOPE's normalisation. BOCoDe `VehicleSafety` and `RE34` equal BoTorch's F to 1.8e-15 | **Same simulator as RE34**, one of our six held-out problems (different normalisation, utilities and λ; no held-out result seen) | **used** (blocks A, B) |
| Car cab design (BOPE; LILO) — engineering | `BOPE_CC`: BOPE's code exactly (X8–X11 = 0, raw margins, BOPE bounds); `BOPE_CCmean`: X8–X11 at means (LILO's reading), registered but not in any block | BOCoDe `RE91` draws X8–X11 afresh on **every call** (`torch.randn`), exposes no deterministic option, and uses max(0, ·) violations — so RE91 stays excluded; BOPE_CC is a deterministic variant, not RE91 | **used** (A, B) |
| Car side impact (RE41 / CRE31 / `CarSideImpact` / `BotorchCarSideImpact`) — engineering | not added | RE41 is a held-out problem. **Neither BOPE nor LILO uses it** (BOPE's "car cab" is RE9-7-1, not car side impact) | not added (not a BOPE/LILO problem; already in our held-out set) |
| Thermal comfort (LILO) — building services | not added | — | **excluded**: an analytic PMV/PPD model, so usable without an LLM, but its inputs are room operating conditions (air/radiant temperature, humidity, air speed), not the dimensions of a designed artefact, so "unmeasured quality on a few design variables" has no engineering reading; LILO's utilities are persona-based; no implementation in BOCoDe/BoTorch |
| DTLZ2, OSY, NAS-Bench-201, personas, text task | — | — | out of scope (synthetic / not engineering) |

---

## 2. Naturally high-dimensional engineering problems: candidates and ranking

### 2.1 Trusses (BOCoDe `Truss25D`, `Truss72D_FourForces`, `Truss120D`) — engineering, **pass**
- **Implementation** (`pmpbo/eng_problems.py`): the structure (joints, supports, member connectivity, E, density, all
  load vectors) is captured from BOCoDe's own builder by intercepting slientruss3d's `Truss.Solve`, then re-solved by a
  batched direct-stiffness method in torch (differentiable). Agreement with slientruss3d / BOCoDe at a random design:
  weight 2e-16, stresses 1.5e-14 (relative), displacements 2e-15 (absolute) — `TorchTruss.check()`. Time per design:
  0.007 / 0.09 / 0.5 ms (25 / 72 / 120 bars) batched, against 1.3 / 3.3 / 5.1 ms per call in BOCoDe.
- **Measured outcomes (m = 3, larger is better):** −weight; −KS(|σ_j|/σ_allow); −KS(δ_k/δ_allow), with the
  Kreisselmeier–Steinhauser aggregate (ρ = 50), the usual smooth maximum of structural optimisation. σ_allow, δ_allow and
  the displacement measure are BOCoDe's (25-bar 40 ksi / 0.35 in, max(|dx|,|dy|) at joints 0–5; 72-bar 25 ksi / 0.25 in at
  joints 4–19; 120-bar 34.8 ksi / 0.1969 in, all components, all free joints). The 88–121 individual constraints are not
  separate outcomes (too many for an outcome GP; an engineer reads the peak utilisations). Normalisation: the
  package's percentile rule. Note: BOCoDe's 120-bar displacement constraint has a sign bug (`if max(d) > MAX_DIST:
  MAX_DIST = max(abs(d))`); ours uses max |d|. BOCoDe's 200-bar truss is not used (E = 3e4 with a 10,000 stress limit:
  units inconsistent).
- **Design-variable grouping as the natural dimension axis:** BOCoDe defines the standard symmetry groupings (25-bar: 8
  groups, 72-bar: 16 groups). `TRUSS25g` (d = 8) and `TRUSS72g` (d = 16) link members of a group exactly as a designer
  does; they share the parent's outcome normalisation, so g∘h is the same function of the physical structure at both d.
  This is a within-structure dimension comparison with no artificial construction (120-bar: BOCoDe defines no grouping).
- **Unmeasured part an engineer recognises:** the standard bump on the cross-sectional areas of three members — the
  first member of each of groups 0, 1, 2 (25-bar: members 0, 1, 5; 72-bar: 0, 4, 12; in the grouped problems coordinates
  0, 1, 2; 120-bar: members 0, 1, 2): "a preferred mid-range section for three members whose connection detailing /
  fabrication favours it", not measured by the analysis. (`a = synthetic`, closeness to catalogue sizes, is the obvious
  alternative and is the original discrete version of these problems; not used, to keep the bump standard.)
- **Optimum validation:** autograd gradients; the package optimiser (2^16 Sobol + 24 L-BFGS starts) and the independent
  check of the screening script agree (check − cached ≤ 0 in every cell).
- **Structure (method-free, `structure.json`, `active_subspace.out`):** see section 3.3.

### 2.2 Other candidates, ranked (best first after trusses)
| Rank | Problem | Label | d | Status | Why |
| --- | --- | --- | --- | --- | --- |
| 2 | MODAct CS/CT/CTS/CTSE/CTSEI (actuator design) | engineering | 20 | not used | 8.5–18 ms per call, no vectorisation, no gradients (numpy inside); MODAct's own metadata warns of piecewise-continuous responses (tooth counts); its optimum was never validated (notes/12, 16) and validating it needs finite-difference searches at 20-d. Would need a torch re-implementation of the actuator model to be validated within login-node compute. |
| 3 | Mazda multi-car (3 cars, 222 var., 5 obj., 54 con.) and SCA (2 cars, 148 var., 4 obj., 36 con.) | engineering | 222 / 148 | **binaries downloaded and checksummed, not executed** (section 6) | Variables are named sheet thicknesses (an engineer-recognisable a: minimum-gauge / standard-gauge preference on 2–3 named parts is natural). But: one objective is the **number of common-gauge parts** (integer; not GP-smooth: must be dropped from h); the original benchmark's variables are discrete gauge choices (BOCoDe treats them as continuous; whether the binary interpolates is unknown); BOCoDe's wrapper needs `openpyxl`, absent from the env; evaluation time unknown; **U's optimum cannot be validated** (black box, no gradients, 148–222 d): only a best-found value from our own search, i.e. regret would be against a lower bound. The screening rule (needs u_opt) cannot be applied honestly. |
| 4 | MOPTA08 (vehicle mass, 124 var., 68 con.) | engineering | 124 | **binary downloaded and checksummed, not executed** | Single objective + 68 anonymous constraints, variables are anonymous normalised [0,1] values → no engineer-recognisable "few design variables" for a; best-known feasible mass 222.74 (Jones 2008) is for the constrained problem, not for our U; no gradients; U's optimum not validatable. BOCoDe's wrapper writes input/output files into site-packages (unsafe in parallel). |
| — | CEC2020 RW p6, p7, p26, p33–p57 (d 22–158) | engineering (process / power systems / feed ration) | — | not used | single objective with 6–148 constraints, mostly power-system dispatch or process models rather than design artefacts; equality constraints; no validated optimum |
| — | Rover (100–500 d) | trajectory planning | — | not used | not a design problem; single objective |

**Conclusion:** the trusses are the only BOCoDe engineering problems with d ≥ 15 that pass the screening rule with a
validated optimum within login-node compute. An engineering high-d block is pre-registered on them (block C).

---

## 3. Screening (method-free; `scripts/screen_bopeprobs.py`, `screen_v5.screen_one`; rule fixed in the script docstring before computing)

Rule (notes/26 §0.4 / the brief): cost of ignoring a at the matched λ ("BOPE floor") ≥ 3 s, best corner ≥ 3 s (≥ 4 s
when only a bound is available, d > 20), 2 ≤ sd(U)/s ≤ 30, cached optimum not beaten by the independent check by more
than 0.01 s; cube-centre regret reported. "Min cost over near-maximisers of g∘h" is a caveat (as in notes/26), not an
inclusion criterion. All new tasks keep every measured output in h (`--held-back none`): BOPE's utilities need all of
them; the trusses have three. (Existing tasks are unchanged: the CLI default still removes the last output.)

### 3.1 Block A — BOPE's own setting (λ = 0, BOPE utilities, constant 10% errors; no screening rule)
Regret unit for this block: s_ref = the noise scale our 0.3 rule would give for the same g∘h (the human itself is
BOPE's, with `--target-err 0.001 --flip-prob 0.1`: error rate among top-decile pairs 0.1008).

| Cell | u_opt | sd(U)/s_ref | centre (s_ref) | best corner (s_ref) | coords of x* on a bound |
| --- | --- | --- | --- | --- | --- |
| VS, piecewise linear | 4.127 | 2.3 | 9.5 | **0.18** | 4 / 5 |
| VS, Kumaraswamy product | 0.898 | 2.6 | 8.9 | **0.00** | 5 / 5 |
| CC, piecewise linear | −1.810 | 5.7 | 9.6 | 1.20 | 5 / 7 |
| CC, linear | 6.114 | 2.9 | 10.1 | **0.00** | 7 / 7 |

**Finding:** in BOPE's own setting the optimum is a vertex of the design cube in two of four cells and within 0.2 s_ref
of one in a third. Any method that pushes designs to the bounds does well there; this block cannot separate learning
the trade-off from finding the right corner, and it will be reported with the best-corner reference beside every number.

### 3.2 Block B — BOPE's problems/utilities + bump on design coordinates 0, 1, 2 (noise rule 0.3), all pass
| Cell | d | m | λ | cost (s) | min cost near-max (s) | corner (s) | centre (s) | sd(U)/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| VS, piecewise linear | 5 | 3 | 5.63 | 10.0 | 7.5 | 10.2 | 11.2 | 13.7 |
| VS, Kumaraswamy | 5 | 3 | 4.63 | 10.0 | 8.5 | 10.0 | 11.2 | 12.8 |
| CC, piecewise linear | 7 | 9 | 2.97 | 10.0 | 7.8 | 17.5 | 15.3 | 20.9 |
| CC, linear | 7 | 9 | 4.02 | 10.0 | 8.4 | 10.0 | 12.6 | 14.2 |

### 3.3 Block C — trusses (bump on S_MEMBERS, noise rule 0.3)
| Cell | d | g | λ | cost | min cost near-max | corner | centre | sd(U)/s | x* on bound | inclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TRUSS25g | 8 | chebyshev | 0.496 | 10.0 | 6.0 | 17.0 | 9.3 | 7.5 | 25 % | **primary** |
| TRUSS25 | 25 | chebyshev | 0.891 | 10.0 | 5.6 | 12.9 (bound) | 11.3 | 5.5 | 36 % | **primary** |
| TRUSS72g | 16 | chebyshev | 0.323 | 10.0 | 7.6 | 6.4 | 18.0 | 13.0 | 31 % | **primary** |
| TRUSS72 | 72 | chebyshev | 0.747 | 10.1 | **0.0** | 4.4 (bound) | 12.1 | 4.9 | 25 % | **primary** (caveat) |
| TRUSS120 | 120 | chebyshev | 3.58 | 10.0 | **0.0** | 25.7 (bound) | 16.8 | 13.0 | 13 % | **primary** (caveat) |
| TRUSS72 | 72 | target_then_min | 0.498 | 10.0 | 7.9 | 16.6 | 33.9 | 9.6 | 75 % | secondary |
| TRUSS120 | 120 | target_then_min | 0.498 | 10.0 | 6.2 | 35.9 | 36.1 | 11.2 | 16 % | secondary |

g selection rule: per problem the first of (chebyshev, target_then_min, priority) whose cell meets the rule → Chebyshev
for every truss problem, so the same g holds at grouped and ungrouped d. Disclosure: the script's loop moved on to the
next g whenever any of its checks failed, including the near-maximiser caveat; that is why target_then_min was screened
for TRUSS72 and TRUSS120. Both pass every check and are pre-declared **secondary** cells (they are the robustness check
for the caveat: on the Chebyshev cells a method that ignores a may land on a near-maximiser of g∘h with a small cost,
so BOPE's regret there may be far below 10 s — this concerns the BOPE reference, not the primary test).

**Is the naturally high-d problem less artificial than lifting? (method-free, `structure.json`, `active_subspace.out`)**
| | TRUSS25g | TRUSS25 | TRUSS72g | TRUSS72 | TRUSS120 | lifted RE37 d = 20 | lifted RE37 d = 50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| effective dim. of g∘h (90 / 99 / 99.9 % of E[∇∇ᵀ]) | 3 / 4 / 6 | 6 / 14 / 21 | 2 / 4 / 5 | 8 / 15 / 22 | **14 / 34 / 53** | 2 / 2 / 3 | 2 / 2 / 3 |
| peak-stress outcome | 3 / 5 / 7 | 6 / 14 / 21 | 2 / 4 / 4 | 8 / 12 / 21 | 19 / 39 / 53 | 1 / 1 / 3 | 1 / 1 / 3 |
| unimodality of g∘h (share of 32 starts within 0.05 s) | 1.00 | 0.84 | 1.00 | 0.31 (median deficit 0.10 s) | 1.00 | 1.00 (notes/28) | 1.00 (notes/28) |
| separability: x_S at the bump centre, rest optimising g∘h — regret (s) | 0.013 | 0.006 | 0.023 | 0.004 | 0.0001 | — | 0.003 (notes/28) |
| coordinates of x* that move when a is added | 6/8 | 16/25 | 11/16 | 58/72 | 117/120 | | |

Honest reading: **in the sense of notes/28 §5 the trusses are exactly as separable and (nearly) unimodal as the
lifted tasks** — that is a property of an additive a on three variables plus a smooth g∘h, not of lifting, and a referee
should be told so. What differs is the dimension of h itself: lifted h0(Ax) has at most d0 = 4 effective directions
(measured 2–3), while the truss outcomes need 15–39 directions (99 %) at d = 72–120 because the stiffness coupling makes
every member area matter in its own way. So the trusses test learning a genuinely high-dimensional g∘h; they do not test
a non-separable unmeasured part. Weight is linear (one direction) in every truss.

---

## 4. Pre-registration

Common to all blocks: methods FROZEN — v3/v2/knownS arms, `bope`, `pbo_eubo`, `oracle` from `v5_bopeprobs` (method code
byte-identical to v5_R3 e450d3c649c72ddc; only task-side files differ — section 5); `pbo_restricted_ts` from
`v2_584c521_bopepbo_bopeprobs` (method code identical to `v2_584c521_bopepbo`). No setting tuned on these problems.
10 seeds (0–9), one thread. Simulated human seeded as everywhere (`human.py`, rng [seed, 7919]). Tests: exact
one-sided Wilcoxon signed-rank over seeds; Holm over problems where stated; α = 0.05. Regret of the final
recommendation unless stated.

### Block A — replication of BOPE's setting (λ = 0)
Cells: 4 (section 3.1). Human: constant 10% flips (`--target-err 0.001 --flip-prob 0.1`), `--a none --held-back none`.
Budget 75 comparisons, checkpoints every 5. Experiments: vehicle safety `--n-init-sim 16 --sim-every 3` (16 + 25 = 41
simulations; BOPE 40), car cab `--n-init-sim 32 --sim-every 2` (32 + 37 = 69; BOPE 80 — one per comparison would give
107; the engine has no batches, so this is the closest schedule not exceeding BOPE's count). Oracle: same initial
designs, budget = BOPE's post-initial experiments (24 / 48), i.e. the same total number of evaluations as BOPE.
Arms: `bope`, `ours_v3`, `ours_v2_beta1`, `pbo_v3` and `pbo_v2_beta1` (matched preference-only BO), `pbo_eubo` (BoTorch
PBO-EUBO), `pbo_restricted_ts` (BOPE's PBO-TS baseline as described in its §5.2), `oracle`.
Metrics: (i) regret in s_ref; (ii) BOPE's metric — true utility of the best evaluated design (simulated designs for
simulator methods, compared designs for preference-only arms, evaluated set for `pbo_restricted_ts`, evaluations for
the oracle), computed from the logs; best-corner reference shown in every table.
Deviations from BOPE (stated): sequential not batched experiments; logistic preference GP (BoTorch default in BOPE:
probit); 10 not 30 replications; our `bope` = EUBO-ζ + qLogNEI (BOPE's best PE strategy, not qNEIUU); probit-noise
variant not run.

Predictions:
- **A1 (BOPE's reported PBO gap reproduces):** `pbo_restricted_ts` − `bope` ≥ 1 s_ref (mean, regret) in ≥ 3 of 4 cells.
- **A2 (matched preference-only BO closes it):** (`pbo_v3` − `bope`) ≤ ½ (`pbo_restricted_ts` − `bope`) in ≥ 3 of 4 cells,
  and pooled `pbo_v3` − `bope` < 1 s_ref. Same for `pbo_eubo`, reported.
- **A3 (ours ties BOPE at λ = 0):** pooled per-seed mean over cells of |`ours_v3` − `bope`| < 0.5 s_ref, and two
  one-sided Wilcoxon tests at ±0.5 s_ref both reject (equivalence); `ours_v2_beta1` reported the same way.
Refutation: A1 fails if the restricted arm is within 1 s_ref of BOPE in ≥ 2 cells (then the PBO gap BOPE reported
does not reproduce in our engine, and A2 is moot). A2 fails if `pbo_v3` stays more than half the gap behind in ≥ 2 cells.
A3 fails if equivalence is not shown; if `ours_v3` is significantly worse than BOPE (one-sided p < 0.05 pooled), the
paper must say that at λ = 0 our method pays for its design duels. All Block-A conclusions carry the corner caveat (3.1).

### Block B — unmeasured part added (BOPE problems, native d)
Cells: 4 (section 3.2), noise rule 0.3, budget 100, checkpoints 10, default simulation schedule (2(d + 1) initial, one
per 2 comparisons). Arms: block-A arms + `sim_design_composite_v3` + the known-S trio (`ours_v3_knownS`,
`pbo_v3_knownS`, `sim_design_composite_v3_knownS`); `pbo_restricted_ts` from its copy; `oracle` at budget 100.
Predictions (consistent with notes/26 P5 at native d):
- **B1:** `bope` mean regret ≥ 7 s in every cell (it ignores a; the minimum cost over near-maximisers is 7.5–8.5 s).
- **B2:** `ours_v3` and `pbo_v3` ≤ 1 s mean in every cell; pooled |`pbo_v3` − `ours_v3`| < 0.5 s (no advantage at native d).
- **B3:** `pbo_v3_knownS` − `ours_v3_knownS` pooled ≥ 0 but < 0.5 s; `ours_v3_knownS` vs `sim_design_composite_v3_knownS`
  |difference| < 0.5 s pooled.
- **B4:** `pbo_restricted_ts` − `pbo_v3` ≥ 1 s pooled.
Refutation: B1 fails if any cell has BOPE < 7 s; B2 fails if either arm exceeds 1 s in a cell or the pooled difference
is ≥ 0.5 s (either sign — reported with its sign); B3/B4 as stated.

### Block C — naturally high-dimensional engineering problems (trusses)
Primary cells: TRUSS25g (8), TRUSS25 (25), TRUSS72g (16), TRUSS72 (72), TRUSS120 (120), Chebyshev; secondary: TRUSS72
and TRUSS120 with target_then_min. Budget 100, checkpoints 10, default simulation schedule. Arms, told S:
`ours_v3_knownS`, `pbo_v3_knownS`, `sim_design_composite_v3_knownS`; not told S: `ours_v3`, `pbo_v3`,
`sim_design_composite_v3`, `ours_v2_beta1`, `pbo_v2_beta1`; reference: `bope`.
Primary quantity (as notes/26 §9): D(p, seed) = regret(`pbo_v3_knownS`) − regret(`ours_v3_knownS`).
- **T1 (primary test):** per seed, mean of D over the three ungrouped structures (TRUSS25, TRUSS72, TRUSS120); exact
  one-sided Wilcoxon over the 10 seeds. Per-problem one-sided tests with Holm.
- **T2 (growth with d within a structure):** per seed, mean over the 25-bar and 72-bar structures of D(ungrouped) −
  D(grouped); one-sided Wilcoxon > 0.
- Secondary (same machinery, labelled): not-told-S D′ = `pbo_v3` − `ours_v3`; `sim_design_composite_v3_knownS` −
  `ours_v3_knownS`; D against the best preference-only arm per cell; g∘h part of `ours_v3_knownS` − g∘h part of `bope`;
  the secondary target_then_min cells; d = 120 alone.
Predictions:
- **C1:** pooled mean D over the ungrouped structures ≥ 1 s, T1 p ≤ 0.05, and mean D > 0 on each of the three.
- **C2:** T2 p ≤ 0.05 (the told-S advantage is larger with the full set of member areas than with the designer's grouping).
- **C3:** g∘h part of `ours_v3_knownS` within 1 s of BOPE's on every primary cell. *Expectation (not a claim): likely to
  fail at d = 120*, where the outcome GPs must learn a 34-direction (99 %) response from ≈ 290 simulations.
- **C4:** `ours_v3_knownS` not better than `sim_design_composite_v3_knownS` (|pooled difference| < 0.5 s at d ≥ 25), as in development.
- **C5 (not told S):** pooled D′ over the ungrouped structures > 0 but < 1 s (no claim of an advantage without S).
Refutation: C1 is refuted if T1 p > 0.05, or the pooled mean D < 1 s, or D ≤ 0 on two of the three structures; C2 if T2
p > 0.05 (then at most "an advantage at high d", not growth — and grouped vs ungrouped also changes the optimum, so a
null here is not evidence against growth with d in general); C3 if the gap exceeds 1 s on more than one primary cell;
C4 if `ours_v3_knownS` is better by ≥ 0.5 s pooled (then outcome duels do matter here — reported as a surprise, not
fixed); C5 if D′ ≥ 1 s pooled (would be an unexpected positive) or < 0 with p < 0.05 (ours worse without S).
What a pass supports: "simulator + design duels + known S on a naturally high-dimensional truss with a separable
unmeasured part", nothing wider (section 3.3).

---

## 5. Code changes and checks
Task-side only (`v5_bopeprobs`): new `pmpbo/eng_problems.py`; `problems.get_problem` routes the new names to it;
`hidden.py` adds the four BOPE utilities (`bope_pwl_vs`, `bope_kuma_vs`, `bope_pwl_cc`, `bope_lin_cc`); `run.py` adds
these g choices and `--held-back` (default "-1" = old behaviour); `scoring.find_refs` enumerates all vertices only for
native d ≤ 20 (all existing native tasks, d ≤ 20, unchanged; native d > 20 uses the existing random-vertex bound).
`methods/` untouched (byte-identical to v5_R3). Same files copied into `v2_584c521_bopepbo_bopeprobs` (its task-side
files were identical to v5_R3's) + the same one-line scoring change; new cache entries merged into its `data/` (no key
conflicted).
Checks: `ours_v3_knownS` and `pbo_v3_knownS`, native RE37, seed 0, budget 100, rerun from the final code: **152 / 100
queries and 10 checkpoints identical** to `v5_R3_dev` logs (e450… → 9f44…). `pbo_restricted_ts` unit tests 5/5 pass in
the new copy. Smoke runs (budget 6–8, one per wrapper): `bope` on BOPE_VS replication, `pbo_restricted_ts` on BOPE_CC
replication (u_opt 6.114, equal to the main copy's cache), `ours_v3_knownS` on BOPE_CC (m = 9) and each truss cell.

## 6. MOPTA08 / Mazda binaries (approval relayed by the coordinator)
Downloaded 19:37 with curl into the new directory `/pscratch/sd/i/istewart/prefbo_runs/untrusted_binaries/` (outside
the project tree), execute bit removed, **not executed by me**: the approval reached me through an agent message, which
my operating rules do not let me treat as the user's own consent to run unverified binaries. Static inspection only.
`PROVENANCE.txt` next to them:

| File | Bytes | sha256 | Source |
| --- | --- | --- | --- |
| mopta08_elf64.bin | 58,565,259 | 2ad78a256980134c2a84debd4ff15a53534c812f48175577f9155cdd22d6ffb5 | https://huggingface.co/datasets/rosenyu/bocode-data/resolve/main/mopta08_elf64.bin (→ HF xet CAS c4a0f3d4…) |
| mazda_mop | 20,895,616 | d16a1d8ae14734a9a98f6e3657792a7d68eded48585941590459eb28c01ba782 | …/resolve/main/mazda_mop (→ 50d13ad6…) |
| mazda_mop_sca | 20,895,616 | bab886794fa5f13c438ff1f27b4c0deacf81f1fe3b2c38b5f32f54e70b545115 | …/resolve/main/mazda_mop_sca (→ f0f710d7…) |

All: ELF 64-bit x86-64, dynamically linked (libc, libm, libgcc_s; Mazda also libstdc++), not stripped. No socket /
connect / DNS imports; MOPTA imports fork/execvp (gfortran runtime). Strings: Mazda reads `pop_vars_eval.txt` and writes
`pop_objs_eval.txt` / `pop_cons_eval.txt` in the directory given; MOPTA reads `input.txt`, writes `output.txt`.
BOCoDe pins no checksum for any of them.

Check for the manager (interactive compute node, one core; verifies sha256 before each execution, runs a private copy
in a temp work dir, 600 s timeout, network disabled with `unshare -rn` when available, BOCoDe wrappers not used):
```
salloc -N 1 -C cpu -q interactive -t 00:30:00
cd /pscratch/sd/i/istewart/prefbo_runs/untrusted_binaries && python3 -I check_binaries.py 5 20 > check_$(date +%H%M).jsonl 2>&1
```
It reports for each binary: runs ok, seconds per single evaluation and per design in a batch, output counts, ranges,
feasible share, determinism on a repeat, and whether the network was disabled. Not pre-registered: even if they run,
U's optimum cannot be validated (section 2.2), Mazda's common-gauge count objective must be dropped from h, and the
env lacks `openpyxl`. What it would take: a best-known-value reference instead of a validated optimum (regret reported
as an upper bound), a separate pre-registration, and an evaluation time small enough for ≈ 2(d+1) + 50 = 350–500
simulations per run (MOPTA) — unknown until the check runs.

## 7. Task files (manager's driver)
`/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh CODE_DIR TAG TASKFILE…`, files in
`/global/u2/i/istewart/prefBO/results_v5/tasks_bopeprobs/`, generated by `v5_bopeprobs/scripts/make_bopeprobs_tasks.py`
(estimates in `estimates_bopeprobs.json`). Outputs `/pscratch/sd/i/istewart/prefbo_runs/v5_bopeprobs_{A,B,C}/`.

| File | CODE_DIR | Runs | Content | NPAR | Node wall (est., 1.5× margin) |
| --- | --- | --- | --- | --- | --- |
| Q1_repl_core | v5_bopeprobs | 240 | A: 5 arms + oracle × 4 cells × 10 | 126 | ≈ 3 min |
| Q2_repl_bope | v5_bopeprobs | 40 | A: bope | 126 | ≈ 15 min |
| Q3_repl_restricted_CODE_bopepbo | v2_584c521_bopepbo_bopeprobs | 40 | A: pbo_restricted_ts | 126 | ≈ 3 min |
| Q4_unmeasured_core | v5_bopeprobs | 400 | B: 10 arms × 4 × 10 | 126 | ≈ 5 min |
| Q5_unmeasured_bope | v5_bopeprobs | 40 | B: bope | 126 | ≈ 15 min |
| Q6_unmeasured_restricted_CODE_bopepbo | v2_584c521_bopepbo_bopeprobs | 40 | B: pbo_restricted_ts | 126 | ≈ 3 min |
| Q7_truss_core | v5_bopeprobs | 400 | C: 8 arms × (TRUSS25g, 25, 72g, 72, 72-ttm) × 10 | 126 | ≈ 25 min |
| Q8_truss120_core | v5_bopeprobs | 160 | C: 8 arms × (TRUSS120 cheb, ttm) × 10 | **96** | ≈ 45 min |
| Q9_truss_bope | v5_bopeprobs | 70 | C: bope × 7 cells × 10 | **64** | ≈ 2 h (**very uncertain**) |

1,430 runs. Q1+Q4 (and Q2+Q5) can share a node call; Q3+Q6 need the other CODE_DIR. Time basis (7.2): smoke runs at
budget 8 on the login node (`ours_v3_knownS`: BOPE_CC 8 s, TRUSS25g 10 s, TRUSS25 13 s, TRUSS72g 15 s, TRUSS72 73 s,
TRUSS120 162 s; ≈ 1 / 1.2 / 1.5 / 2.3 / 7.8 / 16 s per comparison after the initial simulations) extrapolated linearly
to 100 comparisons and divided by the login/node ratio 1.2 measured on RE37 (88 s login vs 73 s node mean); others from
the RE37 development node logs (pbo_v3_knownS 35–65 s, pbo_v3 17–31 s) and notes/18 (pbo_eubo ≈ 58 s, oracle ≈ 50 s,
BOPE ≈ 450 s at d = 4, 1,123 s at d = 50). **Not measured:** any full-budget run on a new task; BOPE at d = 72/120 and its
memory there (assumed 2,500 / 4,500 s); `pbo_restricted_ts` at budget 75–100 (assumed 120 s). Peak memory (login smoke,
budget 8): 0.6–0.8 GB (BOPE problems, trusses ≤ 25 bars), 1.07 GB TRUSS72, **2.2 GB TRUSS120** (will grow with N_S; hence
NPAR = 96: ≤ ≈ 300 GB). The driver has no per-run timeout: count logs per file afterwards (240/40/40/400/40/40/400/160/70)
and read `*.runs.err` for `FAILED:`.

Login-node compute used by this work: ≈ 32 process-minutes on ≤ 2 processes (2 reproduction runs twice, screening
A/B/C, structure and active-subspace scripts, 8 smoke runs, 5 unit tests).
