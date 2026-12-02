# Research Proposal: Preferential Bayesian Optimization with Partially Measurable Preferences

Nov 30, 2026 · @Bella

## Agent brief

You are a research assistant helping produce an ICML 2027 theory paper that introduces preferential Bayesian optimization (BO) with partially measurable preferences, evaluated on the BOCoDe engineering benchmark. This document is the full specification. Work from it and flag anything that conflicts with what you find.

Ground rules:

1. **Verify before you rely.** Facts here came from quick searches and tool summaries. Before citing a paper, open it and confirm the claim, venue and year. Items marked *(verify)* need checking.
2. **Never invent results, citations or numbers.** A missing fact becomes an open question.
3. **Novelty first.** Finish the week-1 novelty checks before proofs or code, and report any overlap.
4. **The human is simulated,** using hidden functions and the Bradley–Terry model, as in prior work. No real-person study is planned.
5. **Keep the minimum viable paper in view.** When time is short, cut toward it (see Timeline).
6. **Reproducibility.** Fix seeds, pin library versions (BOCoDe, BoTorch), and log every configuration and hidden function.

## Summary

We introduce a preferential BO framework in which some qualities a decision-maker cares about are measured by a simulator and others can only be judged, prove that the human effort it needs scales with the number of outcomes plus the complexity of the unmeasured part rather than with the design dimension, and show it beats both existing frameworks.

| Item | Detail |
| --- | --- |
| Working title | Preferential Bayesian Optimization with Partially Measurable Preferences |
| Venue | ICML 2027, Rio de Janeiro, Jul 31 – Aug 6, 2027 |
| Abstract deadline | Jan 14, 2027 (AoE) |
| Full paper deadline | Jan 22, 2027 (AoE) |
| Paper type | Theory first, with supporting experiments |
| Testbed | BOCoDe multi-objective and constrained engineering problems |

**Pitch.** An engineer's preference for a design depends on measured qualities (weight, stiffness, cost, computed by a simulator) and unmeasured ones (manufacturability, ease of assembly, maintainability). Existing preferential BO covers only the extremes. BOPE (Lin et al. 2022) assumes every relevant quality is measured. Standard preferential BO (Xu et al. 2024; Kayal et al. 2025) assumes none is. We propose a framework for the realistic middle.

**The framework in one line.** U(x) = g(h(x)) + a(x): h is measured by simulation, the trade-off g is learned from outcome comparisons, and the unmeasured part a is learned from design comparisons. BOPE is the case a = 0; standard preferential BO is the case with no simulator.

### Why combine, rather than use BOPE or standard PBO alone

| Approach | What goes wrong in the realistic case |
| --- | --- |
| BOPE alone | Efficient, but optimizes the wrong target: it never sees the unmeasured qualities, so it converges confidently to designs that may be unbuildable. More data does not fix a model that omits part of the utility. |
| Standard preferential BO alone | Targets the right utility, but ignores the simulator: it learns how every design variable affects every quality from human answers alone, so human questions grow with design dimension. |
| Both run separately, results added | Design comparisons reflect the measured and unmeasured parts together, so the two models double-count and disagree; and nothing decides which question type to ask next. |
| **Combined framework** | Models g and a jointly, interprets each answer accordingly, and chooses among simulating, asking a trade-off question or asking a design comparison. It behaves like BOPE when a ≈ 0 and like standard PBO when there is no simulator, so it is never much worse than either. |

**Contribution in one sentence.** A framework that generalizes BOPE and standard preferential BO, an algorithm that chooses among three query types, regret bounds showing human effort scales with outcome dimension plus the complexity of the unmeasured part, and a separation showing it beats both extremes.

### Engineering story

- **This is how design review works:** the simulator handles physics; the engineer judges trade-offs and the qualities no simulator captures.
- **Example:** a truss with 60 design variables; weight and stiffness are simulated; manufacturability depends mainly on a few variables (member sizes relative to standard stock). BOPE recommends an unbuildable design; standard PBO needs many questions to learn all 60 variables' effects; the combined method gets the right design with few questions.
- **Scope:** engineering is the motivation and the testbed. There is no real-engineer study in this submission.

## Background and related work

Two lines meet here: composite preference frameworks (all qualities measured, no regret theory) and the preferential-BO regret line (no qualities measured). A quick search found no regret analysis of either the composite setting or the partially measurable one.

### Composite preference frameworks (the a = 0 corner)

