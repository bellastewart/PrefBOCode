# 16 — Hard constraints: does the simulator give a structural advantage over preference-only BO? (2026-11-30)

**Status of the evidence.** Pilot on the login node: one development task (CRE23, 3 seeds) and three evaluation tasks (CRE31, CRE32, CRE24) with **1–3 seeds per cell** (the batch was stopped at the compute cap with 32 of 45 planned runs done; paired differences rest on 1–2 common seeds). **BOPE has no result on any evaluation task** (crash on two tasks, too slow on the third; section 4). Two of the three evaluation tasks turned out to be flawed as benchmarks (section 4): CRE31's optimum has 6 of 7 coordinates on the cube boundary, and CRE24 rounds one variable inside BOCoDe (piecewise-constant outcomes; its cached optimum was wrong by 1.25 s during the pilot and the logs were rescored). Nothing here is a confirmation. Section 0 was written before any method ran on an evaluation task; deviations are in 0.7.

**Summary.**
- **H1 as stated (ours beats both PBO and BOPE) is not tested**, because BOPE did not run on the evaluation tasks. Against PBO alone:
- **Where the feasible region is tiny (CRE24, 0.42 % feasible), preference-only BO never finds it:** every one of its 60 duels contains an infeasible design, every recommendation is infeasible (4/4 runs), regret 25–26 s; ours 0.7 ± 0.5 s (paired vs PBO v2: −24.4 ± 0.6 s, 2/2 seeds). This is the hypothesised effect and it is large — on a flawed task, with 2 seeds.
- **At 2.6 % feasible (CRE32)** PBO spends 88 % of its duels on pairs with an infeasible design and half of its interim recommendations are infeasible, but the penalised human does teach it: PBO v2 ends at 2.1 ± 0.9 s against ours 0.9 ± 0.4 s (paired −1.3 ± 1.2 s, 2/2: **not resolved**); PBO-EUBO 5.5 ± 2.0 s (paired −4.6 ± 1.7 s, 2/2).
- **At 18 % (CRE31)** ours is **not** better than PBO v2 (1.5 ± 1.5 s against 1.2 ± 0.6 s; one common seed, ours worse), on a task whose optimum is essentially a cube edge.
- **The advantage is feasibility knowledge, not our method:** PBO given a feasibility oracle is as good as ours on every task (0.0, 0.7, 1.7 s against 1.5, 0.9, 0.7 s), and "ours minus outcome duels" is as good as ours. The constraint handling adds nothing that is specific to partially measurable preferences; a reviewer can say "constrained BO with a known/learned feasible set beats unconstrained PBO", which is not new.
- So the pilot supports the weak, expected statement (a simulator that returns constraints saves the human from infeasible designs, decisively when ≤ about 1 % of the box is feasible) and does not support the headline (ours beats both).

## 0. Protocol (fixed before evaluation)

### 0.1 Hypothesis and regime

Real designs have hard limits. The simulator returns the constraint values c(x) (c ≤ 0 = satisfied; proposal assumption 6: "constraints are additional measured outcomes"). A simulator-free method has no c(x): it spends human comparisons on infeasible designs and may recommend one. Our method models c with GPs, restricts duels and recommendations to (probably) feasible designs and asks the human only about those.

- **H1 (headline to test):** on constrained tasks with a ≠ 0, `ours_v2_beta1` has lower final regret than BOTH preference-only BO (the better of `pbo_v2_beta1` and `pbo_eubo` on that task) and BOPE with standard constraint handling.
- **Regime:** the hypothesis is about tasks where the feasible region is a small part of the box (feasible fraction ≤ about 20 %) and the constraints are active at the optimum. **Prediction written now:** the gap to PBO grows as the feasible fraction shrinks; at a feasible fraction of 50 % or more I expect no resolvable gap beyond the v2 one (about 0.3 s), because a penalised human teaches a GP one cliff quickly.
- Constraints separate us from PBO, **not** from BOPE (BOPE has the simulator and gets the same constraint GPs). The unmeasured part a separates us from BOPE. So H1 needs both ingredients.

### 0.2 Design decisions (a)–(c)

**(a) The simulated human and the regret.**
- *Main setting (i), `--human penalised`:* the human's utility includes infeasibility. Design duels are answered by Bradley–Terry noise (same s) on
  U_c(x) = U(x) if x is feasible, U(x) − Δ·(1 + v(x)/(v(x) + v_med)) otherwise,
  with v(x) = Σ_j max(0, c_j(x)/scale_j) the total normalised violation (scale_j = 0.5th–99.5th percentile range of c_j over the box), v_med its median over infeasible Sobol designs, and Δ = (max_box U − max_feasible U) + 5 s. So an engineer rejects a design that violates a limit (a step), more strongly the larger the violation (saturating at 2Δ). Δ is the *smallest* step for which every infeasible design is at least 5 s below the feasible optimum (it loses to the feasible optimum with probability ≥ 99.3 %), so that the human's optimum is the feasible optimum and regret is well defined. A larger step would make PBO's latent function rougher; the size of the step in noise units is reported per task (`Δ / s`).
  Why (i) is the main setting: under it PBO *can* learn feasibility from comparisons, which is the fairer and more realistic setting for PBO. Why a step and not only a hinge: with a pure hinge U − κ·v the human's optimum is infeasible unless κ exceeds the Lagrange multiplier, and then "infeasible recommendation" and "regret" contradict each other.
- *Secondary setting (ii), `--human u_only`:* the human judges U only; feasibility is checked separately. PBO cannot learn feasibility at all here. Run for the PBO baselines only as a bound, not as evidence for H1.
- Outcome duels show the measured objectives only and are answered with g, whatever the feasibility of the designs behind the outcome vectors (the constraints are not part of y).
- **Regret, identical for every method and both settings:** u_opt = feasible optimum of U; regret(x̂) = u_opt − U_c(x̂). A feasible recommendation is scored by U, an infeasible one is penalised by the same Δ-rule the human uses. Reported next to it: the infeasible-recommendation rate and the *feasible-regret* (regret over feasible recommendations only).
- Noise scale s, std(g∘h), c_a: the v2 rules (target error 0.3 among the top 10 %), computed over the **feasible** designs of a 2¹⁸ Sobol sample (the designs the human is meant to choose among; outcomes outside the limits can be extreme).

