# 01 — Week-1 novelty check

Date: 2026-11-30. Scope: go/no-go gate for "Preferential BO with Partially Measurable Preferences" (U(x) = g(h(x)) + a(x)).

## 0. Verdict

**GO**, with the novelty claims worded as under NARROW.

- BOAP's objective is measured by scalar evaluations, and it has no theorem (only informal "convergence remarks"). The first Go condition holds.
- No paper found, published or under review, analyzes regret or sample complexity for a utility that mixes simulator-measured outcomes with a preference-only component. The second Go condition holds.
- Two empirical control papers (Cercola et al. 2025; Theiner et al. 2026) already combine measured numerical signals with pairwise design comparisons for a latent utility. Neither has outcome comparisons, a three-query design, or any theory, so they do not trigger a scope change. They do make one sentence of the proposal false as written: "Existing preferential BO covers only the extremes." The paper must not claim to be the first to combine measured quantities with design preferences; it should lead with the regret theory, the two-sided separation and the three-action algorithm, which is already the plan.
- Nothing found threatens the fallbacks either: no regret bound for the a = 0 composite (BOPE) setting, and no kernelized reward-plus-dueling fusion. Finite-arm and generalized-linear fusion is getting crowded (section 2.3), which matters only for fallback 3.

Confidence is limited by search coverage (section 2.5). Repeat the search in January as the proposal already plans.

## 1. BOAP report

**Read depth: full** (arXiv v1 PDF, 19 pages including appendix, text extracted and read end to end).

| Field | Value |
| --- | --- |
| Title | Enhanced Bayesian Optimization via Preferential Modeling of Abstract Properties |
| Authors | Arun Kumar A V, Alistair Shilton, Sunil Gupta, Santu Rana, Stewart Greenhill, Svetha Venkatesh (Deakin University, A2I2) |
| arXiv | 2402.17343v1, 27 Feb 2024 |
| Venue | ECML PKDD 2024, Research Track (Springer, DOI 10.1007/978-3-031-70365-2_14). Confirmed from the Springer metadata reached through the DOI. The arXiv page itself lists no venue. |

**Is the objective measured or preference-defined?** Measured. Section 3 states the problem as x* in argmax f(x), where f is "a noisy and expensive objective function" observed as y = f(x) + noise, and says "the objective here is same as that of standard BO". Algorithm 1 line 12 evaluates f at every iteration. Regret in all experiments is simple regret on the measured f. The authors explicitly exclude preferential BO baselines "because the preferences are provided directly on the objective function, as opposed to abstract properties that are not measured directly."

**How abstract properties are modeled.**
- Each of m abstract properties omega_i(x) gets its own rank GP (Chu and Ghahramani 2005): probit (Thurstone) pairwise likelihood, Laplace approximation, MAP by Newton-Raphson.
- Preferences are per property ("this design absorbs shock better"), not overall design comparisons.
- The rank-GP posterior means are appended to the input: the main GP models f on x~ = [x, mu_omega_1(x), ..., mu_omega_m(x)]. A spatially varying kernel sets the lengthscale of each augmented dimension proportional to the rank GP's predictive standard deviation, so uncertain property estimates count less.
- Two "arms": an augmented GP (Arm-h) and a plain GP on x (Arm-f). Each iteration picks the arm with higher predictive likelihood and draws a Thompson sample from it. This is the safeguard against misleading expert input.
- Expert preferences are refreshed for each newly evaluated point. There is no query-selection rule for preferences and no cost model for human queries.
- Experiments: three synthetic functions (1d, 3d, 5d) and two battery-manufacturing datasets. Expert preferences are simulated by comparing hidden numeric features; in the real datasets the "abstract" properties are quantities that were in fact measured in the dataset and are hidden from the algorithm.