- **Multi-attribute BO with interactive preference learning** (Astudillo, Frazier; AISTATS 2020; [PMLR](http://proceedings.mlr.press/v108/astudillo20a/astudillo20a.pdf)): learns a utility over attribute vectors from pairwise judgments, with a multi-output GP for attributes. Predates BOPE; no regret analysis seen *(verify)*.
- **BOPE**, [Preference Exploration for Efficient BO with Multiple Outcomes](https://arxiv.org/abs/2203.11382) (Lin, Astudillo, Frazier, Bakshy; 2022, venue to verify): the decision-maker compares outcome vectors, possibly hypothetical ones. Theorems 1–2 give one-step optimality of its EUBO query and a bound on loss from noise; **no regret or convergence bounds**. Fixed schedule of preference and experimentation stages. Describe its theory accurately: one-step guarantees, not "no theory."
- **BOPE with monotonic neural network ensembles** ([arXiv 2501.18792](https://arxiv.org/abs/2501.18792); Wang, Branke, Poloczek): practical improvements *(verify)*.

### Preferential-BO regret line (the no-simulator corner)

| Year | Paper | Contribution | Relation to us |
| --- | --- | --- | --- |
| 2026 | A Finite Time Analysis of Thompson Sampling for BO with Preferential Feedback (Lazzaro, Buffelli, Shiu, Vakili; AISTATS 2026; [arXiv](https://arxiv.org/abs/2604.25025)) | Thompson sampling with preference feedback | Non-composite |
| 2025 | [BO from Human Feedback: Near-Optimal Regret Bounds](https://icml.cc/virtual/2025/poster/43611) (Kayal, Vakili, Toni, Shiu, Bernacchia; ICML) | Near-optimal regret (MR-LPF) under Bradley–Terry–Luce feedback | **Main template**; our m = 0 special case should recover it |
| 2024 | [Principled Preferential BO](https://proceedings.mlr.press/v235/xu24y.html) (Xu, Wang, Jiang, Svetozarevic, Jones; ICML oral) | First regret bound (POP-BO), likelihood-ratio confidence sets | Second template |
| 2023 | Towards Practical PBO with Skew GPs (Takeno, Nomura, Karasuyama; ICML) | Better inference | Practical |
| 2017 | [Preferential Bayesian Optimization](https://proceedings.mlr.press/v70/gonzalez17a.html) (González, Dai, Damianou, Lawrence; ICML) | The framework | — |

Also read: **On the Complexity of Preference-Based Bandits** (Ben Yahmed et al.; [arXiv 2609.39351](https://arxiv.org/pdf/2609.39351v1), 2026), a theory paper building on Kayal; possible lower-bound techniques for our separation result.

### Unmeasured qualities judged by experts (closest to our new part)

- **BOAP**, Enhanced Bayesian Optimization via Preferential Modeling of Abstract Properties ([arXiv 2402.17343](https://arxiv.org/pdf/2402.17343)): expert pairwise preferences about unmeasured, abstract properties of designs are used to improve the surrogate. **From the excerpt, the objective itself is measured** and preferences assist it. In our framework, preferences define the objective. **Must read in full in week 1** and state the difference precisely.
- **Principled Bayesian Optimisation in Collaboration with Human Experts** (Xu, Adachi, Jones, Osborne; NeurIPS 2024; [arXiv](https://arxiv.org/abs/2410.10452)): experts give accept/reject advice on proposed query points. Human-in-the-loop BO, different feedback model.

### Composite and grey-box BO theory (proof ingredients)

- **Bayesian Optimization of Expensive Nested Grey-Box Functions** (Xu, Jiang, Svetozarevic, Jones; [arXiv 2306.05150](https://arxiv.org/abs/2306.05150)): optimism-based regret comparable to black-box BO up to Lipschitz constants; handles constraints. Same group as Principled Preferential BO. **Primary template for propagating outcome-model error.**
- **Model-based Causal BO** (Sussex, Makarova, Krause; ICLR 2023; [arXiv](https://arxiv.org/abs/2211.10257)): first non-asymptotic regret bounds for causal BO over networks of GPs.
- **Regret Bounds for Noise-Free Cascaded Kernelized Bandits** ([arXiv 2211.05430](https://arxiv.org/abs/2211.05430)): regret for composite and network-structured kernel bandits.
- **On Kernelized Multi-armed Bandits** (Chowdhury, Gopalan; ICML 2017): RKHS confidence bounds.
- **Bayesian Optimization of Composite Functions** (Astudillo, Frazier; ICML 2019) and **Bayesian Optimization of Function Networks** (Astudillo, Frazier; NeurIPS 2021 *(verify)*): composite structure with scalar feedback.
- **Fusing Reward and Dueling Feedback in Stochastic Bandits** (Wang et al.; ICML 2025; [PMLR](https://proceedings.mlr.press/v267/wang25eh.html)): scalar plus comparison feedback, finite arms.

### Testbed

**BOCoDe** ([arXiv 2608.15073](https://arxiv.org/pdf/2608.15073); Yu, Hatterer, Narayanan, Picard, Ahmed; Aug 2026, under review; [PyPI](https://pypi.org/project/bocode/)): 307 problems, 159 engineering; about 36 engineering problems multi-objective and about 56 constrained; BoTorch/Ax interface; no preference-based methods. Argues BO evaluation leans too heavily on low-dimensional toy functions, which applies to the preferential-BO papers above.

## Problem setting and formal model

The utility is U(x) = g(h(x)) + a(x), observed through three query types with different costs; the goal is to find a near-maximizer of U at low total cost. Follow Kayal et al. 2025's notation and regret definitions unless a change is needed, and state every change.

### Objects

- Design space X ⊂ R^d, compact; d may be large.
- Measured outcomes h = (h\_1, …, h\_m): X → R^m, m small; each h\_j in an RKHS with kernel k\_x, norm ≤ B\_h.
- Trade-off utility g: Y → R on a compact outcome region Y ⊂ R^m, in an RKHS with kernel k\_y, norm ≤ B\_g, and L-Lipschitz.
- Unmeasured part a: X → R in an RKHS with kernel k\_a, norm ≤ B\_a. Its complexity is measured by the information gain of k\_a, which is small when a depends on few design variables (effective dimension d\_a ≪ d) or is very smooth.
- Total utility and optimum:

```latex
U(x) = g\big(h(x)\big) + a(x), \qquad x^\star = \arg\max_{x \in \mathcal{X}} U(x)
```

### Three query types

| Query | What is asked | Observation | Cost |
| --- | --- | --- | --- |
| Simulation | Evaluate design x | z = h(x) + ε, ε sub-Gaussian | c\_S |
| Outcome comparison | "Which outcome profile do you prefer, y or y′, other things equal?" (y, y′ may be predicted, not yet simulated) | Bradley–Terry on g(y) − g(y′) | c\_O |
| Design comparison | "Which design is better overall, x or x′?" | Bradley–Terry on U(x) − U(x′) | c\_D |

Comparison likelihoods:

```latex
\Pr(y \succ y') = \sigma\big(g(y) - g(y')\big), \qquad \Pr(x \succ x') = \sigma\big(U(x) - U(x')\big)
```

In this paper a (simulated) human answers both comparison types, so c\_O and c\_D are both human costs; keep them as separate parameters because design comparisons are typically harder for a person.

### Performance measures

- **Simple regret:** r = U(x\*) − U(x̂) for the recommendation x̂.
- **Sample complexity:** counts (N\_S, N\_O, N\_D) needed for r ≤ ε with probability ≥ 1 − δ.
- **Total cost:** c\_S N\_S + c\_O N\_O + c\_D N\_D; **human effort:** N\_O + N\_D.
- Optionally cumulative regret, matching Kayal et al.

### Identifiability

Comparisons determine utilities only up to additive constants, which is harmless for optimization. A design comparison reveals g(h(x)) − g(h(x′)) + a(x) − a(x′), mixing both parts. Outcome comparisons pin down g, the simulator pins down h, and the remainder identifies differences of a. Without outcome comparisons, g and a cannot be separated in general. State this as a proposition and use it to motivate the three-action algorithm.

### Special cases (consistency checks)

- **a = 0:** the composite (BOPE) setting; design comparisons become unnecessary.
- **m = 0, no simulator:** U = a, standard preferential BO (Xu/Kayal); only design comparisons remain.

### Assumptions to state explicitly

1. h, g and a lie in known RKHSs with known norm bounds (standard in this line).
2. g is Lipschitz on Y with a known constant.
3. Additivity: U = g(h) + a. Justify as a first-order model; a general U = G(h(x), a(x)) is future work.
4. **Ceteris paribus outcome judgments:** when comparing outcome profiles, the human judges the measured trade-off with unmeasured qualities held equal. Discuss how this is posed in practice.
5. Simulation noise is sub-Gaussian; comparison labels follow Bradley–Terry and are conditionally independent.
6. Optional: constraints are additional measured outcomes c(x) ≤ 0.

### Why the human is modeled as an unbiased Bradley–Terry labeler

Standard in this line (González 2017, Xu 2024, Kayal 2025, BOPE). If a reviewer questions it: (1) the human cannot be biased by definition, since U is defined as what the human prefers; (2) the human is not noise-free, since Bradley–Terry includes more errors on close calls; (3) the real assumption is the noise shape (logistic link, independent labels, fixed preferences). Add a robustness experiment with ties and extra flip noise.

## Contributions and theorem targets

The main result bounds regret by three terms, one per query type, so the design dimension d enters only through cheap simulations; the two-sided separation is what makes the framework necessary rather than merely general. Shapes below are targets, not proven statements.

| # | Result | Target statement (informal) | Difficulty | Est. time |
| --- | --- | --- | --- | --- |
| P1 | Identifiability | Without outcome comparisons, g and a are not separable in general; with them (plus simulations), differences of a are identified | Low | Days |
| T1 (main) | Three-term regret bound | Simple regret ≤ simulation term (information gain of k\_x over X, scaled by L) + outcome-comparison term (information gain of k\_y over m-dim Y) + design-comparison term (information gain of k\_a) | High | 2–3 weeks |
| C1 | Human effort | Human comparisons N\_O + N\_D needed for ε-accuracy depend on m and on a's complexity (e.g., d\_a), not on d | Follows from T1 | Inside T1 |
| T2a | Separation from BOPE | When a ≠ 0, any method using only simulations and outcome comparisons has a regret floor equal to the a-induced gap; ours does not | Low–medium (construction) | Days |
| T2b | Separation from standard PBO | A family where design-only preferential BO needs comparisons growing with d while ours needs a number fixed in d (given fixed m, d\_a) | Medium; explicit bound comparison is easy, a true lower bound is harder | 1–2 weeks |
| T3 | Recovery | T1 reduces to the composite bound when a = 0 and to a Kayal-type bound when m = 0 | Low | Inside T1 |
| A1 | Two-phase guarantee (fallback) | Phase-wise bounds for the simpler algorithm below | Medium | 1 week |

Illustrative target shape for T1 (to be derived, not assumed):

```latex
r \;\lesssim\; L\,\beta_h\sqrt{\frac{m\,\gamma^{x}_{N_S}}{N_S}} \;+\; \beta_g\sqrt{\frac{\gamma^{y}_{N_O}}{N_O}} \;+\; \beta_a\sqrt{\frac{\gamma^{a}_{N_D}}{N_D}}
```

γ^x depends on d (cheap simulations pay for it); γ^y depends only on m; γ^a depends on the complexity of a (small when d\_a ≪ d). Exact powers and constants will differ; the preference terms may carry a factor from the link function's curvature, as in Kayal et al.

### Proof strategy

1. **Outcomes.** Per-output RKHS confidence bounds for h (Chowdhury and Gopalan 2017).
2. **Trade-off g.** Preference confidence set from outcome comparisons over Y (adapt Kayal et al. or Xu et al. 2024).
3. **Propagate.** Uncertainty in g(h(x)) is at most L times the outcome box width plus g's own width (template: Xu et al.'s nested grey-box analysis; MCBO).
4. **Unmeasured part a (the crux).** A design comparison observes U(x) − U(x′) = \[g(h(x)) − g(h(x′))\] + \[a(x) − a(x′)\]. Treat the bracketed g∘h term as a known offset with a confidence band from steps 1–3, and build a confidence set for a from design comparisons with a misspecification term equal to that band. Techniques for misspecified kernel bandits are the template *(find and verify)*.
5. **Optimism and summation.** Choose designs and queries optimistically; bound regret by the sum of the three widths; sum each over its own query rounds to get the three information-gain terms.
6. **Separations.** T2a: two instances identical in h and g but with different a; no method without design comparisons can distinguish them. T2b: start from the explicit comparison with Kayal's bound under a design-space kernel; attempt a lower-bound construction if time allows (see Ben Yahmed et al. 2026).

### Fallback ladder for the theory

1. If the crux (step 4) does not close adaptively: the **two-phase algorithm** (learn h and g first, then a), where the offset band is fixed when a is learned.
2. If the general framework does not close by the Dec 20 fallback call: the **a = 0 case** (composite preferential BO) as the whole paper: the d-independence result and the separation from standard PBO.

## Algorithms

The main algorithm picks, each round, whichever of the three queries most reduces uncertainty about the best design per unit cost; a two-phase version with an easier proof is the fallback. Both keep three models: GPs for h, a preference model for g, and a preference model for a.

### Main: three-action optimistic method (working name: PM-PBO)

Each round:

1. **Candidates.** Compute an optimistic score for each design: upper bound of g over the plausible outcome box of x, plus the upper bound of a(x). Take x\_t = the optimistic maximizer and x̂\_t = the current pessimistic best.
2. **Measure the three uncertainties** at the candidates:
   1. outcome uncertainty: L times the width of h's confidence box at x\_t;
   2. trade-off uncertainty: width of g's confidence band over the predicted outcomes of x\_t and x̂\_t;
   3. unmeasured-part uncertainty: width of a's confidence band at x\_t and x̂\_t.
3. **Choose the action** with the largest uncertainty per unit cost:
   1. **simulate** x\_t (cost c\_S);
   2. **outcome comparison** between predicted outcome vectors of x\_t and x̂\_t (cost c\_O);
   3. **design comparison** between x\_t and x̂\_t (cost c\_D).
4. **Update** the corresponding model.
5. **Recommend** x̂ = the design with the highest pessimistic utility.

Notes:

- The analysis may first fix the action schedule and count each query type separately, then add the cost-weighted choice as a corollary or heuristic.
- Outcome comparisons may use predicted (unsimulated) outcome vectors, as in BOPE.
- Practical variant: tuned confidence widths; EUBO-style pair selection for both comparison types.

### Fallback: two-phase method (A1)

1. **Phase 1, outcomes and trade-off.** Interleave simulations and outcome comparisons (BOPE-style, with optimistic selection) until h and g are accurate on the plausible-optimal region.
2. **Phase 2, unmeasured part.** Run a Kayal-style preferential algorithm on design comparisons, treating the learned g(h(x)) as a fixed offset with a known error band.
3. **Recommend** the maximizer of the learned g(h(x)) + a(x).

To derive: phase lengths as functions of the information gains and ε; total error ≤ L times outcome error + trade-off error + unmeasured-part error.

### Implementation notes

- Build on BoTorch: multi-output GPs for h; PairwiseGP and EUBO/qEUBO for g; a pairwise model for a with the g(h(x)) offset (custom likelihood or an additive pairwise GP) *(verify current APIs)*.
- Connect BOCoDe problems through its BoTorch interface; pin versions.
- Report the theoretical (known-constant widths) and practical variants.

## Experimental plan

Everything is simulated, as in prior work, so every experiment has exact ground truth; the two headline results are that human effort stays flat as design dimension grows and that our method wins or ties across the whole range between BOPE's and standard PBO's home turf.

### Constructing the problems from BOCoDe

- **Problems:** 15–20 BOCoDe multi-objective and constrained engineering problems. Candidates: the RE/CRE suite (e.g., RE21, RE33, RE37, CRE21, RE61, RE91), MODAct, car side impact. Confirm with `bocode.list_problems(num_objectives=2, ...)`; pin the version.
- **Measured outcomes h:** the problem's outputs visible to the algorithm (normalized to \[0, 1\]).
- **Hidden trade-off g:** 2–3 per problem: weighted Chebyshev, target-then-minimize (meet thresholds, then minimize cost), and a priority-ordered smooth utility.
- **Hidden unmeasured part a(x)**, two kinds:
  1. **A held-back real objective:** one BOCoDe output hidden from the algorithm and revealed only through design comparisons.
  2. **Manufacturability proxies** computed from design parameters on geometric problems (trusses, welded beam, pressure vessel, spring): closeness of dimensions to standard sizes, a penalty on very small features, and tolerance sensitivity (change in outcomes under small parameter perturbations, computed with the simulator). Document each formula.
- **Weight of a:** scale a relative to g(h) with a parameter λ ∈ {0, 0.25, 0.5, 1, 2}; λ = 0 is the BOPE setting.
- **Simulated human:** Bradley–Terry on g (outcome comparisons) and on U (design comparisons), noise scale set so error rates on near-optimal pairs are moderate. Robustness variant: ties and extra flip noise.

### E1. Dimension sweep (headline 1)

Fix m and the variables a depends on (d\_a); increase d by moving to higher-dimensional problems (MODAct) and by padding with inactive variables (d = original, 10, 20, 50, 100). Plot human comparisons needed to reach a target regret. Expected: flat for ours; growing for standard PBO; BOPE flat but stuck at a regret floor when λ > 0.

### E2. Where each method wins (headline 2)

Grid over λ (how much a matters) and d. In each cell, report which method reaches the target with least human effort, or which reaches the lowest regret under a budget. Expected: BOPE wins only near λ = 0, standard PBO only at small d, ours wins or ties everywhere.

### E3. Complexity of a

Vary d\_a (number of variables a depends on) at fixed d. Expected: design comparisons needed grow with d\_a, not d, matching the third term of T1.

### E4. Cost sweep

Vary c\_D / c\_O and c\_O / c\_S over wide ranges; plot total cost to target. Shows how the algorithm reallocates between query types.

### E5. Synthetic checks of theory

GP-sampled h, g and a with controlled kernels and dimensions; compare observed scaling of N\_S, N\_O and N\_D with T1.

### E6. Constraints (optional)

On constrained problems, report constraint violations of recommended designs if the constraints extension is done.

### Baselines

- **BOPE** with EUBO (BoTorch): ignores a
- **Standard PBO on whole designs:** POP-BO (Xu 2024), MR-LPF (Kayal 2025), qEUBO
- **BOPE + PBO run separately**, summing the two learned utilities (shows why joint modeling matters)
- **Multi-objective BO with fixed weights** (e.g., qNParEGO): no human at all
- **Oracle:** BO on the true U
- **Ours:** main and two-phase, theoretical and practical widths

### Metrics

- Simple regret under the true U, against human comparisons, against simulations, and against total cost
- Human comparisons to reach a target regret
- Split of queries across the three types
- Constraint violations (constrained problems)

### Key figures

1. Human comparisons to target against d (E1).
2. Win map over λ and d (E2).
3. Design comparisons against d\_a (E3).
4. Regret against total cost on 4–6 representative problems.

### Protocol

At least 20 seeds per configuration; mean and standard error; release code, hidden functions, proxy formulas and configurations.

## Implementation and compute plan

Setup and scoring are mostly simple because every hidden function is known; the two real costs are building the model for the unmeasured part a(x) and the compute time of preference GPs, so the plan runs one problem end to end first and scales only after measuring runtime.

### Effort by component

| Component | What it involves | Difficulty | Est. effort |
| --- | --- | --- | --- |
| BOCoDe problems | pip install, pin version, wrap selected problems | Easy | 1 day |
| Hidden trade-offs g | 2–3 formulas per problem over normalized outcomes | Easy | 1 day |
| Held-back objective as a(x) | Hide one output from the algorithm | Easy | Hours |
| Simulated human | Compute hidden utility for both options, draw a Bradley–Terry label; robustness variant with ties and flips | Easy | Hours |
| Padding with inactive dimensions | Append unused variables; optimum unchanged | Easy | Hours |
| Scoring | Exact simple regret from known U; find the optimum once per problem by direct multistart optimization of U | Easy | 1 day |
| BOPE, qEUBO, fixed-weight MOBO baselines | Already in BoTorch | Easy | 1–2 days to wire up |
| Manufacturability proxies | Read source papers for 4–6 geometric problems; write standard-size, minimum-feature and tolerance-sensitivity formulas | Moderate | A few hours per problem |
| "BOPE + PBO run separately" baseline | Combine two existing methods, sum learned utilities | Moderate | 1–2 days |
| POP-BO and MR-LPF | Use public code if available; otherwise reimplement | Moderate | 2–5 days each if missing |
| **Model for a(x)** | Design comparisons depend on g(h(x)) + a(x); BoTorch's PairwiseGP has no built-in offset. Options: custom likelihood with the g(h(x)) estimate as a fixed offset, or a pairwise GP over designs whose mean is that estimate | **Hardest** | Part of the 1–2 week algorithm build |
| **Main three-action algorithm** | Three models, optimistic scores, cost-weighted action choice; theoretical and tuned-width variants | Moderate–hard | 1–2 weeks |

### Compute budget

Preference GPs use approximate (Laplace) inference whose cost grows roughly cubically with the number of comparisons, and each run fits up to three models. The full grid (15–20 problems × about 8 methods × 20 seeds, plus E2's 5 × 5 grid) means thousands of runs. Keep it manageable:

- Cap budgets per run: 100–200 human comparisons, 200–300 simulations.
- Use 10 seeds for grid experiments (E2, E4) and 20 seeds for headline figures (E1 and the main results table).
- Run E2 on 3–4 problems, not the whole suite.
- Parallelize across seeds and problems; use a GPU for model fitting where it helps.
- After the first end-to-end run, measure wall time per run and trim the grid to fit the available compute by the Jan 5 drop date.

### Build order

1. **Week 2:** one problem end to end: hidden g and a, simulated human, scoring, BOPE, qEUBO, and the two-phase version of our method. Resolves the a(x) modeling question early.
2. **Week 3:** main three-action algorithm on 3 problems; first E1 dimension sweep; measure runtime and set the final grid.
3. **Weeks 4–5:** scale to the problem suite; E2 win map; remaining baselines (POP-BO, MR-LPF, separately-run combination); manufacturability proxies.
4. **Weeks 5–6:** E3 (complexity of a), E4 (cost sweep), E5 (synthetic checks), robustness variant; figures.

### Done criteria for experiments

- Every method runs on every selected problem with fixed seeds and logged configurations.
- Regret is computed against the precomputed optimum of U for each problem and hidden-function choice.
- Headline figures (E1, E2) are reproducible from a single script.

## Figures and presentation plan

Every exhibit in the paper is modeled on a specific figure, table or algorithm box from BOPE, Kayal et al. 2025 or Xu et al. 2024; before building each one, open the source paper, look at the original as rendered, and match its layout and conventions.

### Required: look at the originals before building

1. Download the PDFs: [BOPE](https://arxiv.org/pdf/2203.11382), [Kayal et al. 2025](https://arxiv.org/pdf/2505.23673), [Xu et al. 2024](https://arxiv.org/pdf/2402.05367).
2. Render the pages that hold each reference figure to images (e.g., `pdftoppm -r 150 -png`) and view them. Do not rely on captions or text descriptions alone.
3. For each reference, write 3–5 lines of notes before building: panel layout, axis labels and scales, legend placement, error-bar style, line styles, colors, caption structure.
4. After building each exhibit, render it, view it side by side with the reference, and revise until layout and conventions match. Keep the reference images and notes in the repo (`figures/references/`).

### Exhibits and their references

| # | Exhibit | Reference to view and mimic | What to copy | What we change |
| --- | --- | --- | --- | --- |
| Fig. 1 | Concept figure, two panels | BOPE Figure 1 (outcome-space heatmap of utility, achievable-outcome boundary, queried pairs) | Heatmap of utility over a 2D outcome space, achievable frontier, markers for queried pairs | Add a second panel: design space with a(x) as heatmap and queried design pairs |
| Table 1 | Settings and bounds vs. prior work | Kayal et al. Table 1 (regret bounds of Pásztor et al., Xu et al., theirs) | Compact rows per work, bound per row | Add columns: what is measured, feedback types, dependence on d, human effort; rows for standard PBO, BOPE (no regret bound), ours |
| Alg. 1 | Three-action algorithm | Kayal et al. Algorithm 1 (MR-LPF) and Xu et al. Algorithm 1 (POP-BO) | Require line for inputs, initialization, single main loop, short numbered steps | Add an explicit Output line; mark the three actions clearly |
| Theorem block | Main theorem and corollaries | Kayal et al. Section 4 (theorem, simple-regret corollary, sample complexity per kernel) | Theorem, then corollaries specialized to linear, SE and Matérn kernels, then remarks comparing with prior bounds | Three terms instead of one; remark recovering the special cases |
| Fig. 2 | Human comparisons vs. design dimension d (headline) | Xu et al. Figure 3 (12-dimensional experiment, log-scale regret with a reference curve) | Log scale where appropriate; overlaid reference curve | Overlay the theory's predicted scaling; one line per method |
| Fig. 3 | Win map over a's weight and d | New (no reference) | — | Heatmap colored by best method; annotate cells with margin |
| Fig. 4 | Regret vs. total cost, main problems | BOPE Figure 3 (oracle "True Utility" line, ±2 SE) and Xu et al. Figure 2 (two panels: cumulative regret and reported-solution suboptimality) | Oracle upper-bound line; ±2 SE shading; two-panel layout | x-axis = total cost (and, in a variant, human comparisons) |
| Table 2 | Final regret across BOCoDe problems | Xu et al. Table 2 (final suboptimality, mean ± sd per test function and method) | One row per problem, one column per method, best in bold | Add a column for the problem's d and m |
| App. A | a-confidence-band illustration | Xu et al. Figure 1 (MLE, confidence range and ground truth; range shrinks with data) | Estimate, band, truth, shrinking over panels | Show the extra band inherited from g(h(x)) uncertainty |
| App. B | Ablation of action schedules | BOPE Figure 4 (single vs. multiple PE stages, mean ±2 SE) | Point-and-error-bar comparison per method | Adaptive vs. two-phase vs. fixed schedule |
| App. C | Robustness to human noise | BOPE Figure 9 (results under probit noise) | Same layout as main results | Ties and extra flip noise |
| App. D | Computation time | Xu et al. Table 1 (time normalized to one baseline) | Single normalized-time row per method | Include all three model fits |
| App. E | Test problems and hidden functions | BOPE Appendix E (outcome functions; utility functions such as piecewise linear, linear, Kumaraswamy product, L1 distance, exponential-sigmoid) | List each function with its formula | Add a(x) definitions and manufacturability proxy formulas |
| App. F | Synthetic test functions | Kayal et al. Figure 3 (plots of utility, preference function and preference probability per kernel) | Grid of function plots per kernel | Plot h, g and a for the synthetic checks |
| Extra | Query allocation over time | New | — | Stacked bars: simulations, outcome comparisons, design comparisons per budget interval |

### Main simulation-results figures: follow BOPE's style

The author's preferred model for results plots is BOPE's simulation figures. View BOPE Figures 2, 3 and 6 (main text and supplement) and reproduce their look for our main results:

- **Grid of small panels, one per test problem** (BOPE shows four main problems in a row, all problems in the supplement). Ours: 4 representative BOCoDe problems in the main text, the full suite in the appendix.
- **y-axis: true utility of the recommended design** (BOPE plots the true utility of the design chosen by maximum posterior mean); x-axis: number of comparisons, or budget/stage. Ours: true U of the recommendation against human comparisons, with a second version against total cost.
- **Oracle line:** BOPE's "True Utility" curve from BO with the known utility, drawn as an upper bound in black or grey.
- **Proposed methods in strong colors, baselines muted,** one shared legend for the whole grid.
- **Mean with ±2 standard-error bars** at regular checkpoints (BOPE records every 5 comparisons).
- **Supplement figure repeating the grid** for every problem and for the robustness setting, as BOPE does with Figures 6 and 9.

This grid becomes Fig. 4 above, and its appendix version shows the same grid for every problem and for the robustness setting (App. C).

### Style specification (apply to every plot)

- **Error bars:** mean ± 2 standard errors as shaded bands (BOPE convention); state the number of seeds in every caption.
- **Oracle line:** BO on the true U, drawn as a solid black or grey line labeled "Oracle" in every regret plot.
- **Method colors and markers:** one fixed color per method across all figures; ours drawn first in the legend and in a distinct color; baselines in muted colors. Define once in a shared plotting module.
- **Axes:** label units and scales; use log scale for regret when it spans more than one order of magnitude; same y-range across panels of one figure.
- **Sizes:** build at final print size using the ICML 2027 template's column widths (single column and full width); fonts readable at that size, matching the paper's body text size *(check the template)*.
- **Captions:** first sentence states the finding, then setup details (problems, seeds, budget, error-bar definition).
- **Reproducibility:** one script per exhibit in `figures/`, reading logged results only; no manual edits to generated figures.

### Algorithm and theorem writing conventions

- Algorithm boxes: `algorithm` + `algorithmic` LaTeX packages; Require, initialization, numbered loop body, Output.
- Number assumptions, then state theorems with explicit constants in the appendix and order notation in the main text.
- Cross-check every bound between main text, appendix and Table 1 before submission. (Kayal et al.'s published main text and appendix give different Matérn sample complexities, an apparent typo; avoid the same mistake.)

## Timeline

The proof route is chosen by Dec 13 and the fallback call made by Dec 20; scope freezes on Jan 5, leaving about two and a half weeks to finish experiments and write.

| Work stream / checkpoint | Dates |
| --- | --- |
| Week-1 checks | Nov 30 – Dec 6 |
| Go / no-go | Dec 6 |
| Theory: P1 to T3 | Dec 7 – Dec 27 |
| Proof-route decision | Dec 13 |
| Fallback call | Dec 20 |
| Implementation | Dec 7 – Dec 20 |
| Experiments E1 to E5 | Dec 14 – Jan 3 |
| Scope drop date | Jan 5 |
| Ablations, cleanup | Jan 4 – Jan 10 |
| Writing | Jan 4 – Jan 22 |
| Abstract deadline | Jan 14 |
| Paper deadline | Jan 22 |

Jan 22 is the only fixed date; the others can slide within it. Abstract registration (Jan 14) needs the final title and a real abstract, not a placeholder.

### Minimum viable paper

1. The framework, the identifiability proposition P1 and the two-sided separation T2a.
2. The two-phase algorithm with its guarantee, giving the three-term bound in phase-wise form.
3. E1 (dimension sweep) and E2 (win map) on 6–8 BOCoDe problems, against BOPE, standard PBO and the separately-run combination.

### Cut order if behind (apply from the Jan 5 drop date)

1. Constraints extension and E6
2. Cost-aware action choice in the theorem (keep as a heuristic)
3. T2b as a true lower bound (keep the explicit bound comparison)
4. E4 cost sweep, reduced to one problem
5. Robustness variant of the simulated human
6. E2 problem set reduced to 6–8 problems

## Risks, fallbacks and limitations

The main risks are a closely related paper (BOAP or concurrent work) and the crux proof step not closing in time; both have planned responses, and the a = 0 composite paper is a complete fallback.

| Risk | Why it matters | Mitigation | When checked |
| --- | --- | --- | --- |
| BOAP overlaps more than expected | It also uses expert preferences about unmeasured properties | Read in full; if its objective is measured, state the difference (preferences assist vs. define the objective); if not, narrow the claim to regret theory and the three-action algorithm | Week 1 |
| Concurrent work | Xu/Jones and Vakili groups are active nearby; ICLR 2027 submissions are public | Search OpenReview ICLR 2027 and arXiv; no overlap found so far | Week 1, again in January |
| Crux step stalls | Learning a under an uncertain g(h) offset is the hardest part | Two-phase algorithm; then a = 0 fallback | Dec 13 route decision; Dec 20 fallback call |
| T2b lower bound too hard | True lower bound against standard PBO may not close | Explicit bound comparison plus E1 sweep as evidence | Week 4 |
| Identifiability questioned | Reviewers may ask how g and a are separated | State P1 explicitly; show the algorithm always asks some outcome comparisons | Writing |
| Additivity criticized | Real preferences may have interactions | First-order model; discuss general G(h, a) as future work; robustness check with a mild interaction term if time allows | Writing |
| Ceteris paribus outcome questions | Can a human judge trade-offs holding unmeasured qualities equal? | Explain how such questions are posed ("assume both are equally easy to make"); standard in multi-attribute elicitation | Writing |
| Theory method loses to heuristics | BOPE/EUBO-style heuristics may be strong empirically | Practical tuned-width variant; argue on scaling and correctness of target | Weeks 4–6 |
| Hidden functions look arbitrary | Results could depend on chosen g and a | Several of each per problem; release formulas | Week 3 |
| Padding looks artificial | Inactive dimensions may seem contrived | Also naturally higher-dimensional problems (MODAct) | Week 4 |
| Baseline code unavailable | Reimplementing POP-BO or MR-LPF costs time | Check code in week 1; contact authors | Week 1 |
| BOCoDe changes | Preprint under review | Pin the version | Week 1 |
| ICML 2027 policies | Submission quotas and reciprocal reviewing | Check all authors' eligibility before Jan 14 | Week 1 |
| Scope creep | Framework + theory + 6 experiment groups in 7 weeks | Freeze the minimum viable paper; hard drop date Jan 5 | Ongoing |

### Fallbacks

1. **Two-phase version** of the full framework, with its simpler guarantee.
2. **The a = 0 case:** composite preferential BO with design-independent human effort and the separation from standard PBO. A complete paper on its own.
3. **Kernelized fusion of scalar and comparison feedback**, extending Fusing Reward and Dueling Feedback (ICML 2025) from finite arms to kernel BO.

### Limitations to state in the paper

- The human is simulated; no study with real engineers.
- Additive utility; interactions between measured and unmeasured qualities are not modeled.
- Bradley–Terry noise shape for the human.
- Known RKHS norm bounds and Lipschitz constant, as in prior theory.
- BOCoDe problems are cheap formulas, so simulation costs are modeled by parameter, not measured.

### Future work

- Studies with real engineers.
- Non-additive utilities G(h(x), a(x)) and inner qualities observed only ordinally.

## Week-1 tasks, open questions and references

Week 1 decides go or no-go: the deciding items are a full read of BOAP and a concurrent-work search; if either shows substantial overlap, narrow to the a = 0 composite paper that week.

### Week-1 tasks for the agent

- [ ] Read **BOAP** (arXiv 2402.17343) in full. Report: is the objective measured or preference-defined? Does it have regret bounds? How are abstract properties modeled? Write a one-paragraph difference statement.
- [ ] Concurrent-work search: arXiv and OpenReview (ICLR 2027 submissions) for "preference exploration" + "regret"; "composite" or "grey-box" + "preferential"; "unmeasured" or "abstract properties" + "preferential Bayesian optimization"; recent work by Xu, Jones, Vakili, Lin, Astudillo, Bakshy, Frazier.
- [ ] Read Kayal et al. 2025 and Xu et al.'s nested grey-box paper line by line; write a 1-page summary of each confidence-set construction and regret definition.
- [ ] Find 1–2 references on misspecified kernel bandits for step 4 of the proof.
- [ ] Read Astudillo and Frazier 2020 and BOPE Theorems 1–2; note exactly what each proves.
- [ ] Check public code for POP-BO and MR-LPF; check BoTorch's BOPE, PairwiseGP and EUBO APIs.
- [ ] Install BOCoDe and BoTorch; pin versions; list candidate problems with d, m, constraints and whether their geometry supports manufacturability proxies.
- [ ] Draft the formal setting and the identifiability proposition P1.
- [ ] Confirm ICML 2027 dates, submission quotas and reciprocal-reviewing eligibility for all authors.

### Go / no-go (end of week 1)

- **Go:** BOAP's objective is measured (or it lacks regret theory), and no concurrent paper analyzes partially measurable preferential BO.
- **Narrow:** a paper covers the partially measurable setting empirically; lead with the regret theory, separation and three-action algorithm.
- **Switch to fallback:** a paper already proves comparable bounds; move to the a = 0 composite paper, or to kernelized reward-plus-dueling fusion.

### Open questions

- Can the adaptive algorithm be analyzed directly, or is the two-phase structure needed for step 4?
- How should the ceteris paribus outcome question be formalized and justified?
- What is the cleanest construction for T2b?
- Which manufacturability proxies are both defensible and smooth enough for the RKHS assumption?
- Should cost-aware action choice be in the theorem or only in the algorithm?

### References (verify each before citing)

- Lin, Astudillo, Frazier, Bakshy. Preference Exploration for Efficient Bayesian Optimization with Multiple Outcomes (BOPE). 2022. [arXiv](https://arxiv.org/abs/2203.11382)
- Astudillo, Frazier. Multi-attribute Bayesian Optimization with Interactive Preference Learning. AISTATS 2020. [PMLR](http://proceedings.mlr.press/v108/astudillo20a/astudillo20a.pdf)
- Wang, Branke, Poloczek. BO with Preference Exploration using a Monotonic Neural Network Ensemble. [arXiv](https://arxiv.org/abs/2501.18792)
- Enhanced Bayesian Optimization via Preferential Modeling of Abstract Properties (BOAP). [arXiv](https://arxiv.org/pdf/2402.17343) *(verify authors and venue)*
- González, Dai, Damianou, Lawrence. Preferential Bayesian Optimization. ICML 2017. [PMLR](https://proceedings.mlr.press/v70/gonzalez17a.html)
- Takeno, Nomura, Karasuyama. Towards Practical Preferential BO with Skew Gaussian Processes. ICML 2023.
- Xu, Wang, Jiang, Svetozarevic, Jones. Principled Preferential Bayesian Optimization. ICML 2024. [PMLR](https://proceedings.mlr.press/v235/xu24y.html)
- Kayal, Vakili, Toni, Shiu, Bernacchia. Bayesian Optimization from Human Feedback: Near-Optimal Regret Bounds. ICML 2025. [OpenReview](https://openreview.net/forum?id=wgRGArdaKo) · [arXiv](https://arxiv.org/abs/2505.23673)
- Lazzaro, Buffelli, Shiu, Vakili. A Finite Time Analysis of Thompson Sampling for BO with Preferential Feedback. AISTATS 2026. [arXiv](https://arxiv.org/abs/2604.25025)
- Ben Yahmed et al. On the Complexity of Preference-Based Bandits. arXiv 2026. [arXiv](https://arxiv.org/pdf/2609.39351v1)
- Xu, Jiang, Svetozarevic, Jones. Bayesian Optimization of Expensive Nested Grey-Box Functions. [arXiv](https://arxiv.org/abs/2306.05150)
- Xu, Adachi, Jones, Osborne. Principled Bayesian Optimisation in Collaboration with Human Experts. NeurIPS 2024. [arXiv](https://arxiv.org/abs/2410.10452)
- Sussex, Makarova, Krause. Model-based Causal Bayesian Optimization. ICLR 2023. [arXiv](https://arxiv.org/abs/2211.10257)
- Regret Bounds for Noise-Free Cascaded Kernelized Bandits. [arXiv](https://arxiv.org/abs/2211.05430) *(verify authors and venue)*
- Chowdhury, Gopalan. On Kernelized Multi-armed Bandits. ICML 2017. [PMLR](http://proceedings.mlr.press/v70/chowdhury17a/chowdhury17a.pdf)
- Astudillo, Frazier. Bayesian Optimization of Composite Functions. ICML 2019.
- Astudillo, Frazier. Bayesian Optimization of Function Networks. [arXiv](https://arxiv.org/abs/2112.15311)
- Wang et al. Fusing Reward and Dueling Feedback in Stochastic Bandits. ICML 2025. [PMLR](https://proceedings.mlr.press/v267/wang25eh.html)
- Yu, Hatterer, Narayanan, Picard, Ahmed. BOCoDe: Engineering-Centered Benchmarking for Bayesian Optimization. arXiv 2026. [arXiv](https://arxiv.org/pdf/2608.15073) · [PyPI](https://pypi.org/project/bocode/)
- ICML 2027 dates: [mldeadlines](https://mldeadlines.com/conference/icml-2027/) · [submission quotas](https://icml.cc/Conferences/2027/ReciprocalReviewingAndSubmissionQuotas)