**(b) Methods (all reported, whichever way they come out).**

| method | simulator | constraints | note |
| --- | --- | --- | --- |
| `ours_v2_beta1` | yes | constraint GPs (below) | main method, v2 settings unchanged (β = 1) |
| `sim_design_composite_v2_beta1` | yes | same | ours minus outcome duels |
| `bope` | yes | standard: constraint GPs in the model list, qLogNEI feasibility weighting for simulations, recommendation = argmax ĝ(ĥ) subject to PoF ≥ 0.95 | BoTorch reference; has the simulator, so constraints do not separate us from it |
| `pbo_v2_beta1` | no | none; learns only through the penalised human | same model and pair rule as ours |
| `pbo_eubo` | no | none | BoTorch reference "standard PBO" |
| `pbo_v2_beta1_feasoracle` | **feasibility oracle** | TRUE feasibility of any design; candidates, duels and recommendation restricted to feasible designs | ablation a referee will ask for. **It is a simulator-using method** (it needs c(x) for every design it considers) and is not a preference-only baseline |
| `oracle` | reads true U and true c | GP on U and on c, LogConstrainedEI, best evaluated feasible design | upper reference |
| `ours_v2_beta1_noverify`, `ours_v2_beta1_nocon` | yes | no simulate-before-asking / constraints ignored | ablations of the constraint handling, on the development task and in the node job |

"Ours beats PBO" is judged against the better of `pbo_v2_beta1` and `pbo_eubo` (by mean) on each task.

**(c) Constraint handling in the simulator methods (`pmpbo/constraints.py`; fixed constants, no per-task tuning).**
1. Independent GPs (same BoTorch `SingleTaskGP` call as the outcome model) on the simulator's constraint values after the sign-preserving bilog transform sign(c)·log(1 + |c|) of SCBO (heavy-tailed stresses).
2. PoF(x) = Π_j Φ(−μ_j(x)/σ_j(x)).
3. Candidates that can be the incumbent, enter the plausible-optimal set or a duel: PoF ≥ 0.5 (fresh candidates = the admissible designs of a 4096-point Sobol pool). Recommendation: argmax of the posterior mean subject to PoF ≥ 0.95.
4. Simulations for feasibility, inside the unchanged simulation cap 2(d + 1) + budget/2: (search) while no candidate has PoF ≥ 0.5, simulate the most probably feasible candidate; (verify) a design about to be shown to the human in a design duel is simulated first unless PoF ≥ 0.95 already. Since the simulator is noise-free this means the human is asked about designs known or strongly believed to be feasible. When the cap is reached, duels are restricted to PoF ≥ 0.95 (falling back to 0.5).
5. Everything else is v2 as frozen in `v2_584c521`: β = 1, three-action rule, costs, priors, candidate sets. BOPE uses the same constraint GPs and the same recommendation rule.

### 0.3 Tasks: candidates and rule (d)

Candidates: every BOCoDe constrained engineering problem in notes/03 that is continuous. Excluded by rule before any number about methods exists:
- **cost / validation rule:** a task needs an exact feasible optimum, which I can validate on the login node only for vectorised problems of small dimension with a few constraints: evaluation ≤ 50 ms per 1000 designs, d ≤ 12, at most 12 constraints. This removes the trusses (Truss10D: 1.1 s per 1000 designs, 14 constraints, one objective; Truss25D/72D/120D: 31–121 constraints, d up to 120) and MODAct/CTS1 (d = 20, 9 ms per design; its optimum was never validated: notes/12). **They are excluded, not validated.** The "naturally high-dimensional constrained problem" is therefore untested here.
- **one objective:** welded beam, pressure vessel, spring, speed reducer in their single-objective forms would need h = (objective, constraint slacks), which turns the hard limits into attributes the human trades off as well — a different task type. Welded beam and speed reducer enter through their two-objective CRE versions (CRE22, CRE24); pressure vessel and spring are left for a follow-up.
- CRE25 is piecewise constant (avoid list of notes/03).

Remaining candidates: **CRE21, CRE22, CRE23, CRE24, CRE31, CRE32, CRE51.** g = Chebyshev (as everywhere).

Unmeasured part, tried in this order per problem, first passing entry is the task: held-back last objective if the problem has ≥ 3 objectives (λ = 1, 2, 4); then the interior `bump` on the first min(4, d) coordinates with all objectives measured (λ = 1, 2, 4).

Keep rule (extends the v2 rule of notes/13 §7; in units of s): R1 ≥ 256 feasible designs among 2¹⁸ Sobol points; R2 constraints active: max_box U − max_feasible U ≥ 3 s and the box optimum is infeasible; R3 BOPE floor ≥ 3 s (regret of the *feasible* maximiser of g∘h); R4 best feasible cube corner ≥ 3 s (or no feasible corner); R5 2 ≤ sd(U over feasible designs)/s ≤ 30; R6 the feasible optimum is validated (≥ 3 SLSQP starts agree to 10⁻⁶, derivative-free polish gains < 0.05 s). Script: `code_v3/scripts/task_table_v3.py`.

**Development task = the passing task with the largest feasible fraction** (the least interesting one for the hypothesis, so the tasks that decide it stay untouched). All other passing tasks are evaluation tasks.

### 0.4 Screening table

See section 2 (computed before any method ran on these tasks).

### 0.5 Metrics and reporting

Budget 60 comparisons, checkpoints every 5, noise target 0.3. Per task, per method: final regret (U_c) mean ± SE, seeds listed; feasible-regret; infeasible-recommendation rate (final, and over all 12 checkpoints); share of human comparisons with at least one infeasible design (design duels; for outcome duels the designs behind the vectors, reported separately because the answer does not depend on it); simulations used (and how many were feasibility searches / verifications); paired differences on equal seeds; reference levels per task (BOPE floor, best feasible corner, best of 60 random feasible designs, best of 120 random designs under U_c). No pooling across tasks. Pilot: seeds 0–2 for every method, seeds 3–4 added for the cheap methods if the compute cap allows (stated per cell).

