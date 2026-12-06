# Other attempts: what was tried, what it showed, and why it is not in the paper

> **Do not write any of this into the paper.** These are attempts we have decided to keep out of the paper. This file
> is an internal record of what was done and why it was left out. Do not add these experiments, baselines, benchmarks
> or decisions to the main text or the appendix unless the user explicitly asks for a specific item.

This file records the experiments, baselines, benchmarks and method variants that were run or considered for
the MOCHI paper but are **not reported** in it, or are reported only in one sentence. For each one: what was done,
what it showed, why it is left out, and where the evidence lives.

Paths starting `prefbo_runs/` are under `/pscratch/sd/i/istewart/prefbo_runs/`. `notes/NN` means `notes/NN_*.md`
in this repository. Regret is in noise scales. "d=50" means the five embedded RE problems at 50 design variables,
10 seeds, unless stated otherwise.

Last updated: 2026-12-05.

---

## 1. Baselines run but not reported

### 1.1 BOAP (Avkumar et al., ECML PKDD 2024)
- **What:** a faithful reimplementation in `pmpbo/methods/boap.py` (notes/32 §2). It has a rank GP on the
  unmeasured property, and the property is used as an input feature of a GP on the measured objective. Variants:
  guessed or true trade-off, with or without the list of relevant variables.
- **Result:** regret about 17 at d=50 (MOCHI-Joint 0.63), and 10 or more behind MOCHI on the small native
  problems (notes/37 §2–3).
- **Why not in the paper:** BOAP optimizes a measured objective. It never trades the unmeasured part off against
  the measured outcomes, so in our setting it reduces to BO on the measured part. A row that loses by about 16
  noise scales for a structural reason says nothing about MOCHI, and invites "is the adaptation fair?". Cut on
  2026-12-01, when the user asked to reduce the number of baselines. It is cited in the introduction.
- **Evidence:** `prefbo_runs/suite_named`, `prefbo_runs/v5_named`, `analysis/analyse_named.out`, notes/32, 37, 38.

### 1.2 Theiner et al. (2026), AR(1) multi-modal surrogate
- **What:** a reimplementation with their likelihood and three-phase query schedule (notes/32 §1). One forced
  change: the Laplace latent posterior was replaced by EP after a trace defect.
- **Result at d=50:**

  | Variant | Regret |
  |---|---|
  | Given the list, true trade-off | 2.40 |
  | Given the list, guessed trade-off | 3.63 |
  | Without the list | 8.2–8.9 |

  MOCHI-Joint (0.63) is lower in 10/10 seeds against the true-trade-off variant, but the problem-level 95%
  interval includes zero (−0.40 to 3.94). On the small native problems, the true-trade-off variant was ahead of
  MOCHI at 20 comparisons on 8/8 problems; MOCHI was ahead by 100 comparisons.
- **Validation problem:** 30 of the 50 d=50 runs fail our pre-written check on the optimizer traces, so the
  results were labelled "run, not validated". 27 native runs were also killed for running out of memory.
- **Why not in the paper:** the comparison needed a paragraph of caveats. Guess-g and Given-g are the same
  proxy-plus-residual idea run cleanly, and the method section cites Theiner et al. for them. The 2026-12-01 plan
  kept one appendix sentence with the d=50 numbers. That sentence was later lost in editing.