**Theory: exactly what it states.** Section 4 is titled "Convergence Remarks". It contains no theorem, lemma or proof. It says:
1. If only the un-augmented arm is used, BOAP is standard TS-BO, so cumulative regret is R_T ~ O(sqrt(T)(B sqrt(gamma_T) + gamma_T)) for f in an RKHS with norm at most B (citing Chowdhury and Gopalan), or Bayes regret O(sqrt(dim_E(F, 1/T) T log T)) (citing Russo and Van Roy).
2. If only the augmented arm is used, the model is not a GP, so information-gain bounds do not apply directly; eluder-dimension bounds are invoked. The claim that good expert feedback lowers the eluder dimension is introduced with "we postulate".
3. In general the Bayes regret is stated as O(sqrt(max{dim_E(F_f), dim_E(F_h)} T log T)), improving to the min "under the reasonable assumptions" that predictive likelihood measures model fit and asymptotically selects the lower-eluder-dimension model.

All of this is regret on the measured f in the number of f-evaluations. Nothing bounds the number of human comparisons, and nothing involves the outcome dimension or the information gain of a preference-only component. Describe it as "informal convergence remarks borrowing existing TS-BO bounds", not as "no theory" and not as "regret bounds".

**Difference statement (citation-ready).**

> BOAP (A V et al., ECML PKDD 2024) uses expert pairwise preferences about unmeasured "abstract properties" of designs as side information for standard Bayesian optimization: the objective f is a black-box function observed through noisy scalar evaluations at every iteration, each abstract property is modeled by a separate rank Gaussian process, and the rank-GP posterior means are appended as extra input features to the surrogate of f, with a likelihood-based switch to a plain GP when the expert input is unhelpful. Preferences therefore assist the modeling of a measured objective; they do not define it, and regret is measured on f in the number of f-evaluations. Its convergence discussion consists of informal remarks that invoke existing Thompson-sampling bounds for the measured objective and contains no theorem. In our setting the utility U(x) = g(h(x)) + a(x) is never observed as a scalar: the simulator measures only the outcomes h, the trade-off g is identified from outcome comparisons, and the unmeasured component a is part of the objective itself and is identified only from design comparisons. We give an algorithm that chooses among the three query types and regret bounds in which the number of human comparisons scales with the outcome dimension and the information gain of a's kernel rather than with the design dimension, together with separations from the two special cases (a = 0 and no simulator); none of these appear in BOAP.

## 2. Concurrent and overlapping work

### 2.1 Table of potentially overlapping papers

Read depth key: **full** = whole paper read; **partial** = abstract plus the sections named; **abstract** = abstract only (arXiv API or OpenReview search result).