### 0.6 Decision rule

Per evaluation task: **supported** if ours − best PBO ≤ −2 SE (paired, final regret) and ours − BOPE ≤ −2 SE; **not supported** if ours − best PBO is within 2 SE of zero or positive. **Mechanism check** (needed to call the advantage "structural"): PBO's share of design duels with an infeasible design, or its infeasible-recommendation rate, is clearly above ours, and `pbo_v2_beta1_feasoracle` closes most of the gap between PBO and ours (if the feasibility oracle does not help PBO, the gap is not about feasibility).
Overall: H1 **looks supported** if it is supported on every evaluation task with feasible fraction ≤ 20 % ; **looks refuted** if on those tasks ours − best PBO is within 2 SE of zero or positive on all of them; anything else is "mixed", described task by task. With 3–5 pilot seeds none of this is a confirmation: the confirmatory test is the node job C1 (15 seeds) with the same rule.
I will report it plainly if PBO is not hurt.

### 0.7 Deviations from this protocol

1. **Task rule R2 relaxed, 13:04, after seeing the screening table and before any method was run on any task.** Under R2 as written (constraint gain ≥ 3 s) exactly one task passes: CRE24 (speed reducer), `bump`, λ = 2. On every other candidate the unconstrained optimum of U is feasible (CRE22, CRE51) or infeasible by a hair: a constraint is active at the feasible optimum but violating it gains only 0.0–0.9 s (CRE23, CRE31, CRE32). That is a finding in itself (section 2). One task cannot span feasible fractions, so I replaced R2 by the criterion of the brief, **R2′: the box optimum of U is infeasible and at least one constraint is active at the feasible optimum** (no size threshold), and kept R1, R3–R6 and the order of candidate a's unchanged. Under R2′ four tasks pass (section 2): CRE23 (64 % feasible), CRE31 (18 %), CRE32 (2.6 %), CRE24 (0.42 %). CRE24 is the only task on which the constraints are *strongly* active (gain 30 s); on the other three they matter through the size of the feasible region and through the risk of recommending a design just outside it, not through a large utility gain. Development task by the rule of 0.3: **CRE23**; evaluation tasks: **CRE31, CRE32, CRE24**.
2. A 10-comparison crash test of three methods (seed 0) was run on CRE23 before the development task was fixed; CRE23 then became the development task by the rule, so no evaluation task was touched.
3. **Constraint handling, three iterations on the development task (CRE23), all before any evaluation run.** (i) As written in 0.2(c)4 — simulate both designs of every design duel first: on seed 0 all 30 adaptive simulations were spent before the third duel, because each simulation changed the planned pair; superseded log in `results_v3/dev_CRE23_superseded/`. (ii) Replaced by: duels are asked among plausible designs with PoF ≥ 0.95 (all plausible designs if fewer than two qualify), and before a comparison the *incumbent* is simulated if its PoF < 0.95, at most once per comparison. (iii) A test showed that the GP leaves PoF ≈ 0.45 at a simulated feasible design near the boundary (inferred noise), so simulated designs now carry their observed feasibility (PoF 1 or 0). The thresholds 0.5 / 0.95, the bilog transform, β = 1 and everything else in 0.2 were not changed. PBO baselines were not touched.
4. **Seeds and methods actually run.** Development: 3 seeds for seven methods, 1 for the oracle, BOPE unfinished. Evaluation: 32 of the 45 planned runs of the five main methods (1–3 seeds per cell), no BOPE, no oracle, no setting (ii). The planned seeds 3–4 were not run.
5. **Post-pilot fixes and rescoring** (section 4): BOPE crash, CRE24 optimum; CRE24 logs rescored for all methods by the same shift.
6. **Rule R6 was not a valid check** (section 4.2) and the rule lacked a boundary-optimum and a smoothness criterion (section 4.3); the tasks were not re-selected after the fact.


## 1. What was built

