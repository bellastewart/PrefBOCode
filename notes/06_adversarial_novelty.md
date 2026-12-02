# 06 — Adversarial review of the week-1 novelty check

Date: 2026-11-30. Target: `notes/01_novelty_check.md`. Method: every claim below was re-checked from primary sources opened in this session (arXiv PDFs with text extracted and read; venue pages and their JSON listings; icml.cc pages). Nothing here is taken from the prior report's summaries.

## 0. Verdicts

| Claim | Verdict | One-line reason |
| --- | --- | --- |
| C1. BOAP optimizes a measured objective, preferences only assist the surrogate, no theorem | **CONFIRMED** | Full read of arXiv v1. Section 4 has two definitions and no theorem, lemma or proof |
| C2. Cercola et al. and Theiner et al.: no outcome comparisons, no regret theory, "medium" overlap | **PARTLY REFUTED** | "No outcome comparisons, no theory" holds. "Medium" understates the modeling overlap, and one factual statement about Cercola is wrong (section 2) |
| C3. Pragmatic Curiosity and EA-BO: no regret theorem, no mixed measured/unmeasured utility | **CONFIRMED** | Both read in full. Only a mutual-information lemma (PraC) and a posterior-mean identity (EA-BO) |
| C4. No regret or sample-complexity analysis for (a) partially measurable or (b) composite a = 0 setting | (a) **CONFIRMED** within coverage; (b) **REFUTED as worded** | arXiv 2603.28410 has a conditional simple-regret theorem for the a = 0 setting; no end-to-end bound found (section 4) |
| C5. Six bibliographic corrections | **CONFIRMED** (all six) | Each checked on the venue's own page or listing |
| C6. ICML 2027 logistics | **CONFIRMED** | icml.cc Dates, Call for Papers, quota page and Author Instructions opened directly |

## 1. C1 — BOAP (arXiv 2402.17343)

**Read depth: full.** arXiv v1 PDF, 19 pages, main text and appendix A.1–A.5 read end to end. The Springer version (ECML PKDD 2024 Research Track, DOI 10.1007/978-3-031-70365-2_14, confirmed via Crossref and the Springer landing page) is paywalled; I could not compare it with v1. Its abstract is the same and still says only "We discuss the convergence behavior".

Evidence seen:
- Section 3, eq. (1): x* in argmax f(x), "f : X → R is a noisy and expensive objective function", and "The objective here is same as that of standard BO". Algorithm 1 line 12: "evaluate f at x_t to obtain y_t = f(x_t) + η_t" every iteration.
- Section 3.2: rank-GP posterior means are appended to the input, x~ = [x, μ_ω1(x), …, μ_ωm(x)], and "we observe the h(x~) via f(x)". Preferences are per abstract property, not on overall design quality.
- Section 4 is titled "Convergence Remarks". It contains Definition 1 (ε-independence) and Definition 2 (eluder dimension), both quoted from Russo and Van Roy, and no theorem, lemma, proposition or proof. The key step is introduced with "we postulate"; the min-eluder-dimension rate is stated "Under the reasonable assumptions". The appendix has no proofs either (A.1 kernels, A.2 BO background, A.3 flowchart and likelihood derivatives, A.4 experiments, A.5 limitations).
- Section 5: preferential BO baselines are excluded "because the preferences are provided directly on the objective function, as opposed to abstract properties that are not measured directly."
- No query-selection rule and no cost for preferences: Algorithm 1 line 13 just "update expert preferences … with respect to x_t".

Nothing found that contradicts the prior report's section 1. Its difference statement is usable as written.

One nuance worth adding to the paper's related work: in both real-data experiments the "abstract properties" are quantities that were measured in the source datasets (tortuosity, output porosity, anode thickness, active mass) and are hidden only to simulate the expert. The prior report already says this.

## 2. C2 — Cercola et al. and Theiner et al.

### 2.1 Cercola, Lomuscio, Piga, Formentin, "Regularized GLISp for sensor-guided human-in-the-loop optimization" (arXiv 2511.04751v1)

**Read depth: full** (6 pages, all sections, figures captions and references). arXiv lists no venue or comment.