| # | Paper | Authors | Venue / ID | What it does | Overlap | Read depth |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Enhanced BO via Preferential Modeling of Abstract Properties (BOAP) | A V, Shilton, Gupta, Rana, Greenhill, Venkatesh | ECML PKDD 2024; [arXiv 2402.17343](https://arxiv.org/abs/2402.17343) | Section 1. Measured objective; preferences on unmeasured properties as surrogate features; informal convergence remarks | **Medium** (same motivation, different problem) | full |
| 2 | Regularized GLISp for sensor-guided human-in-the-loop optimization | Cercola, Lomuscio, Piga, Formentin | [arXiv 2511.04751](https://arxiv.org/abs/2511.04751), Nov 2025; no venue listed | Latent utility learned from design comparisons; measurable descriptors J_r(x) enter through a linear hypothesis w·J(x), and the RBF surrogate over x is regularized toward it (weights learned jointly, strength set by cross-validation). Calls this "grey-box" preference optimization. Model is f = g(J_1..J_p); ground truths in both experiments are fully explained by the descriptors. No outcome comparisons, no query-type choice, no theory | **Medium** (closest empirical neighbor to "measured + design preferences") | partial: sections 1–4.2 read, remainder skimmed; no theorem or regret statement anywhere in the text |
| 3 | Efficient Controller Learning from Human Preferences and Numerical Data via Multi-Modal Surrogate Models | Theiner, Pfefferkorn, Zhao, Hirt, Findeisen | ECC 2026 (arXiv comment); [arXiv 2603.24138](https://arxiv.org/abs/2603.24138) | Latent utility G(xi) seen only through pairwise design preferences, plus a numeric approximate source G^(xi) from simulation. Multi-fidelity GPs (autoregressive and coregionalization) fuse numeric low-fidelity data with preference high-fidelity data. The autoregressive form is in effect "scaled numeric proxy + residual learned from preferences". Empirical, no theory | **Medium** (structurally a scalar-proxy special case; no g to learn, no outcome comparisons) | partial: abstract, introduction, problem formulation |
| 4 | Preference Exploration for Efficient BO with Multiple Outcomes (BOPE) | Lin, Astudillo, Frazier, Bakshy | AISTATS 2022; [arXiv 2203.11382](https://arxiv.org/abs/2203.11382) | The a = 0 corner. Theorem 1: with noise-free comparisons, maximizers of EUBO are maximizers of the one-step value V. Theorem 2: a lower bound on the one-step value of an EUBO maximizer under comparison noise. No regret or convergence result | Medium (special case; no regret theory) | partial: theorem statements and surrounding text |
| 5 | Pragmatic Curiosity: A Unified Framework for Hybrid Learning and Optimization via Active Inference | Li, Parashar, Zhou, Fan | TMLR 11/2026 (PDF header); [arXiv 2602.06104](https://arxiv.org/abs/2602.06104) | One acquisition that mixes information gain and regret; one of three instantiations is composite BO with unknown preferences (g learned from pairwise comparisons as in BOPE), compared against four BOPE schedules. All qualities measured. No regret theorem in the text (the only "theorem" hit is Bayes' theorem) | Low–medium (a = 0 corner, adaptive query mixing, empirical) | partial: abstract plus keyword scan of full text |
| 6 | Elicitation-Augmented Bayesian Optimization | Haltia, Hyvönen, Kaski | [arXiv 2605.12079](https://arxiv.org/abs/2605.12079); ICLR 2027 submission (OpenReview 6P1yHa6Rq1) | Objective is observable; expert design comparisons are noisy evidence about it; cost-aware value-of-information acquisition chooses between direct observations and pairwise queries. No regret bound (keyword scan: zero hits for "theorem" or "regret bound") | Low–medium (cost-aware choice between scalar and pairwise queries, but measured objective) | partial: both abstracts plus keyword scan |
| 7 | Bayesian Optimization from Human Feedback: Near-Optimal Regret Bounds (MR-LPF) | Kayal, Vakili, Toni, Shiu, Bernacchia | ICML 2025; [arXiv 2505.23673](https://arxiv.org/abs/2505.23673) | No-simulator corner; our template | Low (special case) | abstract (line-by-line read is a separate week-1 task) |
| 8 | A Finite Time Analysis of Thompson Sampling for BO with Preferential Feedback | Lazzaro, Buffelli, Shiu, Vakili | AISTATS 2026 (arXiv comment); [arXiv 2604.25025](https://arxiv.org/abs/2604.25025) | TS for preferential BO with dueling kernel; regret matches scalar GP-TS. Non-composite | Low | partial: first page |
| 9 | On the Complexity of Preference-Based Bandits | Ben Yahmed, Abeille, Calauzènes | NeurIPS 2026 poster; [arXiv 2609.39351](https://arxiv.org/abs/2609.39351) | General reward classes, "locally sensitive eluder dimension", GINOP algorithm, first-order regret without the bad kappa dependence; kernel case recovers Kayal-type rates. Its lower-bound discussion builds on Bakhtiari et al. 2025. Non-composite | Low (tool, not competitor) | partial: first page plus keyword scan |
| 10 | Learning Kernel-Based MDPs from Episodic Preferential Feedback | Pavlovic, Vakili, Zhao | [arXiv 2605.23650](https://arxiv.org/abs/2605.23650) | Vakili group's 2026 preference work: kernel MDPs with trajectory comparisons. Not composite, no measured outcomes | Low | abstract |
| 11 | Bandits with Preference Feedback: A Stackelberg Game Perspective (MaxMinLCB) | Pásztor, Kassraie, Krause | NeurIPS 2024; [arXiv 2406.16745](https://arxiv.org/abs/2406.16745) | Kernelized preference bandits with regret bound. **Not in the proposal's reference list**; it is a row in Kayal et al.'s comparison table | Low (must cite) | abstract |
| 12 | Preferential Multi-Objective Bayesian Optimization | Astudillo, Li, Tucker, Cheng, Ames, Yue | TMLR 2024 (per Semantic Scholar); [arXiv 2406.14699](https://arxiv.org/abs/2406.14699) | Preferences over designs with several latent objectives; dueling scalarized TS; asymptotic consistency. Nothing measured | Low | abstract |
| 13 | Multi-Objective BO with Active Preference Learning | Ozaki, Ishikawa, Kanzaki, Suzuki, Takeno, Takeuchi, Karasuyama | AAAI (per Semantic Scholar); [arXiv 2311.13460](https://arxiv.org/abs/2311.13460) | Measured objectives plus DM preference model from pairwise comparisons and improvement requests. a = 0 corner, empirical | Low | abstract |
| 14 | BO with Preference Exploration using a Monotonic Neural Network Ensemble | Wang, Branke, Poloczek | NeurIPS 2025; [arXiv 2501.18792](https://arxiv.org/abs/2501.18792) | BOPE with a monotone NN-ensemble utility model. Empirical | Low | partial: first page |
| 15 | Fusing Reward and Dueling Feedback in Stochastic Bandits | Wang, Zeng, Zuo, Liu, et al. | ICML 2025; [arXiv 2504.15812](https://arxiv.org/abs/2504.15812) | Finite-arm fusion of scalar and dueling feedback on the same reward | Low for main paper | abstract/title only |
| 16 | Best Arm Identification in Generalized Linear Bandits via Hybrid Feedback | Zeng, Wang, Shen, Liu, Kong, Zuo | NeurIPS 2026 poster; [arXiv 2605.05745](https://arxiv.org/abs/2605.05745) | GLM bandits; each round chooses reward query or duel; likelihood-ratio confidence sequence; cost-aware extension | Low for main paper; **medium for fallback 3** | abstract |
| 17 | Conversational Generalized Linear Bandits with Hybrid Feedback | Zou, Zeng, Zuo | [arXiv 2610.35262](https://arxiv.org/abs/2610.35262) | Absolute item rewards plus relative key-term comparisons; regret bound | Low | abstract |
| 18 | Finding Epsilon-Best Arms in Structured Bandits via Fused Feedback | anonymous | ICLR 2027 submission (OpenReview p9Rnf0ziAh) | Linear bandits; reward and dueling feedback with separate latent parameters per modality; lower bound | Low for main paper; relevant to fallback 3 | abstract |
| 19 | Bayesian Optimization with Structured Measurements: A Vector-Valued RKHS Framework | Wang, Jones | [arXiv 2605.09775](https://arxiv.org/abs/2605.09775); ICLR 2027 submission (OpenReview nMek9NEkAE) | Jones group, 2026. Vector-valued measured outputs, objective a known linear functional; UCB with regret. No preferences | Low (possible tool for the h term) | abstract |
| 20 | Human-in-the-loop: Real-time Preference Optimization | Wang, Xu, Jones | [arXiv 2506.02225](https://arxiv.org/abs/2506.02225) | Online feedback optimization from pairwise comparisons with closed-loop stability | None–low | abstract |
| 21 | Personalized Building Climate Control with Contextual Preferential BO | Wang, Shi, Jones | [arXiv 2512.09481](https://arxiv.org/abs/2512.09481) | Contextual preferential BO application | None–low | abstract |
| 22 | Robust Human-AI Collaborative BO under Spatially Varying Expert Reliability | anonymous | ICLR 2027 submission (OpenReview aNqBl1KsRS) | Measured objective; human knowledge through a multi-fidelity kernel with local trust; sublinear regret claimed | Low (BOAP-like: preferences assist a measured objective) | abstract |
| 23 | Multi-attribute BO with Interactive Preference Learning | Astudillo, Frazier | AISTATS 2020 (PMLR 108) | Attributes modeled by a multi-output GP; parametric utility with a Bayesian posterior from preferences over pairs of attribute vectors; EI-UU and TS acquisitions. Propositions 1–2 concern the gradient/closed form of the acquisition. No regret analysis | Low (a = 0 corner) | partial: abstract plus keyword scan for theory |
| 24 | Principled BO in Collaboration with Human Experts | Xu, Adachi, Jones, Osborne | NeurIPS 2024 spotlight (arXiv comment); [arXiv 2410.10452](https://arxiv.org/abs/2410.10452) | Accept/reject expert labels on proposed points; measured objective | Low | abstract |
| 25 | Context-Aware Preference Bandits with Heterogeneous Human Feedback | anonymous | ICLR 2027 submission (OpenReview 6z4ZhgSYlW) | Linear utility with context-dependent affine calibration; rating vs comparison feedback | None–low | abstract |
| 26 | Targeted Active Learning for Preference-Based Treatment Effects on Multivariate Outcomes | Giordani, Even, Geoffroy, Corvol, Porcher, Pavone | [arXiv 2610.03824](https://arxiv.org/abs/2610.03824); ICLR 2027 submission | GP preference rule over outcome profiles from pairwise outcome comparisons; active query selection; all outcomes measured; no BO over designs | Low | abstract |

Also inspected by abstract and judged **none**: Preferential BO with Crash Feedback (2604.01776), Local Preferential BO (2606.02351), Consecutive Preferential BO (2511.05163), Knowledge Gradient for Preference Learning (2601.22335), Active Preference Learning over Latent Preference Archetypes (2603.28410), LILO (2510.17671), PUB-MOBO (2502.06971), CheapVS (2503.16841), px-BO (2603.12618), DKPL (2605.21820), PFGS (2606.19230), Vector Optimization with GP Bandits (2412.02484), Curiosity is Knowledge (2602.06029), Lipschitz Dueling Bandits (NeurIPS 2026), Saturation-Insensitive Dueling Bandits (ICLR 2027 submission), Persistent Preference Inference (ICLR 2027 submission), Bayesian Agents Learning from Expert Outcomes (NeurIPS 2026), In-Context Black-Box Optimization with Unreliable Feedback (NeurIPS 2026).

### 2.2 What the search establishes

- **No theory for the partially measurable setting.** No paper found states a regret or sample-complexity bound for a utility with both a simulator-measured composite part and a preference-only part.
- **No regret theory for the a = 0 composite preferential setting either.** BOPE, Wang et al. 2025, Astudillo and Frazier 2020, Ozaki et al., and Pragmatic Curiosity are all empirical or one-step. Fallback 2 is still open.
- **Empirical neighbors exist for "measured signal + design preferences"** (rows 2 and 3). They are control-conference papers with restricted structure (linear or scalar proxy, design comparisons only). They should be cited and contrasted in related work, and they are natural extra baselines or at least discussion points for the "ignores the simulator" argument.
- **Named authors, 2025–2026.** arXiv author listings checked for Vakili, Kayal, Wenjie Xu, Colin Jones, Takeno, Adachi, Astudillo, Bakshy, Frazier, Zhiyuan Jerry Lin. Nothing combines measured outcomes with preference feedback plus theory. Closest by group: rows 8, 10 (Vakili), 19–21 (Jones), LILO and "Embedding by Elicitation" (Lin/Bakshy, LLM feedback), "Fast BO of Function Networks with Partial Evaluations" and two composite-BO application papers (Frazier; scalar feedback).
- **Citations of BOPE** (Semantic Scholar, 71 citing papers listed) and **of Kayal et al.** (5 listed): reviewed by title, candidates opened by abstract. The only items combining measured data with preferences are rows 3, 5, 6 and 13.

### 2.3 Note for fallback 3 (kernelized reward + dueling fusion)

Fusion of scalar and comparison feedback now exists for finite arms (row 15), generalized linear best-arm identification with a cost-aware extension (row 16), conversational GLM bandits (row 17) and a linear two-parameter variant under review (row 18). No kernelized (RKHS/GP) version was found. The gap for fallback 3 is real but narrower than the proposal implies.

### 2.4 Queries run

- arXiv API (export.arxiv.org), sorted by submission date: "preference exploration"; "preferential Bayesian optimization/optimisation" (all 30 listed); preferential + BO + composite/grey-box/gray-box/simulator; BO or bandit + preference/dueling + unmeasured/"abstract properties"/"latent attributes"/"partially observed"/unmeasurable/"partially measurable"; dueling/preferential + kernel/GP/RKHS + regret (2024-06 onward); dueling/preference + reward/scalar/absolute/numerical/fusion/hybrid + bandit; BO + preference + outcomes/multi-objective/composite/utility (2025 onward); kernel bandit/BO + human/preference/comparison + regret; composite/function network/grey-box/cascaded/nested + preference/dueling; per-author listings for the ten named authors (2025-03 onward).
- OpenReview API search, restricted to ICLR 2027 and NeurIPS 2026 groups, 12 queries each (preferential BO; preference feedback kernel bandit regret; dueling kernelized bandit; BO pairwise comparisons outcomes utility; composite BO preference; grey-box BO human; dueling reward feedback fusion; preference exploration multiple outcomes; human feedback BO regret; unmeasured abstract properties expert preference; partially observed outcomes preference optimization; Borda kernel dueling bandits). 578 unique submissions returned, filtered by title, 13 opened by abstract.
- Web search: four queries on the combined setting, on composite preference regret theory, and on kernelized fusion.
- Semantic Scholar citation lists for BOPE and Kayal et al.

### 2.5 Coverage limits (be honest about these)

- OpenReview search returns the top 50 hits per query with loose matching. It is not an exhaustive scan of ICLR 2027. A submission with unusual wording could have been missed.
- After the search batch, OpenReview returned 403 "Challenge verification required" for direct note fetches. Abstracts in the table come from the search responses, which included them. No ICLR 2027 PDF was opened.
- **AISTATS 2027: not visible.** Seven of twelve queries against the guessed group id returned HTTP 429 and the rest returned no AISTATS items. Treat AISTATS 2027 as unchecked.
- Google Scholar was not queried directly. Semantic Scholar's citation list for Kayal et al. (5 items) is probably incomplete.
- Papers marked "abstract" were not read further. In particular the "no theory" statements for rows 2, 3, 5 and 6 rest on reading the method sections (rows 2, 3) or a keyword scan of the full text (rows 5, 6), not a line-by-line read.

## 3. Verified bibliography

Every arXiv ID in the proposal resolves to the paper the proposal says it is. No ID failed or pointed to a different paper.

| Reference (as in proposal) | Verified facts | Source opened | Correction needed |
| --- | --- | --- | --- |
| BOPE, Lin, Astudillo, Frazier, Bakshy, "2022, venue to verify" | Zhiyuan Jerry Lin, Raul Astudillo, Peter I. Frazier, Eytan Bakshy. **AISTATS 2022** (25th AISTATS, Valencia): arXiv journal-ref and PDF footer | arXiv abs + PDF | Add venue: AISTATS 2022 |
| Wang, Branke, Poloczek, 2501.18792 | Hanyang Wang, Juergen Branke, Matthias Poloczek. Title "Bayesian Optimization with Preference Exploration using a Monotonic Neural Network Ensemble". **NeurIPS 2025 poster** (neurips.cc/virtual/2025/poster/116414, via web search; Semantic Scholar agrees). arXiv v5 dated 2026-01-14. An earlier title used "by" instead of "using" | arXiv abs + PDF p.1; NeurIPS listing via search result, page itself not opened | Add venue: NeurIPS 2025 |
| BOAP, 2402.17343 | Section 1. **ECML PKDD 2024**, six authors | arXiv PDF (full); Springer DOI metadata | Add authors and venue |
| Regret Bounds for Noise-Free Cascaded Kernelized Bandits, 2211.05430 | **Zihan Li, Jonathan Scarlett** (NUS). **TMLR, 05/2024** (PDF header) | arXiv abs + PDF p.1 | Add authors and venue |
| BO of Function Networks, 2112.15311 | Raul Astudillo, Peter I. Frazier. **NeurIPS 2021** (arXiv comment: "In Advances in Neural Information Processing Systems, 2021") | arXiv abs | Confirmed |
| Lazzaro et al., 2604.25025 | Joseph Lazzaro, Davide Buffelli, Da-shan Shiu, Sattar Vakili. Title as given. arXiv 2026-04-27; arXiv comment says **AISTATS 2026** | arXiv abs + PDF p.1 | Confirmed. PMLR page not checked |
| Ben Yahmed et al., 2609.39351 | **Ahmed Ben Yahmed, Marc Abeille, Clément Calauzènes** (Criteo AI Lab). Title as given. arXiv 2026-09-30. **NeurIPS 2026** (arXiv journal-ref; OpenReview lists it as NeurIPS 2026 poster) | arXiv abs + PDF p.1; OpenReview search result | Proposal says "arXiv 2026": change to NeurIPS 2026 and name all three authors. Its lower-bound discussion leans on Bakhtiari et al. 2025; read that too if T2b needs lower-bound tools |
| BOCoDe, 2608.15073 | Rosen Ting-Ying Yu, Christophe Hatterer, Advaith Narayanan, Cyril Picard, Faez Ahmed. Title as given. arXiv 2026-08-15. PDF footnote: "Preprint. Under Review." 307 problems, 159 engineering, 31 algorithms: confirmed. The word "preference" does not occur in the PDF text, consistent with "no preference-based methods" | arXiv abs + PDF (first pages and keyword scan) | The counts "about 36 multi-objective" and "about 56 constrained" engineering problems were **not verified**; confirm with `bocode.list_problems` when installing |
| Kayal et al. 2025 | Aya Kayal, Sattar Vakili, Laura Toni, Da-shan Shiu, Alberto Bernacchia. ICML 2025 poster | arXiv abs; icml.cc poster page | Confirmed |
| Xu et al., Principled Preferential BO | Wenjie Xu, Wenbin Wang, Yuning Jiang, Bratislav Svetozarevic, Colin N. Jones. ICML 2024, PMLR 235; oral (icml.cc/virtual/2024/oral/35514 per search result) | arXiv abs; search result | Confirmed |
| Xu et al., Nested Grey-Box, 2306.05150 | Wenjie Xu, Yuning Jiang, Bratislav Svetozarevic, Colin N. Jones. arXiv v2 2023-08-02. PDF uses a journal manuscript template ("Noname manuscript No.") | arXiv abs + PDF p.1; web search | **No published venue found.** Cite as arXiv preprint unless the authors' pages show otherwise |
| Xu, Adachi, Jones, Osborne, 2410.10452 | NeurIPS 2024 spotlight (arXiv comment) | arXiv abs | Confirmed |
| Sussex, Makarova, Krause, 2211.10257 | ICLR 2023 (arXiv comment) | arXiv abs | Confirmed |
| Astudillo and Frazier 2020 | AISTATS 2020 (PMLR 108, PDF footer). Preferences are over pairs of attribute vectors; no regret analysis (propositions are about the acquisition function's gradient and closed form) | PMLR PDF | "No regret analysis seen" is confirmed by keyword scan, not a full read |
| Not opened this session | González et al. 2017; Takeno et al. 2023 (arXiv 2302.01513 exists with those authors; venue not checked); Chowdhury and Gopalan 2017; Astudillo and Frazier 2019; Wang et al. ICML 2025 "Fusing" (arXiv 2504.15812 exists, first authors Xuchuang Wang, Qirun Zeng, Jinhang Zuo, Xutong Liu; PMLR page not opened) | — | These were not marked for verification; still open before citing |

**References the proposal should add:** Pásztor, Kassraie, Krause (NeurIPS 2024, MaxMinLCB); Cercola et al. 2025; Theiner et al. 2026; Haltia et al. 2026; Li et al. (Pragmatic Curiosity, TMLR 2026); Zeng et al. (NeurIPS 2026) if fusion is discussed.

## 4. ICML 2027 logistics

Source: icml.cc pages opened directly on 2026-11-30 (Dates, Call for Papers, ReciprocalReviewingAndSubmissionQuotas). All dates in the proposal match.

| Item | Value |
| --- | --- |
| Conference | 44th ICML, Rio de Janeiro, Brazil, Jul 31 – Aug 6, 2027 (Expo Jul 31; tutorials Aug 1; main conference Aug 2–4; workshops Aug 5–6) |
| Suggested OpenReview account creation | Dec 31, 2026 (AoE) |
| Submission site opens | Jan 8, 2027 |
| Abstract deadline | Jan 14, 2027, 11:59 PM AoE |
| Full paper deadline | Jan 22, 2027, 11:59 PM AoE; no separate supplementary deadline |
| First-stage rejection notification | Feb 23, 2027 (new two-stage review: an area chair may reject in stage one, confirmed by a senior area chair) |
| Reviewing period for reciprocal reviewers | Feb 24 – Mar 16, 2027 |
| Final decisions | May 3, 2027 |
| Format | 8 pages main text; unlimited references, impact statement and appendices; single file; double-blind |

Quotas and reciprocal reviewing:
- At most 20 submissions per author.
- Each author may be on at most one submission in which no author is an eligible reciprocal reviewer.
- Eligible reciprocal reviewer: at least one paper accepted by Jan 14, 2027 at a listed venue (includes ICML, NeurIPS, ICLR, UAI, AISTATS, JMLR, TMLR, COLT, AAAI, IJCAI, KDD, CVPR, ACL-family venues, ICRA, IROS, RSS, CoRL, among others). Workshop, position, short, demo and industry papers do not count. Eligibility is read from OpenReview profiles; incorrect profiles can cause desk rejection.
- Each submission must designate one eligible author as reciprocal reviewer at abstract registration; that author must register and complete reviews. One author can be the designated reviewer for at most 6 submissions. Submissions with no eligible author are exempt but count toward the one-submission quota.
- Authors with 3 or more submissions must serve on the program committee, so an ineligible author can be on at most 2 submissions.
- Quotas are checked at abstract registration. **The author list cannot change after the abstract deadline** (reordering is allowed per mldeadlines; the icml.cc page says only that lists cannot be changed).
- Failing to review, or very low-quality reviews, can get the designated reviewer's submissions desk rejected.

Other policy items that affect this project:
- Authors must pick a **Contribution Type**; "Theory" is one of the options.
- **AI Disclosure Statement is mandatory.** Substantive use of generative AI in ideation, mathematical reasoning, experimental design, code, data analysis, literature synthesis or drafting must be disclosed. This project uses AI agents for several of those, so the statement needs to say so.
- The Call for Papers says further updates to the submission process will be announced by Dec 15, 2026. Recheck then.

## 5. Conflicts with the proposal

1. "Existing preferential BO covers only the extremes" is not accurate. Cercola et al. 2025 and Theiner et al. 2026 sit in between, empirically and with restricted structure. Reword the pitch and the "Why combine" table.
2. "A quick search found no regret analysis of either the composite setting or the partially measurable one": still true after this search, within the coverage limits in 2.5.
3. BOAP has a convergence section. It is informal and about the measured objective, but the paper must not say BOAP has no convergence discussion.
4. Ben Yahmed et al. is a NeurIPS 2026 paper, not arXiv-only, and works with general function classes via a new eluder-type dimension rather than "building on Kayal" in the kernel setting specifically.
5. Nested grey-box (Xu et al.) has no confirmed venue.
6. Pásztor et al. (NeurIPS 2024) is missing from the regret-line table and from the references.
7. BOCoDe's multi-objective and constrained counts are unverified.
8. Fallback 3 has more neighbors than the proposal lists (section 2.3).