`code_v3/` (copy of snapshot `v2_584c521`; final code hash `ca90ac514fd1d8de`; the pilot's evaluation logs carry `f342bcc4fff98905`, the differences are the two post-pilot fixes of section 4, neither of which touches a method that produced a pilot result). 96 tests pass (`results_v3/pytest.log`: 95 passed and one tolerance failure in the last full run, fixed and rerun, see the addendum there), 21 of them new (`pmpbo/tests/test_constraints.py`: sign convention against the published CRE23 formulas, penalised utility and human response rates, regret of infeasible recommendations, constraint GPs and PoF, audit fields of all seven methods, a spy test that the PBO methods never call the simulator or the constraints, the two regression tests for the pilot's failures). Every log of a constrained task carries `code_version`, `outcome_ranges`, `x_opt`, `refs`, per-checkpoint `hyper` (now with the constraint GPs' lengthscales and whether the recommendation was admissible), the feasibility and violation of every queried and recommended design, and a `constraints` block (Δ, shares, simulations feasible). Method changes relative to the protocol's wording are in 0.7.

## 2. Task screening (hidden functions only; computed before any method ran)

Script `code_v3/scripts/task_table_v3.py`; raw output `results_v3/task_table_a.md`, `_b.md`; combined table `results_v3/task_table.md`. Noise target 0.3; statistics over feasible designs. "fails (rule as written)" uses R2 = constraint gain ≥ 3 s; "fails with R2′" uses the relaxed criterion of deviation 1.

| problem | a | λ | d | m | constraints | feasible fraction | s | sd(U_feas)/s | constraint gain / s | box optimum infeasible | active | BOPE floor / s | best feasible corner / s | best of 60 random feasible / s | Δ / s | SLSQP agree | fails (rule as written) | fails with R2′ | task |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CRE21 | – | – | 3 | 2 | 3 | 0 of 262,144 Sobol designs | – | – | – | – | – | – | – | – | – | – | R1 | R1 | no |
| CRE22 | bump | 1 | 4 | 2 | 4 | 34.91 % | 0.003593 | 31.5 | 0.0 | no | [] | 94.5 | 91.3 | 4.6 | 5.0 | 36/36 | R2, R5 | R2′, R5 | no |
| CRE22 | bump | 2 | 4 | 2 | 4 | 34.91 % | 0.003593 | 49.4 | 0.0 | no | [] | 194.4 | 163.7 | 7.8 | 5.0 | 36/36 | R2, R5 | R2′, R5 | no |
| CRE22 | bump | 4 | 4 | 2 | 4 | 34.91 % | 0.003593 | 89.7 | 0.0 | no | [] | 395.7 | 310.4 | 14.2 | 5.0 | 36/36 | R2, R5 | R2′, R5 | no |
| CRE23 | bump | 1 | 4 | 2 | 4 | 64.29 % | 0.0154 | 6.0 | 0.0 | yes | [0] | 21.3 | 21.9 | 1.7 | 5.0 | 36/36 | R2 | – | **yes** |
| CRE23 | bump | 2 | 4 | 2 | 4 | 64.29 % | 0.0154 | 10.0 | 0.0 | no | [] | 47.5 | 37.6 | 2.2 | 5.0 | 36/36 | R2 | R2′ | no |
| CRE23 | bump | 4 | 4 | 2 | 4 | 64.29 % | 0.0154 | 20.0 | 0.0 | no | [] | 103.1 | 52.7 | 4.1 | 5.0 | 36/36 | R2 | R2′ | no |
| CRE24 | bump | 1 | 7 | 2 | 11 | 0.42 % | 0.02384 | 6.7 | 14.8 | yes | [6] | 2.6 | 6.3 | 3.1 | 19.8 | 0/36 | R3, R6 | R3, R6 | no |
| CRE24 | bump | 2 | 7 | 2 | 11 | 0.42 % | 0.02384 | 10.1 | 30.3 | yes | [6] | 5.6 | 12.7 | 3.6 | 35.3 | 32/36 | – | – | **yes** |
| CRE31 | held_back | 1 | 7 | 2 | 10 | 18.22 % | 0.02106 | 3.0 | 0.1 | yes | [6] | 8.9 | 0.3 | 4.7 | 5.1 | 36/36 | R2, R4 | R4 | no |
| CRE31 | held_back | 2 | 7 | 2 | 10 | 18.22 % | 0.02106 | 5.4 | 0.7 | yes | [7] | 26.7 | 1.4 | 8.6 | 5.7 | 36/36 | R2, R4 | R4 | no |
| CRE31 | held_back | 4 | 7 | 2 | 10 | 18.22 % | 0.02106 | 11.7 | 0.9 | yes | [7] | 71.8 | 4.3 | 22.6 | 5.9 | 36/36 | R2 | – | **yes** |
| CRE31 | bump | 1 | 7 | 3 | 10 | 18.22 % | 0.01023 | 6.0 | 0.4 | yes | [6] | 2.0 | 3.9 | 3.6 | 5.4 | 36/36 | R2, R3 | R3 | no |
| CRE31 | bump | 2 | 7 | 3 | 10 | 18.22 % | 0.01023 | 9.1 | 0.2 | yes | [6] | 6.0 | 8.9 | 4.3 | 5.2 | 36/36 | R2 | – | (passes, later in order) |
| CRE31 | bump | 4 | 7 | 3 | 10 | 18.22 % | 0.01023 | 15.4 | 0.1 | yes | [6] | 14.6 | 19.3 | 5.7 | 5.1 | 36/36 | R2 | – | (passes, later in order) |
| CRE32 | held_back | 1 | 6 | 2 | 9 | 2.58 % | 0.03795 | 4.4 | 0.5 | yes | [2, 3, 4] | 0.0 | none feasible | 2.5 | 5.5 | 36/36 | R2, R3 | R3 | no |
| CRE32 | held_back | 2 | 6 | 2 | 9 | 2.58 % | 0.03795 | 6.7 | 0.6 | yes | [2, 3, 4] | 0.0 | none feasible | 2.9 | 5.6 | 36/36 | R2, R3 | R3 | no |
| CRE32 | held_back | 4 | 6 | 2 | 9 | 2.58 % | 0.03795 | 11.2 | 0.7 | yes | [2, 3, 4] | 0.0 | none feasible | 3.8 | 5.7 | 36/36 | R2, R3 | R3 | no |
| CRE32 | bump | 1 | 6 | 3 | 9 | 2.58 % | 0.02417 | 3.6 | 0.1 | yes | [3] | 6.1 | none feasible | 3.1 | 5.1 | 36/36 | R2 | – | **yes** |
| CRE32 | bump | 2 | 6 | 3 | 9 | 2.58 % | 0.02417 | 5.7 | 0.1 | yes | [3] | 12.5 | none feasible | 3.9 | 5.1 | 36/36 | R2 | – | (passes, later in order) |
| CRE32 | bump | 4 | 6 | 3 | 9 | 2.58 % | 0.02417 | 10.5 | 0.2 | yes | [3] | 25.2 | none feasible | 5.1 | 5.2 | 36/36 | R2 | – | (passes, later in order) |
| CRE51 | held_back | 1 | 3 | 4 | 7 | 92.02 % | 0.01485 | 3.7 | 0.0 | no | [] | 10.2 | 8.9 | 1.4 | 5.0 | 36/36 | R2 | R2′ | no |
| CRE51 | held_back | 2 | 3 | 4 | 7 | 92.02 % | 0.01485 | 6.1 | 0.0 | no | [] | 23.3 | 6.9 | 1.7 | 5.0 | 36/36 | R2 | R2′ | no |
| CRE51 | held_back | 4 | 3 | 4 | 7 | 92.02 % | 0.01485 | 11.7 | 0.0 | no | [] | 51.1 | 4.5 | 2.3 | 5.0 | 36/36 | R2 | R2′ | no |
| CRE51 | bump | 1 | 3 | 5 | 7 | 92.02 % | 0.009838 | 5.6 | 0.0 | no | [] | 1.6 | 20.6 | 0.6 | 5.0 | 36/36 | R2, R3 | R2′, R3 | no |
| CRE51 | bump | 2 | 3 | 5 | 7 | 92.02 % | 0.009838 | 8.6 | 0.0 | no | [] | 5.4 | 28.8 | 0.8 | 5.0 | 36/36 | R2 | R2′ | no |
| CRE51 | bump | 4 | 3 | 5 | 7 | 92.02 % | 0.009838 | 15.1 | 0.0 | no | [] | 14.7 | 46.8 | 1.3 | 5.0 | 36/36 | R2 | R2′ | no |

Not screened beyond cost: Truss10D (14 constraints, one objective, 1.1 s per 1000 designs; about 10 % of 2000 random designs feasible), Truss25D/72D/120D, MODAct CTS1 (d = 20, 9 ms per design). **Excluded by the cost rule, not validated.**

Reading:
- **Constraints are rarely active at the optimum of U on these problems.** With the Chebyshev g and either unmeasured part, only CRE24 has a constraint that costs anything at the optimum (30 s). On CRE23, CRE31, CRE32 the box optimum is infeasible by a hair (gain 0.0–0.9 s); on CRE22 and CRE51 it is feasible. A paper claim about "hard limits at the optimum" would rest on one problem.
- Feasible fractions of the four tasks: 64 %, 18 %, 2.6 %, 0.42 %. CRE21 has no feasible design among 262,144 Sobol points and cannot be scored.
- **Two things the rule did not screen and should have** (found after the runs, section 4): the number of optimum coordinates on the cube boundary (CRE31: 6 of 7; CRE24: 3 of 7; CRE32: 2 of 6; CRE23: 0 of 4), and non-smooth outcomes (CRE24 rounds x₃).
- "Best of 60 random feasible designs" is a strong reference on these tasks (1.7–4.9 s on three of them, below the BOPE floor on CRE32 and CRE24): being told which designs are feasible is most of the problem.

## 3. Results

Budget 60, regret under U_c in noise scales s, mean ± SE. Figure: `figures/v3_constraints.png` (script `figures/plot_v3_constraints.py`). Tables are the unedited output of `code_v3/scripts/summarize_v3.py` (`results_v3/summary_dev.md`, `summary_eval.md`; at 40 comparisons: `summary_eval_at40.md`).

### 3.1 Development task (settings were chosen here; not evidence)

### CRE23, a = bump[0, 1, 2, 3], λ = 1, human = penalised, budget 60, scored at 60

feasible fraction 64.29 %; s = 0.0154; Δ = 5.0 s; references in s: BOPE floor 21.3, best feasible corner 21.9, best of 60 random feasible 1.7, best of 120 random (U_c) 1.5; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3 (0,1,2) | 0.29 ± 0.10 | 0.38 | 0.67 ± 0.20 | 0.48 ± 0.30 | 0/3 | 0.00 | 0.29 ± 0.10 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 40 (0 / 30) | 0.64 | 2.0 / 58.0 | 124 | 0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 0.46 ± 0.21 | 0.59 | 2.02 ± 0.41 | 0.53 ± 0.43 | 0/3 | 0.00 | 0.46 ± 0.21 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 31 (0 / 20) | 0.65 | 0.0 / 60.0 | 87 | 0 |
| ours_v2_beta1_noverify | 3 (0,1,2) | 0.58 ± 0.40 | 0.25 | 4.35 ± 0.64 | 1.14 ± 0.27 | 0/3 | 0.00 | 0.58 ± 0.40 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 15 (0 / 0) | 0.67 | 4.0 / 56.0 | 72 | 0 |
| ours_v2_beta1_nocon | 3 (0,1,2) | 1.00 ± 0.48 | 0.78 | 6.82 ± 1.94 | 2.57 ± 1.97 | 0/3 | 0.00 | 1.00 ± 0.48 (3) | 0.32 ± 0.05 | 0.33 ± 0.06 | 14 (0 / 0) | 0.65 | 1.0 / 59.0 | 28 | 0 |
| pbo_v2_beta1 | 3 (0,1,2) | 1.06 ± 0.27 | 0.96 | 13.02 ± 1.70 | 4.69 ± 0.95 | 0/3 | 0.08 | 1.06 ± 0.27 (3) | 0.36 ± 0.03 | 0.36 ± 0.03 | 0 (0 / 0) | – | 0.0 / 60.0 | 10 | 0 |
| pbo_eubo | 3 (0,1,2) | 1.14 ± 0.67 | 0.85 | 2.40 ± 0.78 | 1.27 ± 0.59 | 0/3 | 0.06 | 1.14 ± 0.67 (3) | 0.24 ± 0.04 | 0.24 ± 0.04 | 0 (0 / 0) | – | 0.0 / 60.0 | 40 | 0 |
| pbo_v2_beta1_feasoracle | 3 (0,1,2) | 0.40 ± 0.28 | 0.17 | 5.37 ± 2.47 | 0.72 ± 0.24 | 0/3 | 0.00 | 0.40 ± 0.28 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 9 | 0 |
| oracle | 1 (0) missing [1, 2] | 0.01 ± nan | 0.01 | 0.11 ± nan | 0.01 ± nan | 0/1 | 0.00 | 0.01 ± nan (1) | – | – | 70 (0 / 0) | 0.93 | 0.0 / 0.0 | 103 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.77 ± 0.28 | -2.8 | 3/3 | 0,1,2 |
| ours_v2_beta1 − pbo_eubo | -0.85 ± 0.59 | -1.5 | 3/3 | 0,1,2 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.17 ± 0.28 | -0.6 | 2/3 | 0,1,2 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | -0.11 ± 0.27 | -0.4 | 2/3 | 0,1,2 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -0.67 ± 0.06 | -10.7 | 3/3 | 0,1,2 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.61 ± 0.46 | -1.3 | 3/3 | 0,1,2 |
| ours_v2_beta1 − ours_v2_beta1_noverify | -0.29 ± 0.36 | -0.8 | 2/3 | 0,1,2 |
| ours_v2_beta1 − ours_v2_beta1_nocon | -0.70 ± 0.48 | -1.5 | 2/3 | 0,1,2 |

On the development task ours is ahead of PBO v2 by 0.8 ± 0.3 s (3/3), the feasibility-oracle PBO closes that gap (0.40 against 0.29), ignoring the constraints (`_nocon`) puts ours at PBO's level (1.00 against 1.06) with a third of its duels wasted, and the incumbent simulations (`_noverify`) are not resolvably useful (−0.3 ± 0.4). BOPE: two runs were stopped unfinished after 14 minutes each. Oracle: 1 seed.

### 3.2 Evaluation tasks (rescored logs, `results_v3/eval_rescored/`; CRE24 regrets shifted by +1.254 s for every method, section 4)

### CRE31, a = held-back objective, λ = 4, human = penalised, budget 60, scored at 60

feasible fraction 18.22 %; s = 0.02106; Δ = 5.9 s; references in s: BOPE floor 71.8, best feasible corner 4.3, best of 60 random feasible 22.6, best of 120 random (U_c) 26.3; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2 (0,2) missing [1] | 1.48 ± 1.48 | 1.48 | 18.79 ± 5.45 | 3.59 ± 0.18 | 0/2 | 0.00 | 1.48 ± 1.48 (2) | 0.00 ± 0.00 | 0.02 ± 0.00 | 46 (0 / 28) | 0.43 | 4.0 / 56.0 | 307 | 0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 0.00 ± 0.00 | 0.00 | 8.46 ± 2.70 | 0.45 ± 0.33 | 0/3 | 0.00 | 0.00 ± 0.00 (3) | 0.06 ± 0.06 | 0.06 ± 0.06 | 41 (0 / 11) | 0.48 | 0.0 / 60.0 | 388 | 0 |
| pbo_v2_beta1 | 2 (0,1) missing [2] | 1.19 ± 0.57 | 1.19 | 9.06 ± 2.00 | 3.60 ± 0.96 | 0/2 | 0.04 | 1.19 ± 0.57 (2) | 0.39 ± 0.03 | 0.39 ± 0.03 | 0 (0 / 0) | – | 0.0 / 60.0 | 12 | 0 |
| pbo_eubo | 3 (0,1,2) | 2.72 ± 0.78 | 2.18 | 4.28 ± 1.18 | 3.42 ± 0.84 | 0/3 | 0.22 | 2.72 ± 0.78 (3) | 0.73 ± 0.07 | 0.73 ± 0.07 | 0 (0 / 0) | – | 0.0 / 60.0 | 40 | 0 |
| pbo_v2_beta1_feasoracle | 2 (0,1) missing [2] | 0.00 ± 0.00 | 0.00 | 14.88 ± 0.52 | 0.53 ± 0.18 | 0/2 | 0.00 | 0.00 ± 0.00 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 8 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 2.34 ± nan | nan | 0/1 | 0 |
| ours_v2_beta1 − pbo_eubo | -0.48 ± 1.26 | -0.4 | 1/2 | 0,2 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 1.48 ± 1.48 | 1.0 | 0/2 | 0,2 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | 2.96 ± nan | nan | 0/1 | 0 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -1.19 ± 0.57 | -2.1 | 2/2 | 0,1 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -1.19 ± 0.57 | -2.1 | 2/2 | 0,1 |

### CRE32, a = bump[0, 1, 2, 3], λ = 1, human = penalised, budget 60, scored at 60

feasible fraction 2.58 %; s = 0.02417; Δ = 5.1 s; references in s: BOPE floor 6.1, best feasible corner none, best of 60 random feasible 3.1, best of 120 random (U_c) 7.7; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2 (0,1) missing [2] | 0.88 ± 0.35 | 0.88 | 1.62 ± 0.61 | 0.30 ± 0.14 | 0/2 | 0.00 | 0.88 ± 0.35 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 44 (0 / 30) | 0.33 | 1.0 / 59.0 | 309 | 0 |
| sim_design_composite_v2_beta1 | 2 (0,1) missing [2] | 0.38 ± 0.15 | 0.38 | 1.05 ± 0.05 | 0.59 ± 0.43 | 0/2 | 0.00 | 0.38 ± 0.15 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 44 (0 / 30) | 0.30 | 0.0 / 60.0 | 231 | 0 |
| pbo_v2_beta1 | 3 (0,1,2) | 2.09 ± 0.92 | 1.95 | 11.48 ± 0.82 | 4.21 ± 2.60 | 0/3 | 0.56 | 2.09 ± 0.92 (3) | 0.88 ± 0.04 | 0.88 ± 0.04 | 0 (0 / 0) | – | 0.0 / 60.0 | 8 | 0 |
| pbo_eubo | 2 (0,1) missing [2] | 5.49 ± 2.03 | 5.49 | 4.63 ± 0.45 | 5.75 ± 1.94 | 1/2 | 0.46 | 3.46 ± nan (1) | 0.88 ± 0.09 | 0.88 ± 0.09 | 0 (0 / 0) | – | 0.0 / 60.0 | 51 | 0 |
| pbo_v2_beta1_feasoracle | 2 (0,2) missing [1] | 0.71 ± 0.05 | 0.71 | 1.59 ± 0.24 | 1.02 ± 0.40 | 0/2 | 0.00 | 0.71 ± 0.05 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 9 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -1.28 ± 1.23 | -1.0 | 2/2 | 0,1 |
| ours_v2_beta1 − pbo_eubo | -4.61 ± 1.68 | -2.7 | 2/2 | 0,1 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.50 ± 0.50 | 1.0 | 0/2 | 0,1 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | 0.57 ± nan | nan | 0/1 | 0 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -2.14 ± 0.94 | -2.3 | 2/2 | 0,2 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -1.79 ± 1.74 | -1.0 | 2/2 | 0,1 |

### CRE24, a = bump[0, 1, 2, 3], λ = 2, human = penalised, budget 60, scored at 60

feasible fraction 0.42 %; s = 0.02384; Δ = 35.3 s; references in s: BOPE floor 6.8, best feasible corner 13.9, best of 60 random feasible 4.9, best of 120 random (U_c) 22.8; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2 (0,1) missing [2] | 0.73 ± 0.50 | 0.73 | 4.10 ± 0.23 | 1.83 ± 0.55 | 0/2 | 0.00 | 0.73 ± 0.50 (2) | 0.01 ± 0.01 | 0.01 ± 0.01 | 46 (0 / 29) | 0.36 | 2.0 / 58.0 | 299 | 0 |
| sim_design_composite_v2_beta1 | 1 (0) missing [1, 2] | 1.45 ± nan | 1.45 | 6.11 ± nan | 1.28 ± nan | 0/1 | 0.00 | 1.45 ± nan (1) | 0.00 ± nan | 0.00 ± nan | 46 (0 / 30) | 0.57 | 0.0 / 60.0 | 246 | 0 |
| pbo_v2_beta1 | 2 (0,1) missing [2] | 25.17 ± 0.08 | 25.17 | 29.99 ± 0.26 | 28.51 ± 2.71 | 2/2 | 1.00 | – (0) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 10 | 0 |
| pbo_eubo | 2 (0,2) missing [1] | 26.30 ± 0.05 | 26.30 | 32.99 ± 1.94 | 29.33 ± 0.97 | 2/2 | 1.00 | – (0) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 46 | 0 |
| pbo_v2_beta1_feasoracle | 2 (0,1) missing [2] | 1.65 ± 0.99 | 1.65 | 2.38 ± 1.12 | 1.12 ± 0.10 | 0/2 | 0.00 | 1.65 ± 0.99 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 44 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -24.43 ± 0.58 | -42.1 | 2/2 | 0,1 |
| ours_v2_beta1 − pbo_eubo | -26.01 ± nan | nan | 1/1 | 0 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -1.22 ± nan | nan | 1/1 | 0 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | -0.91 ± 0.49 | -1.9 | 2/2 | 0,1 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -23.52 ± 1.07 | -22.0 | 2/2 | 0,1 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -23.79 ± nan | nan | 1/1 | 0 |


### 3.3 Decision rule applied (protocol 0.6)

| task | feasible | ours − best PBO (paired) | ours − BOPE | PBO duels with an infeasible design (v2 / EUBO) vs ours | PBO infeasible recommendations, all checkpoints (v2 / EUBO) vs ours | oracle-PBO closes the gap? | verdict by the rule |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CRE31 | 18 % | best PBO = v2: +2.3 s on the one common seed (ours worse) | not run | 0.39 / 0.73 vs 0.00 | 0.04 / 0.22 vs 0.00 | yes (0.00 s) | **not supported** |
| CRE32 | 2.6 % | best PBO = v2: −1.3 ± 1.2 s (2/2), 1.0 SE | not run (crash) | 0.88 / 0.88 vs 0.00 | 0.56 / 0.46 vs 0.00 | yes (0.71 s vs ours 0.88 s) | **not supported** (within 2 SE) |
| CRE24 | 0.42 % | best PBO = v2: −24.4 ± 0.6 s (2/2) | not run (crash) | 1.00 / 1.00 vs 0.01 | 1.00 / 1.00 vs 0.00 | yes (1.65 s vs ours 0.73 s) | PBO leg supported, BOPE leg untested |

Overall by the rule: on the tasks with feasible fraction ≤ 20 % the result is **mixed** (not supported on two, half-supported on one), and H1 itself is untested for want of BOPE. The prediction of 0.1 holds in direction: the gap to PBO v2 is +2.3 s (one seed), −1.3 s, −24.4 s at 18 %, 2.6 %, 0.42 %; on the development task at 64 % it is −0.8 s, which I did not predict (I expected no gap at 50 % or more).

What the pilot does show, in the order of how much I trust it:
1. **Wasted questions.** PBO's share of design duels containing an infeasible design is 0.24–0.39 at 64 %, 0.39–0.73 at 18 %, 0.88 at 2.6 %, 1.00 at 0.42 %; ours 1 infeasible duel of 346 over the six evaluation runs (sim+design: 11 of 360, all on CRE31); PBO v2 325 of 420, PBO-EUBO 356 of 420. This is a count from the logs and does not depend on the optimum.
2. **Infeasible recommendations.** Final: PBO 4/4 on CRE24, 1/5 on CRE32, 0/5 on CRE31; over all checkpoints 100 %, about 50 %, 4–22 %. Ours and sim+design: 0 of 12 final recommendations, 0 of 144 checkpoints infeasible; PBO v2 45 of 84 checkpoints, PBO-EUBO 43 of 84.
3. **Regret.** PBO fails outright only on CRE24. On CRE32 the penalised human teaches PBO v2 the feasible region within about 50 comparisons (regret 11.5 s at 20, 4.2 s at 40, 2.1 s at 60 against ours 1.6, 0.3, 0.9): the gap is in the first 40 comparisons and is not resolved at 60.
4. **Not specific to our method.** `pbo_v2_beta1_feasoracle` (a simulator-using method) matches ours on every task, and `sim_design_composite_v2_beta1` matches or beats ours (CRE31 0.00 vs 1.48, CRE32 0.38 vs 0.88, CRE24 1.45 vs 0.73 with one seed). Outcome duels: 1–4 of 60.
5. Ours uses the whole simulation cap (44–46) with 28–30 incumbent simulations, of which 33–43 % are feasible.

Secondary setting (ii) (human judges U only) was **not run** (compute cap); it is in the node job.

## 4. Failures found during the pilot, and what was done

1. **BOPE with constraints crashes when no simulated design is feasible** (CRE32 seed 0, CRE24 seed 1: `ValueError: samples should have at least 3 dimensions`, from BoTorch's infeasible-cost estimate calling the learned objective on a 2-d tensor). Fixed after the pilot batch (`methods/core.py`, objective wrapper), regression test added. **BOPE is also 3–6 times slower than in v2** because BoTorch's baseline pruning cannot be combined with a learned objective plus constraints: at d = 4 a run did not finish in 14 minutes on the loaded login node. No BOPE number exists for any constrained task. The BOPE floor in the tables is the regret BOPE would converge to, not a measurement.
2. **CRE24's cached feasible optimum was a local optimum.** A recommendation of ours had regret −1.02 s. Cause: BOCoDe's CRE24 evaluates `torch.round(x3)` (number of gear teeth), so the outcomes are piecewise constant in one variable and the feasible optimum sits on a rounding step; 32 of 36 (later 79 of 84) SLSQP starts agree on a worse point, so my validation rule R6 (SLSQP agreement) validated nothing. The optimum search now also uses farthest-point starts and differential evolution; the CRE24 value in the cache (−0.800504) is the best of 12 differential-evolution runs plus a feasible polish, 1.254 s above the pilot's, and I trust it to about 0.05 s only. An independent differential-evolution check reproduces the optima of CRE23, CRE31 and CRE32 to 10⁻⁴ s (`results_v3/optimum_check_differential_evolution.json`). **Rescoring:** `scripts/rescore_v3.py` shifted every CRE24 regret by +1.254 s (all methods alike) into `results_v3/eval_rescored/`; the originals are in `results_v3/eval/`, the caches as they were during the pilot in `results_v3/caches_at_pilot_f342bcc4/`. In the pilot's CRE24 runs the human's rejection step was therefore Δ = 35.3 s (margin 6.25 s instead of 5 s); the node job will use 34.0 s. After rescoring the smallest regret in any log is +0.0001 s. **CRE24 violates the smoothness premise of the paper** in the same way as CRE25 (which is on the avoid list); its large effect is about never finding a 0.4 % region and does not depend on this, but its regrets below about 2 s do.
3. **CRE31 is a boundary task.** Its optimum is x = (1, 1, 1, 0.17, 1, 1, 1): the all-ones edge, moved along x₄ until a constraint binds. Three methods end on it to 10⁻³ s. This is the corner artefact of notes/12 item 4 in a constrained form; the rule's "best feasible corner ≥ 3 s" (4.3 s here) did not catch it. CRE31 says little about learning.
4. **Seeds.** The login node's load rose from about 50 to 130 during the batch; runs of ours took 4–6.5 minutes instead of the 2 measured on the development task, and the batch was stopped at the cap.
5. **A process-management mistake of mine that may have affected another agent:** at about 13:12 I ran `pkill -u istewart -f run_batch.py` to stop my own batch. The pattern matches any `run_batch.py` of this user on the login node. Afterwards one orphaned worker process with working directory `code_v4` was running, which suggests that a batch started from `code_v4` lost its parent at that moment; its in-flight runs would finish, later task lines would not start. Whoever runs from `code_v4` should check with `scripts/check_runs.py` and rerun missing lines. All later stops were by verified PID.

## 5. What would make a referee distrust this

- 1–3 seeds; unequal seeds per cell; no BOPE; no setting (ii); no sensitivity to the penalty size.
- Task selection: the rule was relaxed after the screening table was seen (before any run); under the rule as written only CRE24 qualifies, and CRE24 is non-smooth. Of four tasks one is the development task, one a boundary task, one non-smooth. **CRE32 is the only clean evaluation task, and there the regret gap is 1.0 SE.**
- The penalised human is my construction (step Δ, saturating slope, margin 5 s). A harsher step makes PBO's latent function rougher; a pure hinge was not tried. On CRE24 Δ is 34 s because the constraint gain is 29 s.
- Ours was given three design iterations on the development task (0.7); PBO received none and has no mechanism to use one. The fair preference-only baseline for a constrained problem may be a PBO with a classification-style feasibility model learned from the human's rejections; not built.
- The effect is produced equally by an oracle-PBO: the contribution is "use the simulator's constraints", i.e. constrained BO. It does not rescue the paper's dimension claim (all tasks have d ≤ 7; the naturally high-dimensional trusses were excluded on cost).
- The ground truth of CRE24 is known to about 0.05 s only.

## 6. Node job C1 (nothing submitted)

Task file `results_v3/slurm_tasks/C1_constraints.tasks`, **840 runs**, for `/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh <snapshot of code_v3> C1 <file>` (one thread per run; caches for the four main tasks are in `code_v3/pmpbo/data/`; the warm step computes the optima of the `--pen-margin 20` variants, about 1–2 minutes each).
- Main (540): CRE23 (development, to be labelled), CRE31, CRE32, CRE24 × 9 methods (`ours_v2_beta1`, `sim_design_composite_v2_beta1`, `bope`, `pbo_v2_beta1`, `pbo_eubo`, `pbo_v2_beta1_feasoracle`, `oracle`, `ours_v2_beta1_noverify`, `ours_v2_beta1_nocon`) × seeds 0–14, budget 60 → `v3_C1_constraints`.
- Setting (ii) (120): `--human u_only`, `pbo_v2_beta1` and `pbo_eubo` → `v3_C1_uonly`.
- Penalty sensitivity (180): `--pen-margin 20`, ours and both PBOs → `v3_C1_margin20`.
- **Estimate.** Measured here on a loaded login node, four runs in parallel: ours / sim+design 105–135 s at d = 4 and 230–390 s at d = 6–7; PBO v2 and oracle-PBO 8–45 s; PBO-EUBO 40–50 s; oracle 105 s (d = 4). **BOPE is not measured** (no run finished; > 14 min at d = 4); I extrapolate 30–60 minutes per run at d = 6–7. Sum: about 25 core-hours for the 300 runs of our engine, 6 for PBO variants and oracle, 30–60 for the 60 BOPE runs: **60–90 core-hours, 30–45 node-minutes of work at 126 parallel, wall time set by the slowest BOPE run; request 2 hours.**
- **Before submitting:** (1) decide whether CRE24 stays (it is non-smooth; if it stays, have its optimum validated independently and label it), and whether CRE31 stays (boundary optimum); a clean replacement needs new screening with an "interior optimum" and a "smooth outcomes" rule — CRE31 and CRE32 with `bump` at λ = 2 pass the present rule and are untested alternatives. (2) Decision rule as in 0.6, applied per task with 15 seeds; the claim to test is no longer "ours beats both" but, at most, "with a simulator the human is not asked about infeasible designs, and this decides the outcome when the feasible region is below about 1–3 % of the box"; C1 will show whether the 2.6 % case resolves.

## 7. Compute used

Login node, at most 4 single-thread processes: screening 3 min (2 processes); development 13:05–13:35 (three iterations of the constraint handling, two aborted batches after code fixes found by tests); evaluation 13:28–14:07 (stopped by hand). About 67 minutes of wall time with jobs running, i.e. about 7 minutes over the cap, plus about 15 minutes of single-process work afterwards (optimum recomputation and differential-evolution checks) and three runs of the test suite (5 minutes each, one process).