- **Open:** restoring the one sentence is recommended, because reviewers look for independently established
  baselines (Faez's review, item 6).
- **Evidence:** as for BOAP; `pmpbo/methods/theiner.py`.

### 1.3 BOPE-style "build a set, then pick" workflows
- **What:** BOPE-then-pick (several schedules), MOBO-then-pick, random-then-pick, MOBO-pick-refine, BO with a fixed
  trade-off (`bope_then_pick*`, `mobo_then_pick*`, `random_then_pick*`, `fixed_weight_mobo*`).
- **Result:** each ends within 0.16 of the best design in its own candidate set.
- **Why not in the paper:** their regret measures the quality of the candidate set, not how well the method learns
  the preference. One sentence in C.6 says this. BOPE-then-refine is kept, as MOCHI-Staged.
- **Evidence:** `prefbo_runs/suite_baselines`, `suite_baselines2`, `v5_heldout_knownS`.

### 1.4 Smaller baseline variants
| Variant | Result | Status |
|---|---|---|
| MOCHI-Staged with 40 outcome comparisons instead of 20 | 1.27 at d=50; narrows Joint's lead to 0.64 | One sentence in C.6 |
| PBO with a learned embedding (`pbo_v3_embedG`) | notes/63 | Not reported. The oracle-direction version stays in the ablation |
| Random HeSBO subspace floor (notes/62 §4a) | notes/63 | Not reported |
| Shared-prior simulator-informed PBO (`sipbo_v3`) | 4.97 / 5.74 | Appendix C.6. The separate-prior version is the main baseline |
| Sparse-prior PBO (`pbo_v3_sparse`) | 7.31 without the list | Appendix C.6 |
| qEUBO (`pbo_eubo`) | 6.92 without the list | Appendix C.6 |

---

## 2. Benchmarks and problems not used

### 2.1 Truss problems (TRUSS72, TRUSS120, Truss200)
- **What:** natural high-dimensional truss design, a pre-registered confirmatory block (notes/45–50), a
  simulator-baseline block (notes/67–72), and a three-query rerun (`prefbo_runs/v13_truss3q`,
  `drivers/truss3q/REPORT.md`).
- **Result:**
  - MOCHI-Joint collapsed on TRUSS72. The outcome model was inaccurate, and outcome comparisons asked the engineer
    about predicted profiles that are physically impossible.
  - Without the list, MOCHI-Staged 3.60 vs the stronger PBO 5.63. MOCHI-Joint was not reliably better than PBO.
  - The list raised the g∘h regret on TRUSS72 and TRUSS120.
  - Truss200 (run later in the high-d study): MOCHI-Joint with the list collapsed on 9/10 seeds (mean 89.6, mostly
    g∘h); Staged 4.62; PBO 6.54.
- **Why not in the paper:** user decision of 2026-12-02 and 12-03. The trusses make Staged look better than the more
  novel Joint, and the Joint collapse comes from an outcome-model failure that is not the paper's subject. Truss200
  was excluded after its result was seen, as part of the truss family. The paper never mentions trusses, and must
  not claim that "all screened problems" are reported.

### 2.2 BikeBench
- **What:** bicycle frame design with 48 variables. The unmeasured part was BikeBench's usability score, a model
  trained on human ratings, which depends on three frame variables. It passed screening only after an amendment
  (`drivers/bike/PLAN.md`). The code is untrusted: run on compute nodes only, never redistributed.
- **Result:** MOCHI-Joint with the list 4.02 ± 0.89 vs PBO with the list 4.31 ± 0.48 (10 seeds). Two seeds were stuck
  at a corner with regret about 9: early comparisons made the model of a extrapolate the wrong way, the true optimum
  left the plausible set, and the method kept comparing near-identical corner designs. Over 30 seeds, 3.48 ± 0.41,
  with 3 of 30 stuck. Without the list, 4.61 vs 5.31 (p = 0.28).
- **Why not in the paper:** a modest and unreliable gain. The "spread" fix (Section 3.3) did not hold up.
- **Evidence:** `drivers/bike/`, `drivers/bike/diag/`, `prefbo_runs/v11_bike_*`.

### 2.3 Held-back real objectives as the unmeasured part
- **What:** screening tried hiding one real RE objective from the simulator, on every RE problem
  (`suite/screening/screening_table.csv`).
- **Result:** no valid task. Either no weight makes ignoring the objective cost 10 noise scales (RE31, RE35, RE61),
  or a corner of the design space solves the task (RE33, RE34, RE37, RE41). RE42 passes with held-back objectives,
  but its tasks use the bump by the fixed selection order. On RE37 an older audit found ignoring it costs only
  about 0.2.
- **Why not in the paper:** the RE objectives are mostly monotone in the design variables, so hiding one leaves
  little to learn.
- **Open:** Faez's review asks for exactly this. One appendix sentence with the evidence was planned and not yet
  added. The paper only says that no benchmark records a quality the simulator omits.

### 2.4 Problems dropped at screening
| Problem | Reason |
|---|---|
| RE21 | Only one measured outcome |
| RE31, RE32 | No task passes screening |
| RE33 | Passes at the native dimension, fails at d=50 (best corner and utility spread) |
| RE37 | Validation problem, used for development only |
| CEC2020 p33 | No weight of the bump gives the target cost |

### 2.5 Target-then-minimize on the natural problems
- **CEC2020:** not run (user, 2026-12-05). 17 of 18 CEC problems had no feasible design in 65,536 random samples;
  most have equality constraints.
- **Mazda two-car and three-car:** screening started 2026-12-05 (`drivers/mazda_ttm/`) but dropped by the user the same evening ("we drop target-then-minimize thing") before it finished; the reference-optimum search had run over 2 h. No runs, not in the paper.
- **MOPTA08:** run and reported in C.4.

---

## 3. Method variants not adopted

### 3.1 Two-query MOCHI (no outcome comparisons)
`sim_design_composite_v3*`. Regret 0.65 at d=50, against 0.63 for MOCHI-Joint. The user decided on 2026-12-02 that
MOCHI uses all three query types. The two-query version appears only as the "no outcome comparisons" ablation.

### 3.2 Sparsity prior to learn the relevant variables (method v4)
`ours_v3_sparse`. 7.18 vs 3.83 at d=50 without the list, i.e. worse. The cause was a MAP fit that collapsed the
global shrinkage, so wrong variables were switched on (notes/34). Not reported.

### 3.3 "Spread" candidates
`ours_v3_spread`, motivated by the BikeBench corner lock-in. 1.90 vs 4.02 on BikeBench seeds 0–9, but a placebo that
varies three random non-relevant variables did about as well. On fresh seeds 10–29: 2.87 vs 3.21 (not significant),
placebo 2.68. The gain comes from extra local candidates, not from the relevant variables. Not adopted
(`prefbo_runs/drivers/spread/REPORT.md`).

### 3.4 Agentic MOCHI (deferred)
An LLM that reads the engineer's description of the unmeasured quality and proposes the relevant variables. Parked
on 2026-12-02. Supervisor-style agentic BO already exists, and given the list MOCHI is already close to the oracle.

### 3.5 Earlier method versions
v2 (`ours_v2_beta1`), v3 development versions and v4 are superseded by v3 (`ours_v3`, code snapshot `v5_R3`).

---

### 3.6 MOCHI-MR, a round-based variant for the regret theorem (2026-12-05, dropped)

**What:** a round-based MOCHI (simulations first, outcome model frozen, 5 rounds of 10 outcome + 10 design comparisons chosen by answer-independent variance, elimination with beta = 2 over a fixed candidate set built from simulation data), implemented so that the MR-LPF-style regret theorem (restored briefly in orange as Theorem 3 and a new appendix, then moved to theory.tex) would cover an algorithm we ran.

**Result (partial, 361 of 400 runs, not independently checked; regret in noise scales, mean over embedded problems):**
```
ours_mr d=orig: 3.54 (50 runs)
ours_mr d=10: 5.68 (50 runs)
ours_mr d=20: 8.05 (34 runs)
ours_mr d=50: 8.71 (19 runs)
ours_mr_knownS d=orig: 1.95 (50 runs)
ours_mr_knownS d=10: 4.06 (50 runs)
ours_mr_knownS d=20: 6.02 (38 runs)
ours_mr_knownS d=50: 7.28 (20 runs)
```
For comparison, MOCHI-Joint with the list: 0.27 / 0.31 / 0.41 / 0.63; PBO with the list at d=50: 5.33. MR's best candidate design already had regret about 1.3, 3.4, 5.4 and 7 at d = original, 10, 20, 50: the fixed candidate set that the round-based proof requires is the bottleneck, and MOCHI-Joint avoids it by continuous search after every answer.

**Why not in the paper:** user decision 2026-12-05, "delete mochi-mr we will not do it that way and delete that theory". The MR theorem was removed from the paper and from theory.tex; code (workcopies/v22_mr), runs and drivers were deleted. A proof sketch for a theory version of MOCHI-Joint is in paper_work/joint_proof/ instead.

## 4. Protocol decisions worth remembering

- **One screening rule for all problems (2026-12-05).** Cost of ignoring a within 10 ± 20%, best corner regret at
  least 3, utility spread 2 to 30. Two further checks are no longer part of the rule: every near-maximizer of g∘h
  has regret at least 3, and an independent search confirms the optimum. Under the three-criterion rule, 25 of 56
  embedded candidates pass (24 under the old five-check rule). The three RE35 tasks failed the optimum check by
  0.17–0.21.
- **RE42 uses target-then-minimize.** RE42's Chebyshev task failed only the near-maximizer check (1.07 at d=6). Once
  embedded, the target-then-minimize task also fails that check (0.95 at d=50). Chebyshev on RE42 is being run on
  2026-12-05 to compare (`prefbo_runs/v19_re42cheb`, `prefbo_runs/drivers/re42cheb/`).
- **MOPTA08 screening.** MOPTA08 failed the near-maximizer and optimum checks and was admitted under an amended
  rule, decided after its screening result was seen. That amended gate was then pre-registered for the other natural
  problems. The user decided (2026-12-03) not to disclose this in the paper. MOPTA08 uses seeds 10–19.
- **CPU binding (2026-12-05).** Jobs 62567575, 62577906 and 62623750 ran on two hardware threads, because the node
  step lacked `-c 256 --cpu-bind=none`. About 206 node-hours were lost. Results are unaffected: reruns are
  identical.

---

## 5. Items from Faez's review (`Bella_benchmarking.pdf`) not done

| Item | Status |
|---|---|
| Held-back real objectives | Dismissed with evidence (2.3). The sentence is still to be added |
| Varying how much the unmeasured part matters | Done (2026-12-05): no a, cost 3 and cost 30, in `tab:sims` |
| Other shapes of the unmeasured part (multimodal, non-smooth, non-axis-aligned, dense) | Not done |
| Non-additive utility | Not done. Additivity is a stated assumption |
| Other engineer models (random flips, probit, heteroscedastic) | Random flips of 10% done (2026-12-05, App C). Different noise for the two query types done. Probit and heteroscedastic not done |
| Learning the relevant variables (expert kernel plus weak all-variable kernel) | Not done. See 3.2 for the sparsity attempt |
| MR-LPF, multi-modal surrogate BO, GLISp | Not run. Related work frozen 2026-12-02 |
| Fixed, equal or random query allocation | Not done |
| Cost model; fixed simulator dataset | Fewer simulations (76/38/15) done (2026-12-05, `tab:sims`). Cost model not done |
| More simulated users, budgets of 10–200, 20–30 seeds, medians and failure rates | Not done |
| Sobol normalization leakage | Only a quick code search; not properly confirmed |
| "Best known optimum" wording | Not adopted yet |
| Human study | Not done. Listed as a limitation |

### Theory-version check of MOCHI-Joint (2026-12-05)
- **What:** MOCHI-Joint with the two structural changes the regret bound needs (`theory.tex`, MOCHI-J-T): (a) design
  comparisons keep the predicted outcomes they were asked with (`ours_jt_frozen*`); (b) additionally a fixed
  2048-point Sobol candidate set, nested plausible sets, incumbent recommendation (`ours_jt_nested*`). Five embedded
  problems at d=50, 10 seeds. Code `prefbo_runs/workcopies/v24_jt`, runs `prefbo_runs/v24_jt`, gate reproduced exactly.
- **Result:** (a) 0.47 / 3.56 vs 0.49 / 3.41 (p=0.85, 0.38): no measurable change. (b) 6.77 / 7.02; the best
  candidate in the fixed set already has regret 6.22, and the method ends 0.55 / 0.80 above it. With the list the
  nested set shrinks to one design in 48/50 runs after ~35 questions, so later design questions are self-comparisons.
- **Why not in the paper:** theory is kept out of the paper; reported only in `theory.tex`. Checked independently
  (`paper_work/jt_check/`).