What it has:
- Model stated in the introduction: "f = g(J_1, J_2, …, J_p)", f latent and seen only through pairwise design comparisons, J_r "sub-objectives, some of which can be estimated from data, simulations, or sensor measurements".
- Hypothesis function f_hp(x) = Σ w_r J_r(x) (eq. 8), w learned jointly with the RBF surrogate over x in one QP (eq. 9); the surrogate is pulled toward f_hp at sampled points with weight λ_LS chosen by cross-validation on held-out preferences.
- No outcome comparisons, no choice among query types, no uncertainty model for J, no theorem, no regret statement. Confirmed.

**Where the prior report is wrong.** It says "ground truths in both experiments are fully explained by the descriptors". That is false for the third experiment. In the 4D suspension study the ground truth is eq. (12): the two comfort descriptors plus "η_grip T_loss", a loss-of-grip term. The paper then says: "The hypothesis model f_hp, in contrast, encodes only comfort-related metrics and remains deliberately unaware of grip loss … sensors capable of detecting tire lift-off are typically expensive and seldom available. As a result, the human evaluator acts as a safety supervisor, rejecting unsafe configurations through preference feedback." The conclusion adds that the hypothesis may be "underparametrized and does not capture all relevant variables that might influence user's preference".

So this paper contains an explicit, simulated instance of our setting: utility = (weighted measured descriptors) + (a quality no sensor measures), with the unmeasured part reaching the optimizer only through design comparisons. In our notation it is U(x) = w·h(x) + a(x) with linear g, weights learned from design comparisons, and a absorbed by the RBF surrogate's deviation from the hypothesis.

Overlap, revised: **medium–high on the problem statement and motivation; none on theory.** What it lacks relative to us: outcome comparisons (so it never confronts the g-versus-a identifiability problem; it fits w from design comparisons alone, which our P1 says cannot separate the two in general); a nonlinear g; simulation cost or uncertainty in h; any query-type decision; any guarantee.

### 2.2 Theiner, Pfefferkorn, Zhao, Hirt, Findeisen, "Efficient Controller Learning from Human Preferences and Numerical Data via Multi-Modal Surrogate Models" (arXiv 2603.24138v1)

**Read depth: full** (8 pages including references). arXiv comment: "accepted for ECC 2026"; the PDF carries an IEEE 2026 copyright notice.

What it has:
- Latent objective G(ξ) seen only through pairwise design comparisons, plus a numeric source Ĝ(ξ) (eq. 3), "for example, a simulation model … and an approximation of the decision maker's evaluation process".
- Multi-modal AR1 surrogate (section IV-B): "g^hf(ξ) = g^lf(ξ) + δ(ξ), where δ is a preference-based GP", with the scaling ρ omitted. g^lf is a standard GP fitted to numeric data. The preference likelihood for δ (the display after eq. 11) is a probit in δ(ξ_i) + E[g^lf(ξ_i)] − δ(ξ_j) − E[g^lf(ξ_j)], with the variance of the g^lf difference added to the noise variance.
- The optimization "is split into a low-fidelity phase, where numerical observations … are collected, and a high-fidelity phase" using EUBO.
- Also an ICM variant with a joint probit × Gaussian likelihood.
- No outcome comparisons, no theorem; "regret" appears only as an experimental metric. Confirmed.

The prior report read only the abstract, introduction and problem formulation, but its description ("scaled numeric proxy + residual learned from preferences") is right, and if anything too cautious: there is no scaling at all in the final model. What it did not say, and what matters for us:

1. The AR1 model is exactly "measured part + preference-learned residual, with the measured part's posterior uncertainty propagated into the comparison likelihood". That is the construction the proposal lists as its hardest implementation item ("custom likelihood with the g(h(x)) estimate as a fixed offset") and as step 4 of the proof strategy (offset with a confidence band).
2. Its two-phase schedule (numeric first, then preferences on the residual) is the same shape as the proposal's fallback algorithm A1.
3. Its headline experiment (multi-fidelity versus plain preferential BO, fewer human queries) is an empirical version of the "standard preferential BO ignores the simulator" argument.

Overlap, revised: **medium–high on the model form and the two-phase algorithm; none on theory.** In our notation it is the special case m = 1, g = identity and known, a = δ. What it lacks: a vector of outcomes with an unknown trade-off g; outcome comparisons; adaptive choice among query types; identifiability; any guarantee; dependence on design dimension.

