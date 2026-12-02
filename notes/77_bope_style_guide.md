# 77 — Style guide: make the ICML draft read like BOPE (Lin et al., AISTATS 2022)

Reference texts: BOPE main text (`figures/references/pdfs/2203.11382.pdf`, pp. 1–8). For how theory is shown, Kayal et al., "Bayesian Optimization from Human Feedback: Near-Optimal Regret Bounds", ICML 2025 (`2505.23673.pdf`, pp. 1–9; this is the right paper). Draft measured: `icml/main.pdf` pp. 1–8 and `sections/01–07*.tex` as of 2026-12-01, after the latest cuts. The draft was not edited.
Scripts and cleaned text are in `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/style/` (`measure.py`, `math.py`, `chunks.py`). That directory is temporary, so the numbers are copied below.

---

## 0. Measurements

| Metric (main text) | BOPE | Kayal (ICML'25) | Our draft now | Target |
|---|---|---|---|---|
| Prose words (approx.) | 6.0k | 7.0k | 4.2–4.4k | — |
| Median / mean sentence length (words)¹ | 22 / 26.0 | — | 20 / 22.6 | 21–24 / 23–26 |
| Sentences < 12 words | 13% | — | 20% | ≤ 15% |
| Sentences > 35 words¹ | 18% (mostly math-laden) | — | 14% | ≤ 15% |
| Colons per 1k words, **prose only**² | **≈ 2.2** | — | **13.4** | ≤ 3 |
| Semicolons per 1k words, **prose only**³ | **≈ 0.7** | — | **16.3** | ≤ 1.5 |
| Prose parenthetical asides per 1k⁴ | **2.5** | — | **13.9** | ≤ 4 |
| All "(" per 1k (citations + math included) | 37.5 | — | 34.4 (citations not counted) | — |
| Em-dashes | 0 | a few | 1 ("---" in the truss paragraph) | 0 |
| "we" per 1k | **15.7** | high | **4.0** | 12–16 |
| "our/ours" per 1k | 5.2 | — | 8.3 | ≤ 6 |
| Sentences starting with "We" | 14% | — | 4% | ≥ 10% |
| Cross-references (§/Fig./Thm./\cref) per 1k | **4.8** | — | **22.0** | ≤ 8 |
| Display equations per page (8 pp.) | **1.5** (12 total) | **≈ 2.5** (≈ 20) | **0.5** (4) | 1–2 |
| Inline-math chunks per 100 prose words, all pages⁵ | 5.1 | 7.0 | **9.6** | ≤ 6 |
| … on setting/theory/method pages | 8.7 (pp. 4–6) | 8.7 (pp. 3–7) | **11.9** (pp. 2–4) | ≤ 8 |
| … on experiment pages | 4.6 (pp. 7–8) | 3.4 (pp. 8–9) | **9.2** (pp. 5–8) | ≤ 4 |
| Number-only math chunks (e.g. `$0.65$`) | 7 | 22 | **121** (91 in experiments) | ≤ 20 |
| Performance numbers in results paragraphs | **0** | **0** | ~55 | ≤ 1 per sentence, ≤ 3 per paragraph |

¹ BOPE's PDF text splits math into many tokens, which inflates its long-sentence share. Ours counts each `$…$` as one word.
² BOPE has 32 ":" in total, but about 19 sit inside math (`f : R^d → R^k`, set-builder notation). The 13 in prose are all of the kinds listed in §3.2.
³ BOPE has 37 ";" in total. Thirty-three are citation separators or math (`ζ(x; Z)`). The prose ones are one list separator and three "; i.e.,".
⁴ A parenthesis containing words, excluding citations, references and pure math.
⁵ A run of math-font text inside a prose line, measured the same way on all three PDFs (`chunks.py`).

The math-font share of characters per page shows why the draft reads as a wall even though it has fewer displays:

| page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| BOPE | 0.1 | 3.3 | 2.0 | 9.3 | 18.0 | 22.6 | 4.5 | 2.7 |
| Kayal | 1.7 | 3.5 | 4.5 | 15.0 | 19.3 | 17.3 | 9.7 | 3.0 |
| Ours | 1.8 | 5.0 | 9.7 | 11.0 | 8.5 | 6.4 | 7.6 | 3.5 |

**Main diagnosis.** The draft does not have more math than BOPE or Kayal. It spreads its math more evenly and packs it into the prose. BOPE and Kayal put their math into one or two dense pages, as displays that are introduced in words and explained afterwards. Their introduction, framework and experiments pages are almost free of math (0–5%). Our draft never gives the reader a page with little math. It has half as many displays but twice the inline symbols per sentence, four times as many cross-references, and about 120 numbers set in math mode.

---

## 1. How information is presented (top priority)

### 1.1 Where the math goes
- **BOPE.** The introduction has one display, the problem $\max_x g_{true}(f_{true}(x))$ as (1). The framework section (§3) has one display, the probit likelihood. All other displays (10 of 12) are in §3.4–§4.3, the derivation of the method, about 2 pages. The experiments and conclusion have none.
- **Kayal.** The introduction states results as $\tilde O(\cdot)$ inline but explains each symbol in the same sentence. Displays (1)–(17) are all in §2–§4 (pp. 3–7). The experiments have none.
- **Rule.** Keep the introduction, framework and experiments almost free of math. Allow math only where it is the content (the model, the theorems). On experiment pages, write numbers as text, not math (`0.63`, not `$0.63$`), and keep only the headline numbers.

### 1.2 Every display has a lead-in and a "where …" or a sentence of meaning after it
BOPE and Kayal never place a display without a sentence in front of it that says what is coming and why.
- BOPE: "*Following Chu and Ghahramani (2005), we assume that the DM's responses are distributed according to a probit likelihood of the form* [display] *where λ is a hyperparameter … and Φ is the standard normal CDF.*"
- BOPE: "*We define the expected utility of the best option (EUBO),* [display] *where the expectation is over the posterior of the DM utility g at the time the query is chosen.*"
- Kayal: "*An important quantity that appears in the analysis is* [display (2)] *where µ̇ denotes the derivative of the link function µ and κ captures its curvature.*" Kayal then gives a concrete number: "*consider the case where f is bounded within the interval [−5, 5]. In this scenario, κ can become extremely large (> 22028).*"
- Kayal builds from what the reader already knows to what is new: "*Before discussing the case with preference feedback, we briefly review kernel ridge regression in the standard BO setting.*"

**Rule.** Use the pattern *motivating sentence → display → "where …" defining each new symbol → one sentence on what it means*. Each new symbol gets a role in words when it first appears.

### 1.3 Motivate in words before defining
- BOPE: "*To motivate our AF, we ask the following rhetorical question: If we had to offer a single outcome vector y\* ∈ Y to the DM using the available information so far, what would the right choice be? We argue that a sensible choice is …*"
- BOPE replaces a nested-expectation sentence with a **numbered list of steps**: "*…optimal with respect to the following sequence of actions (which constitute one step): 1. Select query … 2. Select design … 3. Obtain reward …*"
- BOPE explains its main strategy with **Figure 1**, not equations: "*Rather than performing preference learning across all possible outcome vectors, which would take many queries, EUBO-f̃ focuses on queries comparing outcomes that are likely to be achievable.*"
- Kayal's algorithm section is written in plain words ("*In each round, pairs of actions are sequentially selected based on the highest uncertainty in their preference*"). The pseudocode sits in an Algorithm box that the text points to once ("*A pseudocode is provided in Algorithm 1*").

### 1.4 Theorems: short statement, framed before, translated after
- BOPE before Theorem 1: "*Fortunately, the following theorem shows that maximizing V is equivalent to maximizing another AF that is easier to optimize.*"
- Theorem 1 itself is two lines: "*If λ = 0, and the posterior mean µ and posterior covariance K are both continuous, then [display] and the left-hand side is non-empty.*"
- After it: "*Thus, the above result shows that, when DM responses occur without error, one can find a maximizer of V by maximizing EUBO instead, which, as we argue below, is a significantly simpler task.*" Then the next result is introduced with "*While this holds for λ = 0 only, the following result shows that …*".
- Proofs are pointed to once, in their own sentence: "*The proofs of Theorems 1 and 2 can be found in the SM §B.*"
- Kayal follows each theorem with **Remarks** that (i) simplify the bound ("*By substituting the value of β, the expression of the regret bound can be simplified to* [display]") and (ii) compare it with prior bounds in a full sentence ("*Our regret bounds also show an O(√Γ(T)) improvement compared to Pásztor et al. (2024)*").

**Rules.**
1. Put only hypotheses and conclusion in the theorem. Move the definitions of β, α, $\bar w$ and so on into the text before it.
2. Precede it with one sentence saying what it shows.
3. Follow it with a paragraph that opens with "Thus," or "This result shows that …", has two or three full sentences, and contains at most two symbols.
4. Do not use the label "*In words:*". BOPE and Kayal write the translation as ordinary prose.

### 1.5 Inline math: one symbol at a time
BOPE's inline math is almost always a single named object ("*the outcome function f_true*", "*the utility function g_true*"). In first mentions the name comes first and the symbol second. Our draft packs expressions into clauses, for example "$\{\sS,\sO\}$-learner", "$\Gamma_y(n)$ and $\Gamma_a(n)$ for the maximal information gains of $n$ duels under the kernels of $g$ (on $\R^m$) and of $a$". **Rule:** at most one new symbol per sentence, at most about three math chunks per sentence, and always say what the symbol is ("the simulator $h$", not just "$h$").

### 1.6 Rewrites of our densest math passages (before → after)
These are suggested rewrites. **Facts are unchanged. Check every claim against the appendix before pasting.**

**(a) 03_theory, opening paragraph.**
Before: "We name a learner by the query types it may use: $\{\sD\}$ is preference-only BO, $\{\sS,\sO\}$ is BOPE, $\{\sS,\sD\}$ uses the simulator and design comparisons, and $\{\sS,\sO,\sD\}$ uses all three. Formal statements, explicit constants and all proofs are in \cref{app:setting,app:main}; \cref{tab:classes} summarizes them."
After: "We compare learners by the kinds of query they may ask. We write S for simulations, O for outcome comparisons and D for design comparisons. Preference-only BO is then a $\{\sD\}$-learner, BOPE is an $\{\sS,\sO\}$-learner, and our method is an $\{\sS,\sD\}$-learner that may also ask outcome comparisons. \Cref{tab:classes} summarizes the results of this section, and \cref{app:main} gives formal statements and proofs."

**(b) 03_theory, the PM-MR paragraph (densest in the paper, about 18 math chunks in 4 sentences).**
Before: "Our upper bound is for PM-MR, a round-batched elimination algorithm (\cref{M:alg:main}). It simulates designs, freezes an outcome predictor $\hat h$, and models both comparison types as duels of one function $F(y,x)=g(y)+a(x)$: an outcome comparison of $(y,y')$ is a duel of $g$, and a design comparison of $(x,x')$ is a duel of $g(\hat h(\cdot))+a(\cdot)$. In each round it asks the pairs with the largest posterior variance among the plausibly optimal designs, then eliminates designs. Write $\Gamma_y(n)$ and $\Gamma_a(n)$ for …"
After:
"We prove our upper bound for an algorithm we call PM-MR, which follows the multi-round structure of \citet{kayal2025bohf}. PM-MR first simulates designs and fits an outcome predictor $\hat h$, which it then keeps fixed. Its key step is to treat both kinds of comparison as noisy duels of a single function,
\begin{equation*} F(y,x) \;=\; g(y) + a(x). \end{equation*}
An outcome comparison of two profiles $y$ and $y'$ compares values of $g$ alone, and a design comparison of $x$ and $x'$ compares values of $g(\hat h(x)) + a(x)$. In each round, PM-MR asks about the pairs of plausibly optimal designs whose comparison is most uncertain. At the end of the round it removes the designs that are unlikely to be optimal (\cref{M:alg:main}).

The bound depends on how hard each unknown function is to learn. As is standard in BO \citep{srinivas2010}, we measure this by the maximal information gain of the corresponding kernel. We write $\Gamma_y(n)$ and $\Gamma_a(n)$ for the information gain of $n$ duels under the kernels of $g$ and $a$, and $\gamma_x$ for that of the kernel of $h$."

**(c) Main theorem: move the definitions out, and translate after.**
Before (after the display): "where $\beta$ is a confidence multiplier ($\beta^2\asymp B^2+\log(|\cX_\mathrm{c}|/\delta)$, $B$ the RKHS norm bound), $\bar w(N_\mathrm{S})$ is the error of $\hat h$ in utility units, and the amplification is $\alpha\lesssim\sqrt{\Gamma_a+\Gamma_y}$. $N_\mathrm{O}=0$ is allowed; the minimum then takes its first term." followed by "\emph{In words:} errors in $g$ and in $a$ are part of one estimated parameter, so they do not amplify each other; only the simulator's error is amplified, and $d$ appears only in that term."
After. Put one sentence before the theorem: "The theorem below bounds the regret of PM-MR by three terms, one for each source of information." Keep β, $\bar w$ and α defined in a "where" clause, but as full words: "where $\beta$ is a confidence multiplier that grows with the RKHS norm bound and with $\log(|\cX_\mathrm{c}|/\delta)$, $\bar w(N_\mathrm{S})$ is the error of $\hat h$ measured in utility, and $\alpha$ is an amplification factor." Then follow the theorem with:
"Thus, the regret has a design term, an outcome term and a simulation term. The first two shrink as the engineer answers more comparisons. The bound holds with no outcome comparisons at all ($N_\mathrm{O}=0$), in which case the outcome term is controlled by design comparisons alone. Because PM-MR estimates $g$ and $a$ as parts of one function, an error in one does not amplify the other. Only the error of the simulator-based predictor is amplified, and $d$ appears only in that term."
(The last clause is kept from the current text. Check that it is meant with or without A7.)

**(d) Corollary paragraph (currently 6 references and about 12 math chunks in 5 sentences).**
Before: "\emph{In words:} the engineer's effort scales with $m$ and $d_a$; $d$ enters only through the simulations, which must make the amplified error of $\hat h$ smaller than $\epsilon/2$ (\cref{M:cor:C1,M:cor:kernels}). Without A7, a design-comparison-only version has a bound that matches a lower bound for every learner in order, up to logarithmic and $d$-dependent factors, only in an idealised regime ($\nu>d$, accurate outcome model); it has no $d$-free guarantee and does not cover our truss experiments (\cref{NH:sec}). On a toy problem the bound exceeds the utility's range at 100--200 comparisons (\cref{M:prop:BI}); it is a statement about scaling."
After:
"This result shows that the engineer's effort grows with the number of outcomes $m$ and the number of hint variables $d_a$, but not with the design dimension $d$. The dimension is paid for in simulations instead, which must make the amplified error of $\hat h$ smaller than $\epsilon/2$.

The result needs the hint (A7). Without it, we can prove a matching bound for a version that asks only design comparisons, but only in an idealised regime with a very smooth kernel and an accurate outcome model (\cref{NH:sec}). This bound depends on $d$ and does not cover our truss experiments. Finally, all our bounds are statements about scaling. On a toy problem the bound exceeds the range of the utility at 100 to 200 comparisons."

**(e) 02_setting, assumptions A1–A7 (run-in list with 4 colons and semicolons).**
After: "Our analysis uses standard assumptions, which we state formally in \cref{app:setting}. The functions $h$, $g$ and $a$ lie in balls of known RKHSs (A1), $g$ is Lipschitz (A2), simulation noise is sub-Gaussian, and comparison answers are independent given the designs (A5). Two assumptions are specific to our setting. First, the utility is additive (A3), and the engineer answers an outcome comparison *ceteris paribus*, that is, with the same $g$ and without letting unmeasured qualities affect the answer (A4). A ceteris paribus question is well posed exactly when the utility is additive (\cref{S:lem:cp}). Second, for our dimension-free result we assume the unmeasured part depends on a known small set $\Ss$ of $d_a \ll d$ variables (A7). In practice this is a hint the engineer can give in one sentence, for example "manufacturability depends only on the three sheet thicknesses". We state results with and without it."
(Keep the A-labels because the theorems cite them. A6 is unused in our results and can move to the appendix.)

**(f) 04_method, "Algorithm." paragraph.**
Before: "Lines 5--12 add an optional outcome stage: outcome comparisons until the trade-off is resolved among plausible maximizers of $g\circ\hat h$, then in place of a design pair whose measured part is less certain than both $\tau_\mathrm{O}$ and its unmeasured part (about 3 of 15 per run at $d=50$). With the stage off the method is \oursSD, our main variant; with it on, \ours, the version frozen for the held-out test …"
After: "\Cref{alg:practical} follows the $\{\sS,\sD\}$ learner of \cref{sec:theory}. It simulates plausibly optimal designs to improve $\hat h$, and it asks the engineer to compare the pair of plausible designs whose comparison is most uncertain. We call this method \oursSD. It is our main variant. The variant \ours\ adds an optional outcome stage (lines 5–12). It first asks outcome comparisons until the trade-off is clear among the designs that look best under the simulator. After that, it asks an outcome comparison instead of a design comparison only when the measured part of the pair is the main source of uncertainty. This happens about 3 times in 15 at $d=50$. We froze \ours\ for the held-out test."

### 1.7 Numbers in results: finding first, at most one number per sentence
BOPE's results paragraphs contain **no performance numbers**. Kayal's contain none either. The numbers BOPE gives describe the setup ("16 initial designs", "25 pairwise comparisons", "10% of the time").
- BOPE: "*Figure 3 shows that in all test functions presented here, BO using EUBO-ζ and EUBO-f̃ consistently achieves the highest utility, only second to the ground truth utility.*"
- BOPE: "*For all PE-based methods, the maximum utilities achieved are not statistically different in both settings, suggesting they are robust to different levels of PE interactivity under our experimental setting.*"

We need numbers, because the pre-registered results are our evidence. Use the BOPE order: **state the finding in words, give the headline number, point to the table, and put the statistics in the table.**

**(g) 05_experiments, "Pre-registered primary test".**
Before: "At $d=50$, \ours\ reaches $0.63$ against $5.33$ for PBO told $\Ss$: $D=+4.70\pm0.15$, positive in all 10 seeds (exact one-sided $p=0.001$) and in all 50 problem--seed pairs (\cref{tab:heldout}). Treating the five problems as units gives $4.70\pm1.43$ (95\% $t$-interval), still above the pre-registered threshold of 1; but the problems share one construction, so they are weaker evidence than five independent problems. The pre-registered slope of $D$ on $\log d$ is $+2.13\pm0.06$ ($p=0.001$): the gap widens with $d$. Post hoc, \oursSD\ does the same ($0.65$; $D_{\rm SD}=+4.68\pm0.16$); the two are level."
After: "Our pre-registered primary test compares \ours\ with preference-only BO at $d=50$, with both methods given the hint. \ours\ reaches a regret of 0.63 noise scales, against 5.33 for preference-only BO. It is better in all 10 seeds and in all 50 problem–seed pairs (one-sided $p=0.001$, \cref{tab:heldout}). The gap also widens with dimension, as the pre-registered test of its slope in $\log d$ confirms. \oursSD, evaluated post hoc, performs the same as \ours. Because the five problems share one lifting construction, they are weaker evidence than five independent problems. Even when we treat each problem as one unit, however, the gap stays above the pre-registered threshold of 1."

**(h) 05_experiments, confirmatory truss study (one 90-word sentence with em-dashes).**
After: "We then ran a pre-registered confirmatory study on fresh seeds. It used the same three trusses and two placements of the unmeasured preference, and the methods were not given the hint. \oursSD\ ended with lower regret than both preference-only baselines after 100 comparisons (Holm $p=0.0027$). Its advantage was 0.94 noise scales over the stronger baseline, and it held in all six cells (\cref{tab:app-trconf-verdicts}). The advantage appears only late. After 20 comparisons the methods are level. It also has a cost, about 196 simulations per run, which preference-only BO does not need. We claim lower regret, not that the method learned $a$. In five of the six cells, some designs that are nearly optimal in measured utility are also nearly optimal overall."

---

## 2. Argument build-up

### 2.1 Section order and what each section does (BOPE)
1. **Introduction** (≈ 1.7 pp.). Motivation, then problem, then why existing approaches fall short, then the idea, then the benefits, then the open question, then Fig. 1, then **Contributions** (3 bullets). **There is no roadmap paragraph.**
2. **Other Related Work** (≈ ⅓ p.), right after the introduction. It covers only what the introduction did not, and ends by saying how the paper builds on its closest work: "*Our work builds on Astudillo and Frazier (2020) and Lin et al. (2020). The former … The present paper formalizes this setup, and provides a principled solution to the problem.*"
3. **BO with Preference Exploration** (framework). Workflow, then models, then *classes* of strategies, then experiment selection. Each piece is introduced in prose with at most one display.
4. **One-Step Optimal PE** (the principled method and theory). Known outcome set, then theorems, then unknown set, then a tractable approximation, then a link back to the heuristic family of §3.3 ("*This perspective leads us to consider …*").
5. **Numerical Experiments.** Problems and utilities, then the three experiment types listed in one paragraph, then the shared implementation, then §5.1–5.3, each a question.
6. **Conclusion.** One summary paragraph, then one future-work paragraph.

**Our order** (Setting → Theory → Method → Experiments → Related → Conclusion) follows the same logic: a framework, a principled analysis, then a practical method. The differences that matter are inside sections. A short related-work section before the setting, as in BOPE, is optional and costs about ⅓ column.

### 2.2 How the BOPE introduction moves (one job per paragraph)
| ¶ | Job | Opening sentence |
|---|---|---|
| 1 | Field and its successes | "*Bayesian optimization (BO) is a sequential experimental design framework for efficient global optimization of black-box functions with expensive or time-consuming evaluations.*" |
| 2 | The specific practical problem | "*This work focuses on a common practical problem faced by decision-makers (DMs) who wish to apply BO to time-consuming experiments with multiple outcomes of interest.*" |
| 3 | Existing approaches, one by one, each with its flaw | "*There are several possible approaches … One approach is … Unfortunately, DMs are often unable to do this … A second approach is MOBO … A third approach …*" |
| 4 | Why the closest approach still falls short | "*However, such an approach would be inefficient in terms of time, experiment resources, and DM attention …*" ends with "*Instead, we might learn more …*" |
| 5 | The idea plus the problem statement (eq. 1) | "*Toward overcoming the drawbacks of the above discussed approaches, we propose …*" |
| 6 | How it works | "*To do so, our framework iterates between two stages …*" |
| 7 | Benefits, counted | "*This approach provides four benefits. First, … Second, … Third, … Finally, …*" |
| 8 | The open question this paper answers | "*This new workflow includes a key challenge unaddressed by prior work: how should preference information be gathered …? Responding to this question, we …*" |
| 9 | Figure 1 in words | "*Figure 1 illustrates one of our proposed PE strategies …*" |
| — | Contributions | three bullets, each starting "*We propose / We develop / We evaluate*", 2 sentences each, **no numbers**. The last says "*demonstrating that PE-based approaches significantly outperform MOBO, PBO, and other natural baselines.*" |

Our introduction compresses paragraphs 2–8 into two paragraphs and moves the results (about 15 numbers) into the contributions. Spread them out as in BOPE. Name each extreme, give its flaw, state the idea, list the benefits, then state the open question.

### 2.3 How sections and subsections open and close
- **Section openers announce the plan in "Here, we …" form.** "*Here, we describe our framework, including the workflow and core models, and introduce key considerations for the design of strategies …*". "*Here we present a principled PE strategy derived using a one-step Bayes optimality analysis. We begin by describing … We then propose … This strategy is not practical for real-time learning, but we provide a faster principled approximation …*"
- **Subsection openers link back.** "*We now describe a PE strategy that formally takes into account …*". "*As in the previous subsection, we derive …*". "*Unsurprisingly, W is quite hard to compute …*"
- **The experiments section opens with scope, then the plan.** "*We evaluate our proposed strategies on real-world and synthetic outcome functions as well as several utility functions.*" Later: "*With these outcome and utility functions, we perform three types of simulation-based experiments. §5.1 considers … §5.2 considers … Finally, §5.3 considers …*"
- **Experiment subsections open with a purpose or a motivation.** "*We first examine how the proposed PE strategies identify design points whose outcomes have high utilities …*". "*DM interruptions are costly in practice. Therefore, we consider the case in which …*"
- **Sections close with an explanation, not a number.** §4 ends "*This variation of EUBO provides a more intuitive interpretation than EUBO-ζ.*" §5.1 ends with a mechanism: "*EUBO-Y0 tends to over-explore outcomes that are not achievable …, leading to models of g that are progressively less accurate …*"

### 2.4 Paragraph openings
Each BOPE paragraph opens with a full **topic sentence that states the paragraph's claim**, often in **≤ 12 words**. Examples: "*This approach provides four benefits.*", "*There is a tradeoff in choosing the bounds of Y.*", "*Maximizing EUBO is easier than V for two reasons.*", "*Figure 2 shows results.*" Paragraphs link to the previous one through "This/These + noun" (21 sentences start with "This"), "Similarly", "In addition", or "Following the previous subsection". **BOPE does not use bold run-in paragraph headings** such as our `\paragraph{…}`. It has only three, all in §3.3 and §5 ("*Acquisition strategies for PE.*"). Our draft has about 25 run-in headings, many phrased as claims or questions. Keep at most a few (for example Problems, Baselines, Protocol) and turn the rest into topic sentences.

### 2.5 Reporting results (BOPE pattern)
1. Setup in a few sentences: what was run, how many comparisons, which metric ("*We plot the true utility of our best guess at the utility-optimal design after every 5 pairwise comparisons.*").
2. "**Figure N shows** results." or "Figure N shows that …". The figure is the subject of the sentence, not a parenthetical at the end.
3. The finding in comparative words ("*at least as well as*", "*competitive but slightly inferior*", "*consistently achieves the highest utility*", "*not statistically different*").
4. The mechanism or interpretation ("*tends to over-explore … leading to …*", "*suggesting they are robust to …*").
Captions say what is plotted and how the CIs are defined: "*Mean utility of designs chosen according to maximum posterior predictive mean after a given number of pairwise comparisons … CIs are ±2 standard errors of the mean across 100 simulation replications.*" Only Fig. 4's caption states a finding, in plain sentences. ICML convention allows a bold claim-title, so keep ours, but keep each to one short clause with no numbers.

---

## 3. Sentence level

### 3.1 Length and voice
- Median of about 22 words. Full clauses only. **No verbless fragments.** Ours has many, for example "*Budget 100 comparisons; 10 seeds (…) or 20 (…); mean regret at 100 comparisons ± one SE; exact Wilcoxon signed-rank tests.*" and "*Ours: \ours, with outcome comparisons; light blue: \oursSD.*"
- BOPE mixes short topic sentences (8–12 words) with long explanatory ones (30–40). There are few sentences under 8 words.
- **First person plural, active voice, about 16 "we" per 1k words**: "We propose", "We develop", "We evaluate", "We consider", "We refer to", "We call the resulting strategy", "We first examine", "We plot", "We observe", "we find that". Passive voice appears only for setup ("*Each PE stage elicits 25 pairwise comparisons*", "*All algorithms are implemented in BoTorch*").
- Our draft makes methods and data the grammatical subject (\ours, PBO, "the floor", "Instead"). Make "we" the subject whenever the sentence reports a choice or an observation.

### 3.2 Punctuation
- **Colons (prose).** Use them only (i) before a list of named items ("*iterates between two stages: preference exploration (PE) and experimentation*", "*three strategies …: random search, BALD, and a novel AF*"), (ii) after "as follows" ("*Our contributions are as follows:*"), or (iii) before a direct question ("*a key challenge unaddressed by prior work: how should preference information be gathered …?*"). **Never** use a colon to join two clauses ("*…: the gap widens with d*"), as a label ("*In words:*", "*notation:*", "*Ours:*", "*Dashed grey:*", "*theory:*"), or as "X: Y" shorthand inside parentheses.
- **Semicolons.** Effectively none. The few prose ones are "*; i.e.,*" before a restatement and one list separator. Split our semicolon-joined clauses into two sentences, or join them with "and", "but", "so" or "while".
- **Parentheses.** Use them for citations, acronym definitions ("*decision-maker (DM)*"), "i.e., …" glosses ("*(i.e., evaluations of f_true)*"), and short qualifiers ("*(potentially noisy)*", "*(or 8 for the vehicle safety problem)*"). Do **not** put results, p-values, counter-results or caveats in parentheses. Ours has about 14 prose asides per 1k words (for example "*(1.25 if also given the unobservable true lift)*", "*(confirmatory, … at 100 comparisons, not 20)*", "*(pre-registered variant: 0.63)*").
- **Dashes.** No em-dashes. En-dashes only in ranges.
- **Lists.** Use bulleted lists only for contributions and numbered lists only for algorithmic steps. Use "(i) … and (ii) …" inline for two options. Never write run-in "(1)… (2)… (8)…" lists of caveats like our Limitations.
- **"i.e."** about 1.5 per 1k and **"e.g."** rarely, both followed by a comma. Ours uses neither.

### 3.3 Hedging (measured, frequent, light)
BOPE per 1k: can 4.8, could 0.8, may 0.5, might 0.3, often 0.7, typically 0.3, likely 0.5, "tends to", "suggesting", "could potentially". Hedges attach to **generalisations and mechanisms**, never to the measured result itself:
- "*This **can** improve prediction relative to PBO.*"
- "*EUBO-Y0 **tends to** over-explore outcomes …*"
- "*…**suggesting** that new information-theoretic PE strategies **could** perform well in the BOPE framework.*"
Ours uses few modals and many verdict words: failed (1.6/1k), passed, collapsed, refuted, confirmatory (1.4), pre-registered (2.7), post hoc (0.9), ahead (4.6), behind (1.1), beat(s) (2.7). BOPE uses **none** of these.

### 3.4 Transitions
BOPE per 1k: while 1.7, thus 1.3, also 1.3, however 0.8, finally 0.7, formally 0.7, instead 0.5, first/second/third enumerations, similarly, additionally, concretely, fortunately/unfortunately/unsurprisingly (once each). They start sentences: "*However, …*", "*Thus, …*", "*Instead, …*", "*Finally, …*", "*To do so, …*", "*Toward overcoming …*", "*Here, …*". Ours links clauses with colons and semicolons and rarely uses these words. Replace each clause-joining colon or semicolon with a transition word or a new sentence.

---

## 4. Word choice

### 4.1 Adjectives and adverbs BOPE uses (count in main text)
efficient/efficiently 7, **novel 5** (every time it names the framework or the AF), **principled 4** ("*a principled PE strategy*", "*a principled solution*"), significantly 3 and significant 1 (about results: "*significantly outperform*", "*rather significant improvements*"), key 3 ("*key challenge*", "*key differences*", "*key considerations*"), real-world 2, practical 2, natural 2 ("*natural baselines*", "*natural mechanism*"), quite 2, rather 2, simple 1, sensible 1, intuitive 1, robust 1, consistently 1, competitive 1, slightly 1, strong 1 ("*a strong and fast baseline*"), straightforward/straightforwardly 2 (for easy extensions, in footnotes).
**BOPE never uses**: substantially, dramatically, greatly (except one "benefit greatly" in a caption), crucially, notably, clearly, remarkably, exactly, badly, collapsed, beat, ahead, behind.

**For us.** Use "principled" for PM-MR and the analysis. "Novel" is acceptable once, for the three-query framework, but **not** for the joint method, which is close to prior hybrids. Use "practical", "natural" and "simple" as BOPE does. Replace "ahead/behind/beat/level" with "lower/higher regret than", "outperforms", "performs at least as well as" and "performs similarly to". Replace "fails badly" and "collapsed" with "performs poorly on" or "has much higher regret on". Use "realistic" at most once.

### 4.2 How claims are worded
Confident verbs for findings: "demonstrate", "show", "outperform", "achieves the highest". The scope is stated in the same sentence ("*in all test functions presented here*", "*under our experimental setting*"). One plain sentence gives a negative result: "*In our experiments, we find that PBO-TS does not achieve the same level of performance as PE AFs.*" There is no apparatus of verdict words.
Our draft states the protocol (pre-registered, confirmatory, post hoc, Holm, refutation) in nearly every results sentence. **Keep the protocol in one Protocol paragraph and in the tables.** In the prose, flag only the exceptions ("evaluated post hoc"), once each.

### 4.3 Terms and abbreviations
BOPE defines a term in parentheses at first use, then uses the abbreviation throughout: "*decision-makers (DMs)*", "*multi-objective BO (MOBO)*", "*We broadly refer to these methods as preferential BO (PBO)*", "*We refer to the pair of outcome vectors presented to the DM as a query and to the DM's answer as the response*", "*We call the resulting PE strategy EUBO-ζ*". Naming is **"We call/refer to … as …"**, with the term **after** the description.
For us: define "noise scale", "hint", "lifted problem", "two-phase schedule (BtR)" and "PM-MR" once each, with "We call …". Use one term per concept: pick either "told the hint" or "given the hint", and either "preference-only BO" or "PBO". Avoid jargon participles ("told $\Ss$", "not told").

### 4.4 How limitations are phrased
BOPE never has a Limitations list. Each limitation appears **where it applies, as a scoping sentence with its reason**:
- "*Since the focus of our work is on PE strategies, we restrict our attention to a single experiment selection strategy.*"
- "*To support our analysis, here we assume that evaluations of the outcome function are noise-free.*"
- "*This strategy is not practical for real-time learning, but we provide a faster principled approximation …*"
- Footnote: "*For simplicity we consider pairwise comparisons, but generalizing BOPE to other comparisons is straightforward.*"
- The conclusion turns limitations into future work: "*Real-time performance was enabled by approximate versions of the preference model … State-of-the-art models … could potentially improve PE sample complexity while still supporting real-time interaction.*"
**For us**: ICML expects a Limitations section, so keep the heading, but write it as 4–6 prose sentences that each give the limitation, its reason, and its consequence or the next step. Put each limitation that is local to one result next to that result. Move the full list to `app:exp-protocol`.

---

## 5. Fifteen most important differences, each with a rewrite from our current text

1. **Clause-joining colons.** "*Our thesis is about information: use the simulator for $h$ and design comparisons for $a$.*" → "*Our central idea is to use each source of information for what it measures best. We use the simulator to learn $h$, and design comparisons to learn $a$.*"
2. **Semicolon chains.** "*A run at $d=50$ takes about 150 simulations and 9 minutes (PBO: 1 minute).*" and "*Outcome comparisons are not the source at $d=50$ ($0.02\pm0.08$).*" → "*At $d=50$, a run of our method takes about 150 simulations and 9 minutes, while preference-only BO takes 1 minute.*" and "*At $d=50$, outcome comparisons contribute almost nothing to this gain.*"
3. **"In words:" labels.** Delete them. Start the paragraph with "*Thus, …*" or "*This result shows that …*" (§1.4, rewrite c).
4. **Few "we" sentences.** "*The method was developed on lifted RE37 only and frozen.*" → "*We developed the method on lifted RE37 only and then froze it.*"
5. **Results in parentheses.** "*…reaches regret $0.65$ noise scales (pre-registered \ours: $0.63$) against $1.45$ for the two-phase schedule and $5.33$ for preference-only BO told the hint ($1.25$ if also given the true lift, which no method observes).*" → "*At $d=50$, our method reaches a regret of 0.65 noise scales, compared with 1.45 for the two-phase schedule and 5.33 for preference-only BO with the hint.*" Put the variant and the oracle in the table.
6. **Numbers in the abstract and contributions.** The BOPE abstract has 4 sentences, about 110 words and **no numbers**. Ours is about 270 words with about 15 numbers. → Keep one number at most. For example: "*On five held-out problems lifted to $d=50$, our method reaches several times lower regret than preference-only BO after 100 comparisons.*" (Check "several times" against 0.65 vs 5.33.)
7. **Contribution bullets carry results.** Our bullets 4 and 5 are each about 90 words with 10 or more numbers. → BOPE form: "*We evaluate our framework on lifted engineering problems with up to 50 design variables and on truss design problems with up to 120, demonstrating that instances of the framework outperform both preference-only BO and BOPE in high dimensions.*"
8. **Run-in headings phrased as claims or questions.** "*\paragraph{How much of this needs our method?} A plain two-phase pipeline told $\Ss$ (BtR: …) reaches $1.45$, recovering most of the gap.*" → "*We next ask how much of this gain requires our joint model. A simple two-phase schedule, which we call BOPE-then-refine (BtR), first runs BOPE for 20 outcome comparisons and then asks 80 design comparisons with the learned trade-off fixed. BtR recovers most of the gap, with a regret of 1.45.*"
9. **Figure referenced at the end in parentheses.** "*…the best preference-only arm rises on all five problems (\cref{fig:heldout}).*" → "*\Cref{fig:heldout} shows that without a simulator, regret rises with $d$ on all five problems.*"
10. **Sports verbs** (ahead, behind, beat, level, collapsed). "*\oursSD\ ended ahead of the guessed-trade-off simulator hybrid after 100 comparisons, by $4.15\pm0.49$ noise scales*" → "*After 100 comparisons, \oursSD\ has lower regret than the hybrid with a guessed trade-off.*" Put the difference and $p$ in \cref{tab:app-…}.
11. **Protocol words in every sentence.** "*In a pre-registered breadth study (24 tasks on 8 problems at native $d$), an earlier version of our method beats BOPE by $10.26$ noise scales (95\% interval $[8.26,12.27]$) at 100 comparisons, on 8 of 8 problems.*" → "*We first test whether design comparisons are needed. On 24 tasks from eight problems, an earlier version of our method has much lower regret than BOPE on every problem. The gap matches the cost of ignoring $a$, which we fixed at 10 noise scales by construction.*"
12. **Verbless fragments.** "*Budget 100 comparisons; 10 seeds (held-out, first truss study) or 20 (breadth, later truss studies); mean regret at 100 comparisons $\pm$ one SE; exact Wilcoxon signed-rank tests.*" → "*Each run has a budget of 100 comparisons. We report mean regret after 100 comparisons with one standard error over 10 or 20 seeds, and we test differences with exact Wilcoxon signed-rank tests.*"
13. **Too many cross-references per sentence** (22 per 1k against 4.8). "*Outcome comparisons only move effort between question types, so our method, \oursSD\ (\cref{sec:method}), uses the simulator and design comparisons; \ours\ adds optional outcome comparisons.*" → "*Outcome comparisons only move effort from one question type to another. Our main method therefore uses only the simulator and design comparisons.*" Cite a section once per paragraph at most.
14. **Limitations as a numbered run-in list.** "*(1)~The engineer is simulated. (2)~The unmeasured part is mostly one synthetic bump. (3)~…*" → "*Our study has several limitations. Because the engineer is simulated, we have not measured how real engineers answer outcome and design comparisons. In most tasks the unmeasured part is a single synthetic bump, so the results show what the method can learn rather than what real unmeasured qualities look like. Our bounds are asymptotic and cover PM-MR rather than the practical method, so they describe scaling rather than predict regret at our budgets.*"
15. **Defining terms by shorthand instead of "We call …".** "*\textbf{Learned first} (BOPE, then refine): BOPE runs for 20 outcome comparisons; its $\hat g$ is then frozen and used as the proxy for 80 design comparisons.*" → "*A second instance learns the trade-off first. It runs BOPE for 20 outcome comparisons, then fixes the learned trade-off and uses it as the proxy for 80 design comparisons. We call this two-phase schedule BOPE-then-refine (BtR).*"

Also: in the introduction, set up the extremes in BOPE's way ("*One approach is … Unfortunately, … A second approach is … However, …*") instead of "*Preferential BO covers the two ends of this spectrum. Preference exploration (BOPE; \citealp{lin2022bope}) assumes everything is measured ($a\equiv0$): it simulates …*". Rewrite: "*There are two existing approaches to this problem. The first, preference exploration (BOPE; Lin et al., 2022), assumes that everything the engineer cares about is simulated. It simulates designs and asks the engineer to compare outcome profiles, but never whole designs. The second, preference-only BO, assumes that nothing is simulated. It asks the engineer to compare designs directly and never uses the simulator.*"

---

## 6. Editor's checklist (apply in order)

**Math presentation**
1. No math on experiment pages except $d$, $m$, $a$, $g$, $h$ and method macros. Write numbers as plain text, not `$…$`.
2. Each display has a lead-in sentence and a "where …" clause defining every new symbol in words.
3. At most one new symbol per sentence, and at most about three math chunks per sentence. Name the object before the symbol ("the simulator $h$").
4. Theorem statements contain hypotheses and conclusion only. Define their quantities in the text before them.
5. Introduce each theorem with one sentence saying what it shows. Follow it with "Thus, …" and 2–3 plain sentences. No "In words:".
6. Point to proofs once per subsection ("Proofs are in Appendix B."), not in every theorem title.
7. Replace a compound inline formula with a display, a figure or a numbered step list (BOPE's 1–2–3 list).

**Argument**
8. Every paragraph opens with a topic sentence that states its claim. Turn run-in `\paragraph{}` claim or question headings into such sentences. Keep at most four run-in headings in the main text.
9. Section openers say "Here, we …" followed by a plan of two or three sentences. Subsection openers link back ("As in …", "We now …").
10. Introduction: one job per paragraph (§2.2). Compare the extremes with "One approach … A second approach …". Count the benefits ("This provides three benefits. First, …").
11. Contributions: 3–4 bullets, each starting "We propose/prove/develop/evaluate", at most 2 sentences, at most one number.
12. Results: setup, then "Figure/Table N shows that …", then the finding in words, then at most one headline number, then the mechanism. Uncertainty, p-values and seeds go in tables.
13. Keep the protocol (pre-registration, Holm, refutation criteria) in one Protocol paragraph and the tables. Flag exceptions once ("evaluated post hoc").
14. Limitations: scoping sentences next to each result, plus a short prose paragraph that ends with future work. No numbered list.

**Sentences**
15. No verbless fragments. Every sentence has a subject and a verb.
16. Write "we" as the subject for choices and observations. Use the passive only for setup.
17. Use colons only before a list, after "as follows", or before a question. Never use a colon to join clauses or as a label.
18. Use semicolons only in "; i.e.," and in lists with internal commas. Otherwise split the sentence.
19. Use parentheses only for citations, acronyms, "i.e.," glosses and qualifiers of 1–4 words. Never put results or caveats in parentheses.
20. No em-dashes.
21. Start about every fifth sentence with a transition (However, Thus, Instead, Finally, Similarly, To do so, While).

**Words**
22. Replace ahead/behind/beat/level/collapsed/fails badly with lower/higher regret, outperforms, performs at least as well as, performs similarly to, performs poorly on.
23. Hedge generalisations (can, may, tends to, suggests) but not measured results. Use "principled" for the analysis, "novel" at most once, and avoid substantially, dramatically, crucially, notably and clearly.
24. Define each term once with "We call/refer to … as …", then use it unchanged (one name per concept).
25. At most one cross-reference per sentence, and on average no more than about one per 125 words.

**Target numbers (main text, per 1,000 words)**

| | BOPE | Now | Target |
|---|---|---|---|
| Colons (prose) | ≈ 2.2 | 13.4 | **≤ 3** |
| Semicolons (prose) | ≈ 0.7 | 16.3 | **≤ 1.5** |
| Prose parenthetical asides | 2.5 | 13.9 | **≤ 4** |
| All parentheses incl. citations | 37.5 | 34.4 without citations (with citations not measured) | ≤ 38 |
| "we" | 15.7 | 4.0 | **12–16** |
| "our/ours" | 5.2 | 8.3 | ≤ 6 |
| Cross-references | 4.8 | 22.0 | **≤ 8** |
| Inline-math chunks per 100 words (theory pages / experiment pages) | 8.7 / 4.6 | 11.9 / 9.2 | **≤ 8 / ≤ 4** |
| Display equations per page (whole main text) | 1.5 | 0.5 | 1–2, concentrated in §2–4 |
| Median / mean sentence length | 22 / 26 | 20 / 22.6 | **21–24 / 23–26** |
| Sentences > 35 words | 18%¹ | 14% | ≤ 15% |
| Sentences < 12 words | 13% | 20% | ≤ 15% |
| Em-dashes | 0 | 1 | 0 |

To re-measure after editing, run `python measure.py` and `python chunks.py <main.pdf> 2,3,4` / `5,6,7,8` from the scratchpad `style/` directory. Copy them somewhere durable first if needed.