### 2.3 Does either make our framework look like a re-derivation?

Not of the theory, and not of the full model. But the sentence "we introduce a framework in which utility = measured part + unmeasured part learned from design comparisons" would be a re-statement of what these two papers already do in restricted form:

| Ingredient | Cercola 2025 | Theiner 2026 | Ours |
| --- | --- | --- | --- |
| Measured quantities enter the utility model | yes, J(x), deterministic | yes, scalar Ĝ, GP | h(x), vector, GP/RKHS |
| Map from measured quantities to utility | linear, weights learned from design comparisons | identity, fixed | unknown nonlinear g, learned from outcome comparisons |
| Preference-only residual over designs | implicit (RBF surrogate deviation), demonstrated with hidden grip-loss term | explicit GP δ | explicit a in its own RKHS |
| Outcome comparisons | no | no | yes |
| Choice among query types | no | fixed two phases | adaptive, cost-aware |
| Identifiability of g versus a | not addressed | not needed (g fixed) | proposition P1 |
| Regret or sample-complexity theory | none | none | T1–T3 |

Consequences for the paper:
- The proposal's go/no-go rule has a "Narrow" branch: "a paper covers the partially measurable setting empirically; lead with the regret theory, separation and three-action algorithm." Cercola's 4D experiment and Theiner's AR1 model meet that condition. The prior report reached "GO with NARROW wording" but justified it by saying neither paper has an unmeasured component in its experiments. The right label is **NARROW**, for a stronger reason than the prior report gave.
- Do not claim the additive measured-plus-residual model, the offset likelihood, or the two-phase algorithm as new. Claim: unknown nonlinear trade-off g learned from outcome comparisons; the identifiability result; adaptive three-way query choice; regret bounds and separations.
- Both papers should be baselines or at least named comparators. Theiner's AR1 model with g fixed to a scalarization is a natural "no outcome comparisons" ablation of our method; Cercola's linear-hypothesis regularization is a natural "linear g, design comparisons only" ablation.
- A reviewer from the control community may also point to Theiner et al., ECC 2025 (arXiv 2503.15407, abstract only read): a "virtual decision maker" built from driving data guides preferential BO. Cite it alongside.

## 3. C3 — Pragmatic Curiosity and Elicitation-Augmented BO

### 3.1 Li, Parashar, Zhou, Fan, "Pragmatic Curiosity" (arXiv 2602.06104v3, 17 Nov 2026)

**Read depth: full** (32 pages: main text, Appendix A–E, all tables). Header: "Published in Transactions on Machine Learning Research (11/2026)".

- Formal statements in the whole paper: Lemma 4.1 (representation compression, an identity between two mutual informations), Lemma A.1 (a KL identity used to prove it), Definitions 4.2, 4.3, A.2. No regret bound, no convergence result, no sample-complexity statement. "Regret" is used as the name of a potential function over outcomes.
- Composite BO with unknown preferences (section 5.3, Appendix E): y = f(x) is a simulated vector outcome; g(y) is learned from pairwise comparisons with a probit likelihood, "Following Lin et al. (2022b)". Every quality is measured. There is no term that depends on x other than through f(x).
- Detail the prior report did not have: comparisons are between the observed outcomes of the two designs just evaluated (q = 2 per round), not between hypothetical outcome vectors, and they are noise-free in the experiments.
- Acquisition (eq. 15, eq. 41) adds outcome-model information gain, preference-model information gain and expected preference, with fixed weights (1, 1, 1). It is compared against four BOPE schedules on one task.

Verdict: confirmed. a = 0 corner, empirical. Overlap low–medium, as the prior report said.

### 3.2 Haltia, Hyvönen, Kaski, "Elicitation-Augmented Bayesian Optimization" (arXiv 2605.12079v1)

**Read depth: full** (16 pages: main text, Appendix A–C). Only the arXiv v1 was readable; the ICLR 2027 submission PDF (OpenReview 6P1yHa6Rq1) returned HTTP 403 "Challenge verification required", so I cannot say whether the submitted version differs.

- Setting (section 3): f : X → R^m is observable at cost c_eval; the utility U is **known** ("we assume that the utility function is elicited or specified prior to the optimization process"); design comparisons follow a probit on U(f(x)) − U(f(x')) at cost c_comp. Both feed one surrogate of f.
- The only proof (Appendix A) is the closed-form fantasy posterior mean after a probit comparison. No regret bound.
- No unmeasured component. The limitations section names two extensions as future work: an expert whose mental model deviates from f, and "interactive multi-objective optimization, where U is also learned during the optimization process". The second is the BOPE corner; the first is a step toward a term like our a. Treat this group as likely to move toward our setting.
- Action choice: cost-normalized one-step value of information between an evaluation and a comparison (section 5.1), following Ungredda and Branke (2023).

Verdict: confirmed. Overlap low–medium.

### 3.3 A point both papers raise against us

The idea "each round, pick the query type with the best value per unit cost" already exists for two query types in the a = 0 and known-U settings: EA-BO (above), PraC (information terms in one acquisition), and Ungredda and Branke, "When to Elicit Preferences in Multi-Objective Bayesian Optimization", GECCO 2023 Companion, DOI 10.1145/3583133.3596342 (existence and venue checked on Crossref; **not read**). The three-action rule is new in having three types and a guarantee, not in being cost-aware. Ungredda and Branke should be read and cited before the algorithm section is written.

## 4. C4 — Regret or sample-complexity theory for (a) partially measurable and (b) composite a = 0

**C4(a): CONFIRMED within coverage.** No paper found with a regret or sample-complexity result for a utility that mixes measured outcomes with a preference-only component. This is "not found", not "does not exist"; see 4.4.

**C4(b): REFUTED as worded.** The prior report says "No regret theory for the a = 0 composite preferential setting either" and lists arXiv 2603.28410 under "inspected by abstract and judged none". That paper states a high-probability simple-regret theorem for GP outcomes with a utility learned from pairwise comparisons. The theorem is conditional (it does not bound the preference error in the number of comparisons), so the narrower statement "no end-to-end regret or sample-complexity bound in the number of human comparisons" was not contradicted by anything found.

### 4.1 The counterexample

Dubey, De Peuter, Wang, Kaski, "Active Preference Learning over Latent Preference Archetypes for Many-Objective Bayesian Optimization", [arXiv 2603.28410](https://arxiv.org/abs/2603.28410) v2. No venue or comment on the arXiv page. **Read depth: partial** — abstract, the theory paragraph, Theorem 1 and Remark 1 in the main text, and the appendix assumptions, Assumption 2, Theorem 3 statement and the final rate step. Method and experiment sections not read.

- Setting: L measured objectives, each in an RKHS with sub-Gaussian noise (A1, A4); utility is a mixture of Chebyshev scalarizations U_mix(y; η, {w_k}) whose weights and archetypes are inferred from pairwise comparisons.
- Theorem 1 ("Simple regret decomposition"): with probability at least 1 − δ, R_T ≤ C1·sqrt(β_T γ_T / T) + C2·Δw(T) + C3·Δη(T) + ε_T, where Δw and Δη are the L1 errors of the estimated archetypes and mixture weights and ε_T is acquisition-optimization error.
- Remark 1, verbatim: "Theorem 1 provides an error decomposition for the final simple regret rather than a classical sublinear cumulative regret guarantee." The preference errors are inputs to the bound; nothing bounds them in the number of comparisons. The appendix proof cites a "Lemma X" placeholder for the variance-sum step.
- The proof route (Lipschitz utility × per-objective GP confidence width + utility estimation error) is our proof steps 1–3.

Overlap: (a) low; (b) **medium**. Effect: the proposal's sentence "A quick search found no regret analysis of either the composite setting or the partially measurable one" is no longer accurate for the composite setting. Say instead that the only existing result is a conditional decomposition for a parametric (Chebyshev-mixture) utility that leaves the preference error unbounded, and that we give the first bound that is end-to-end in the numbers of simulations and comparisons, for a nonparametric g. This is also the same Kaski group as EA-BO (section 3.2).

### 4.2 Other candidates from the hunt

These were read in part by the search pass run for this review (problem formulation and theorem statements); I did not re-open them afterwards.

| Paper | What it proves | Overlap (a) | Overlap (b) | Read depth |
| --- | --- | --- | --- | --- |
| Shao et al., NeurIPS 2023, [arXiv 2302.03805](https://arxiv.org/abs/2302.03805) | Known MDP with k-dimensional rewards, hidden linear preference, noiseless policy comparisons; near-optimal policy in O(k log(k/ε)) comparisons | none | low–medium | abstract, introduction, Theorem 1 |
| Cao, Shi, Shroff, [arXiv 2606.08410](https://arxiv.org/abs/2606.08410) | Finite-arm multi-objective bandit, linear utility, rankings over objectives plus scalar utility feedback; query-only learning has Ω(T) regret, hybrid algorithm has a regret bound | low | low–medium | abstract, sections 3–5 |
| Cao, Shi, Shroff, AAAI 2026, [arXiv 2502.13457](https://arxiv.org/abs/2502.13457) | Finite arms, linear preference, scalar feedback | none | low | pages 1–3 |
| [arXiv 2511.09047](https://arxiv.org/abs/2511.09047) | Finite-arm dueling bandits with augmented feedback | low | none | theorem headers |
| ICLR 2027 submission ntENr5XnkZ, "Persistent Preference Inference" | Query-count bound in an aspiration-point model, no GP | none | low | abstract |
| Astudillo et al., [arXiv 2406.14699](https://arxiv.org/abs/2406.14699) | Asymptotic consistency on finite X; nothing measured | none | low | theorem statements |
| [arXiv 2412.02484](https://arxiv.org/abs/2412.02484) | GP outcomes with a known ordering cone, no preference learning | none | low | abstract, theorem headers |

Two of these bear on our claims even though they are not competitors:
- Shao et al. is prior art for the message "the number of human comparisons scales with the number of outcomes, not with the size of the decision space", in a setting where the outcome map is known. Cite it when stating C1.
- arXiv 2606.08410 has an impossibility result for learning from one feedback type alone, similar in flavour to P1 and T2a, though there the utility is also observed as a scalar.

Keyword scans (no theorem or proposition headers found; not read further): PUB-MOBO (2502.06971), Ozaki et al. (2311.13460), 2507.16999, px-BO (2603.12618), DKPL (2605.21820), 2401.12662, 2303.13034, CheapVS (2503.16841).

### 4.3 A reviewer objection to prepare for (my inference, not from a paper)

If h is known or noise-free and a = 0, the composite problem is Kayal-type preferential BO with the kernel k_y(h(x), h(x')), and human effort independent of d follows almost immediately. Combined with 4.1, the a = 0 fallback paper has less room than the proposal assumes: its contribution has to be the end-to-end treatment of an unknown, noisy h together with a nonparametric g, and comparisons on predicted outcomes.

### 4.4 What was searched, and what was not

- arXiv API: 60 queries not in the prior report's list (composite + preferential + regret; dueling + side observations / auxiliary feedback / multi-fidelity; preference + residual / proxy / surrogate metrics; human-in-the-loop + grey-box; utility or preference elicitation + kernel bandit; preferential multi-objective + regret; interactive multi-objective bandits; hybrid feedback + kernel; latent utility + measured attributes; metric elicitation; ordinal + cardinal), including date-restricted scans for Sep–Nov 2026.
- Semantic Scholar forward citations, all titles reviewed: BOPE 71, Astudillo and Frazier 2020 52, Xu et al. 2024 21, Pásztor et al. 13, Kayal et al. 5, Astudillo et al. (PMOBO) 5. OpenAlex returned HTTP 429 on every call, so there is no second citation source.
- NeurIPS 2026 (9,275 entries) and ICML 2026 (6,797 entries) accepted-paper listings, filtered by title only.
- OpenReview search API: 20 new queries, 2,101 unique notes of which 1,131 are active ICLR 2027 submissions. Listing by venue id returned 403 "Challenge verification required", as did every forum and PDF fetch I tried myself.
- AISTATS 2027: the group exists; four searches returned no notes. Submissions are not public.
- Web search: 8 queries.

Not covered:
- No full enumeration of ICLR 2027 submissions and no ICLR 2027 PDF opened. A submission with unusual wording would be missed.
- AISTATS 2027 submissions.
- Google Scholar. The citation list for Kayal et al. (5 items) is certainly incomplete.
- Not obtained: Reymond et al., AAMAS 2024, "Interactively Learning the User's Utility for Best-Arm Identification in Multi-Objective Multi-Armed Bandits"; "Preference-Aware Bayesian Optimization for Interactive Decision Making" (IEEE Transactions on Cybernetics, 2025); Roijers et al. 2017 on interactive Thompson sampling; a 2026 ACM Computing Surveys review of interactive BO. The first of these is the most likely place for a sample-complexity result with a learned utility over measured objectives (finite arms).
- Operations-research and control venues (EJOR, INFORMS, IFAC, CDC/ECC) were reached only through arXiv. Both closest empirical neighbors came from that community.

## 5. C5 — Bibliographic corrections

| Item | Verdict | Evidence opened |
| --- | --- | --- |
| BOPE = AISTATS 2022 | CONFIRMED | proceedings.mlr.press/v151/jerry-lin22a.html: "Proceedings of The 25th International Conference on Artificial Intelligence and Statistics, PMLR 151:4235-4258, 2022"; authors Zhiyuan Jerry Lin, Raul Astudillo, Peter Frazier, Eytan Bakshy |
| Wang, Branke, Poloczek 2501.18792 = NeurIPS 2025 | CONFIRMED | neurips.cc/virtual/2025/poster/116414 (opened; redirects to the San Diego location page): title as given, "Hanyang Wang ⋅ Juergen Branke ⋅ Matthias Poloczek", "2025 Poster" |
| Cascaded kernelized bandits = Li and Scarlett, TMLR 2024 | CONFIRMED | jmlr.org/tmlr/papers/: "Regret Bounds for Noise-Free Cascaded Kernelized Bandits — Zihan Li, Jonathan Scarlett, May 2024"; arXiv comment "TMLR" |
| Ben Yahmed, Abeille, Calauzènes = NeurIPS 2026 | CONFIRMED | neurips.cc static listing for 2026 (9,275 entries): "On the Complexity of Preference-Based Bandits", those three authors, "Accept (poster)", /virtual/2026/poster/152545. I did not see a journal-ref on the arXiv abstract page with my extraction, so the prior report's "arXiv journal-ref" source is unconfirmed; the venue itself is not in doubt |
| Lazzaro et al. = AISTATS 2026 | CONFIRMED | virtual.aistats.org static listing for 2026 (584 entries): title as given, Joseph Lazzaro, Davide Buffelli, Da-shan Shiu, Sattar Vakili, "Accept (Poster)", /virtual/2026/poster/13724; arXiv comment "AISTATS 2026". PMLR volume page not located |
| Pásztor, Kassraie, Krause = NeurIPS 2024 | CONFIRMED | neurips.cc static listing for 2024: "Bandits with Preference Feedback: A Stackelberg Game Perspective", those three authors, "Accept (poster)", /virtual/2024/poster/93162; arXiv comment "In Proceedings of the 38th Conference on Neural Information Processing Systems (NeurIPS)" |

Also confirmed in passing: Xu, Adachi, Jones, Osborne is "Accept (spotlight)" in the NeurIPS 2024 listing; Zeng et al. (hybrid feedback GLM best-arm identification) is "Accept (poster)" in the NeurIPS 2026 listing; BOAP is in "Machine Learning and Knowledge Discovery in Databases. Research Track", 2024 (Crossref).

## 6. C6 — ICML 2027 logistics

Pages opened: icml.cc/Conferences/2027/Dates, /CallForPapers, /ReciprocalReviewingAndSubmissionQuotas, /AuthorInstructions (all HTTP 200, 2026-11-30).

| Claim | Verdict | Text seen |
| --- | --- | --- |
| Abstract deadline Jan 14, 2027 AoE | CONFIRMED | Dates page: "Abstract Submission Deadline Jan 14 '27 (Anywhere on Earth)"; CFP: "January 14, 2027 11:59 PM AOE" |
| Full paper Jan 22, 2027 AoE | CONFIRMED | Dates page and CFP, same wording; "In no circumstances will extensions be given" |
| At most 20 submissions per author | CONFIRMED | "No author may appear on more than 20 submissions" |
| One reciprocal reviewer per submission, at most 6 each | CONFIRMED | "Each submission must designate one of its authors as reciprocal reviewer, and an author can be designated as the reciprocal reviewer for at most 6 submissions" |
| Author list frozen at abstract deadline | CONFIRMED | "The author list cannot be changed after the abstract deadline. After the abstract deadline, authors may be reordered, but not added or removed." |
| Two-stage review, first-stage rejections Feb 23 | CONFIRMED | "Authors of papers that receive a first-stage rejection will be notified by February 23, 2027 with a short justification"; final decisions May 3, 2027 |
| Mandatory AI disclosure statement | CONFIRMED | "All submissions must include an AI Disclosure Statement. The statement does not count toward the paper page limit." |

Small corrections and additions to the prior report's section 4:
- It attributes "reordering is allowed" to mldeadlines and says icml.cc "says only that lists cannot be changed". The Call for Papers on icml.cc states the reordering rule itself (quoted above).
- Placeholder abstracts: "submissions with 'placeholder' abstracts that are substantially rewritten for the full submission risk being removed without consideration."
- Concurrent work rule (Author Instructions): "Works made public less than two months before the full-paper deadline are considered concurrent". That puts the line at about 22 Nov 2026. Everything in the overlap table that matters (Cercola Nov 2025, Theiner Mar 2026, EA-BO May 2026, Ben Yahmed Sep 2026, PraC first posted Feb 2026) is older and must be discussed.
- Authors with several submissions must provide a self-ranking of them.
- The CFP changelog shows edits on Nov 13, 17 and 20, and promises process updates "by December 15". Recheck then.
- Other dates seen: reciprocal reviewing period Feb 24 – Mar 16, 2027; camera-ready May 28.

## 7. Does GO still stand?

**Yes for the main paper, but the label should be NARROW, and the a = 0 fallback is weaker than the prior report says.**

- Main paper: nothing found proves regret or sample-complexity bounds for the partially measurable setting, so "Switch to fallback" is not triggered. The "Narrow" condition is triggered: Cercola et al. (4D experiment with an unmeasured grip-loss term) and Theiner et al. (measured GP + preference-GP residual, offset likelihood, two phases) cover the setting empirically in restricted form.
- Fallback 2 (a = 0 composite): still open as an end-to-end result, but Dubey et al. Theorem 1 already gives the conditional decomposition, Shao et al. already gives "comparisons scale with the number of outcomes" for a known outcome map, and the known-h case reduces to Kayal et al. A paper on a = 0 alone would need the noisy-h, nonparametric-g, comparison-count bound to carry it.

Changes the prior report did not ask for:
1. Do not present the additive measured-plus-residual model, the offset comparison likelihood, or the two-phase algorithm as new. Credit Theiner et al. and Cercola et al.
2. Replace "no regret analysis of the composite setting" with the accurate statement in 4.1, and cite Dubey et al.
3. Present the cost-aware query choice as an extension of existing two-type rules (EA-BO; Ungredda and Branke 2023, still to be read).
4. Add to the reference list: Dubey et al. (2603.28410), Shao et al. (2302.03805), Ungredda and Branke (GECCO 2023 Companion), Theiner et al. ECC 2025 (2503.15407), Cao et al. (2606.08410) if identifiability barriers are discussed.
5. Fix in `01_novelty_check.md` (not edited here): the Cercola row's "ground truths in both experiments are fully explained by the descriptors"; the 2603.28410 entry under "judged none"; section 2.2's second bullet.

## 8. Remaining blind spots

- ICLR 2027 submissions were searched but not enumerated, and no submission PDF could be opened (OpenReview challenge wall). The submitted version of EA-BO could differ from arXiv v1.
- AISTATS 2027 submissions are not public.
- BOAP was read as arXiv v1; the Springer version is paywalled.
- Ungredda and Branke 2023 and the four items listed in 4.4 were not read.
- The candidates in 4.2 and Dubey et al. were read only in the parts named.
- The Kaski group (EA-BO, Dubey et al.) and the Findeisen and Formentin groups are plausible sources of a closer paper before January; repeat the search then, as the proposal already plans.

