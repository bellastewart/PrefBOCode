# 78 — Style pass (BOPE style, ml-paper-writing-style skill), 2026-12-01

Scope. Main text (`main.tex` abstract, sections 01–07) and the experiment appendix (`app_experiments.tex`,
`app_effort.tex`, `app_truss.tex`, `app_truss_conf.tex`, `app_embed.tex`, `app_truss_simb.tex`). Theory appendix
files (`app_overview`, `app_theory_*`, `macros_theory`) and the theory "Limitations of the analysis" block in
`main.tex` were not touched. Figures were not touched.

Originals: `paper_work/style_before/` (main.tex, sections, `main_before.pdf`; `05_experiments_draft1.tex` is my
intermediate draft before the coordinator's cut instructions).
Build: `icml/build_style/main.pdf` (TeX Live 2024 latexmk), 26 pages, **0 undefined references**. Main text ends on
p. 8 (Impact Statement starts on p. 8, col. 2). Renders: `renders_style/style_p1..p9.png` (before: `before_p*.png`).
Remaining overfull boxes: eq. (2) by 1.4 pt and `tab:app-settings` by 56 pt (both pre-existing, not changed).

Scripts: `notes/78_measure.py <icml_dir>` (prose metrics, source-based), `notes/78_chunks.py <pdf> <pages>`
(PDF inline-math density, copied from the notes/77 scratch dir), `notes/78_numlog.py <before> <after>` (number log).

## 1. Metrics (main text: abstract + §1–7; floats and displays excluded from prose counts)

| Metric | Before | After | Target |
|---|---|---|---|
| Prose words | 4,336 | 4,548 | — |
| Sentences | 211 | 234 | — |
| Median / mean sentence length | 18 / 21.0 | 18.5 / 19.7 | 21–24 / 23–26 (**missed**) |
| Sentences > 35 words | 12% | 4% | ≤ 15% |
| Sentences < 12 words | 27% | 18% | ≤ 15% (**missed**, see note) |
| Colons per 1k (prose) | 13.6 (59) | 0.0 (0) | ≤ 3 |
| Semicolons per 1k (prose) | 15.9 (69) | 0.2 (1) | ≤ 1.5 |
| Parenthetical asides per 1k | 12.5 (54) | 0.2 (1) | ≤ 4 |
| All "(" per 1k (citations/refs stripped) | 33.9 | 8.4 | ≤ 38 |
| Em-dashes | 2 | 0 | 0 |
| "we" per 1k | 3.9 | 13.9 | 12–16 |
| "our/ours" per 1k | 8.3 | 4.0 | ≤ 6 |
| Sentences starting "We" | 4% | 13% | ≥ 10% |
| Cross-references per 1k | 15.2 (66 \cref) | 9.2 (42) | ≤ 8 (**slightly over**; 12 of the 42 are appendix pointers in theorem titles, prose-only 6.6) |
| Display equations | 4 | 7 | 1–2/page in §2–4 |
| Inline math / 100 words, setting–theory–method (source) | 9.1 | 7.1 | ≤ 8 |
| Inline math / 100 words, experiments (source) | 8.1 | 4.3 | ≤ 4 (slightly over: ± uncertainties kept in math) |
| Number-only math chunks, experiments (source) | 65 | 12 | — |
| PDF chunks.py pp. 2–4 | 11.3 /100w | 7.0 | ≤ 8 |
| PDF chunks.py pp. 5–8 | 7.2 /100w | 5.8 | ≤ 4 (counts the method page 5 and Table 3 headers) |

Note on short sentences: the sentence splitter counts run-in headings and theorem titles as sentences
("Proof idea.", "Choice of query schedule.", "Theorem 3.1 (...) Assume A1–A5."); about a third of the 18% are
these. Median length stays at 18 because many BOPE-style short topic sentences were added; I merged ~20 short
sentences but did not pad further.

## 2. Change log

### Structure and story (coordinator / user instructions)
- One story in the main text: both extremes fail → framework + theory → pre-registered held-out evidence →
  trusses → practical guidance. Cut from the main text: "Small problems and named baselines" subsection,
  lifted no-hint selection narrative (one sentence kept), BtR-40 arm, Theiner/BOAP numbers, H3 (Theiner on
  trusses), 20-comparison truss values, \ours-as-reference on trusses, matched-vs-stronger PBO split, Limitations
  numbered list, protocol detail (now one "Evaluation protocol" paragraph).
- Kept, once and neutrally: hint-given truss failure (one paragraph incl. "not reliably better"), lead over
  guessed hybrid comes from the 120-bar truss, "holds at 100 not 20", 196 simulations, "do not claim learned a",
  recorded selection of the primary test, oracle hybrid lower, BtR strongest on trusses.

### Headings (user: plain BOPE headings)
| Before | After |
|---|---|
| §3 What Each Kind of Information Buys | Theoretical Analysis |
| (new) | 3.1 Overview, with run-in claims "Simulations and outcome comparisons do not reveal a." / "Without a simulator, effort grows with d." / "With a simulator, human effort does not depend on d." |
| Each extreme has a failure mode | Lower Bounds for Single-Source Learning |
| Using both sources removes d from human effort | Regret Bound with a Simulator and Design Comparisons |
| What outcome comparisons are for | The Role of Outcome Comparisons |
| \paragraph Joint model / Algorithm / A family of hybrids (§4) | topic sentences, no run-in headings |
| \paragraph Assumptions / What can be identified (§2) | topic sentences |
| 5.1 Setup | Experimental Setup (run-ins: Problems, Baselines, Evaluation protocol) |
| 5.2 Both extremes fail | Comparison with BOPE and Preference-Only BO |
| 5.3 Held-out problems at high dimension | Held-Out Lifted Problems |
| 5.4 What drives the gain | Ablation Study |
| 5.5 Small problems and named baselines | cut (content to app. "Other checks"/"Named methods") |
| 5.6 Natural trusses | Truss Design Problems |
| \paragraph Which schedule within the framework is best. | Choice of query schedule. |
| run-ins "Pre-registered primary test", "Without the hint", "Human effort against d", "The simulator and the hint interact", "How much of this needs our method?", "Is knowing the lift subspace enough?", "Hybrids that fix the trade-off", "First study…", "Confirmatory study…: passed/failed", "Simple simulator baselines" | removed (topic sentences) |
| app. "Origin." / "Origin and registration." / "Reading." | "Motivation." / "Motivation and registration." / "Discussion." |
| app. "Learned embedding and HeSBO (secondary)" | "Secondary arms." |

### Theory presentation (§3)
- Section intro says what it answers; Overview subsection before any statement; "Proof idea." paragraphs after
  Thms 3.1, 3.2, 3.3 and Prop 3.5 (checked against app_theory_setting/main current versions); "Thus, …"
  paragraphs replace every "In words:". F(y,x)=g(y)+a(x) and the Cor 3.4 effort bound are now displays.
- No mechanism figure added (figures are the coordinator's).
- **Theorem-statement edits (meaning unchanged; please verify):**
  - Thm 3.3: display re-laid out as three lines `β√(Γa/ND) + β·min{…} + α w̄(NS)` (was `β[ … + … ] + α w̄` with
    underbraces "design/outcome/simulation"); "the recommendation of PM-MR" → "the recommendation x̂ of PM-MR";
    "(β²≍B²+log(|Xc|/δ), B the RKHS norm bound)" → "with β²≍B²+log(|Xc|/δ) for the RKHS norm bound B"; "the
    amplification is α≲√(Γa+Γy)" → "α≲√(Γa+Γy) is an amplification factor"; "N_O=0 is allowed; the minimum then
    takes its first term." → "The bound allows N_O=0, in which case the minimum takes its first term."
  - Cor 3.4: effort formula moved to a display; "on the d_a hint variables" → "on the d_a relevant variables";
    "does not depend on d; after burn-in" → "does not depend on d, and after burn-in".
  - Thms 3.1, 3.2, Prop 3.5: verbatim.
  - Assumptions A1–A7 (§2): rewritten as prose, all clauses kept (A1 incl. outcome region; A4 incl. same g /
    hypothetical profiles / no leakage; A5 incl. time-invariance; A6 kept as one clause). A7 display
    `a(x)=ã(x_J), d_a=|J|≪d` with "where the index set J is known".
- Table 1 caption: semicolon list → sentences; added "The BOPE row with a≡0 is Suppl. Cor. S2.13." (theory review
  notes/79 finding 21). Finding 22 was "OK", nothing to apply.
- Main-text labels kept (`thm:floor-informal`, `thm:lower-informal`, `thm:main-informal`, `cor:effort-informal`,
  `prop:realloc-informal`, all `sec:exp-*`); new label `sec:theory-overview`. No \cref to removed labels remains
  (0 undefined refs).


### Algorithm 1 (user: too many ifs)
Main-text Algorithm 1 now shows only the \oursSD\ loop (6 lines, no IF blocks): initial 2(d+1) simulations
and fit ĥ; loop: fit joint model and plausible set M; compare the most uncertain pair in M; every second step
simulate the design in M most uncertain because of ĥ and refit; output argmax posterior mean. The SD-specific
details (width ω, candidate pool = random pool + seen designs + local maximizers, multi-start L-BFGS) are in
two sentences after the box. The full box with the outcome stage (\ours) moved verbatim to app C.1 as
`alg:full` (prints as Algorithm 3, since PM-MR is Algorithm 2); its internal "line 7" reference is unchanged
because the box is verbatim. The main text no longer cites line numbers ("lines 5–12" removed).

### Table 2 (user: "too much text")
Replaced by a 3-row grid: Setting | Theory (✓/×) | Best instance | Best vs PBO.
Rows: Lifted, J known, ✓, joint (ours), 0.63 vs 5.33 · Lifted, J unknown, ×, proxy hybrid, 2.59 vs 5.91 ·
Trusses, J unknown, ×, BtR, 3.60 vs 5.63. Caption (2 sentences) starts with the finding and says oracle references
are excluded. The "Trusses, hint given" row was dropped because it cannot be stated in a few words as a
best-instance row; its point stays in the truss prose. 5.63 = "earlier PBO" (the stronger, registered PBO
comparator) from tab:app-simb-cells; 3.60 = B2 BtR mean there. The no-hint lifted \oursSD value "+1.54" is no
longer in the paper (side result).

### Baselines (user: cut)
| Baseline | Where it went |
|---|---|
| BOAP | main text cut; app_experiments "Named methods", one sentence ("about 17 higher at d=50"). Small-problem "at least 10" clause removed. |
| Theiner et al. AR1 | main text: cited only in §4 (proxy hybrid adapts it) and §6; app_experiments "Named methods", one sentence (1.77±0.17, interval includes zero, 30/50 trace failures). Truss B3/R2 rows removed from tab:app-simb-cells (B3 13.99 etc., R2 9.45 cells); H3 row kept in tab:app-simb-verdicts because it is a registered test that the registration requires to be reported; its registered sentence is quoted verbatim in app C.7; R2's 9.45 survives in the registered references quote. |
| R3 (BO on simulated outcomes, no human) | cells-table row removed; value 9.31 remains in the registered references quote. |
| Frozen-set workflows (MOBO / BOPE / random, then pick) | one sentence in app C.2. Prediction-table row "BOPE-then-pick" kept (registered prediction). |
| PBO-EUBO (BoTorch) | sentence cut. |
| Learned-embedding PBO, HeSBO | app_embed "Secondary arms.", one sentence each (registered quote of the 4.69 result kept verbatim); REMBO/ALEBO/BAxUS "not run" clause cut. |
| BtR with 40 outcome comparisons | Table 3 row and main sentence cut; one sentence in app C.2 (1.27, narrows to 0.64±0.14). |
| Matched vs stronger PBO | main text says "preference-only BO" with the stronger comparator's number (0.94±0.27); both variants named once in app C.5 ("matched … with our settings, stronger … the earlier PBO variant"). |
| Kept in main: PBO given J, BOPE, BtR, proxy+residual guessed g, proxy true g (oracle), PBO given true W (oracle). |
| **Figures 2 and 3 still draw cut/renamed arms** (Fig. 2: "Ours without outcome comparisons", BOPE, proxy oracle, "Preference-only BO, no hint"; legends say "hint J"/"told J"). Figures are yours. |

### Pre-registered sentences
The main text now paraphrases them; exact copies are quoted in the appendix:
- app_truss_conf "Results": P-pass sentence (as it stood in the main text, with "(20 seeds)" and "noise scales"),
  the M4 "Told the members, … not reliably ahead …" sentence and "The told-J thesis is not supported on the
  trusses." Footnote added at this first quotation: "The registrations call the relevant variables the hint,
  and write 'told' for 'given'."
- app_truss_simb new "Registered sentences": H1 SD-better (+ its second sentence), oracle clause A, H2 SD-worse,
  H3 SD-better, combined sentence — verbatim as they stood in the main text.
- Already verbatim before: embedding P1/P3/S1 (app_embed), registered references (app_truss_simb).
- Main text keeps the M4 point as "Given the relevant variables, the joint methods were not reliably better
  than PBO given the same variables, in either the first or the confirmatory truss study. The result for known
  relevant variables is therefore not supported on the trusses."

### Rename "hint" → "relevant variables" (coordinator)
Defined once in §2: "We call J the relevant variables of a." Also in the abstract and intro. Arms "told J" →
"given J"/"given the relevant variables" in main text and experiment appendix (outside quotes; 46 replacements in
the appendix by regex outside ``…''). Remaining occurrences of "hint" in all .tex files: §3 below.

### Tics removed
All "In words:", "buys", "pays for", "price", "key", "exactly", rhetorical questions, ahead/behind/beat/collapsed
(outside registered quotes), colon labels, semicolon chains, em-dashes (outside the registered P-pass quote).
Section-5 grep of the skill re-run: remaining hits are only inside registered quotes, the two quoted engineer
questions in §2, and "told h, g and a⋆" in Thm 3.1 (statement).

### Claims I softened or qualified (check)
- Limitations: "the hint did not help, because the outcome model was less accurate" → "on the trusses, where the
  outcome model was less accurate, knowing them did not help" (no causal claim; original said "untested").
- Truss ĥ error: marked "In a post hoc check".
- Intro/Table 2/§5.6: "best/lowest regret" now "without oracle information" (oracle proxy reaches 0.36).
- Limitations mention 290 simulations at d=120 no longer (only "about 150 at d=50").


## 5. Table width check (user: no overlap in two-column layout)
Build log after the fix: **no Overfull \hbox anywhere** (eq. (2) spacing tightened from `\ \ ` to `\;`).
All table pages rendered (renders_style/style_p5,6 main; p11–26 appendix checked at 80 dpi) — no overlap with
the other column, margin line numbers, captions or floats.

| Table | File | Env | Width check |
|---|---|---|---|
| 1 learner classes | 03_theory | table (column) | fits; caption sentences |
| 2 where theory applies | 05_experiments | table (column) | redesigned 4 short columns, `J known/unknown`; was overflowing into col. 2 (9.7 pt after rename), now fits |
| 3 factorial | 05_experiments | table (column) | fits (overlap seen earlier was Table 2 running into it) |
| 4 notation, 5–6 theory | app_overview / app_theory_* | not mine | no overfull in log |
| 7 settings | app_experiments | table (one-column appendix) | was 56 pt over the margin; now `p{5.6}p{5.4}p{4.6}cm` |
| 8 predictions, 9 held-out | app_experiments | table | fit |
| 10 effort | app_effort | table | fits |
| 11 truss verdicts | app_truss | table | fits |
| 12 truss results | app_truss | table | was `\resizebox` (scaled below 8 pt); now natural \footnotesize with medians stacked under mean±SE (`\shortstack`), fits |
| 13 trconf verdicts | app_truss_conf | table | fits |
| 14 simb verdicts, 15 simb cells | app_truss_simb | table | fit (B3/R2/R3 rows removed) |

## 3. Remaining "hint" occurrences (grep -n -i hint sections/*.tex main.tex)
```
sections/app_effort.tex:45:\cref{NH:rem:hintfloor}, which is not logged, we use the RMSE of $\hat h$ on 512 Sobol designs.
sections/app_overview.tex:19:No hint (\cref{sec:theory}) & \cref{NH:prop:split,NH:prop:const} \\
sections/app_overview.tex:29:\caption{Notation of the main text (\cref{sec:setting}). In the theory appendices the hint set $\Ss$ is written $\sA$ and $s=1$.}
sections/app_overview.tex:42:$\Ss\subseteq\{1,\dots,d\}$ & hint set: variables $a$ depends on; $d_a=|\Ss|$ \\
main.tex:83:\newcommand{\Ss}{\mathcal{J}}   % known index set (``hint set'') of the unmeasured part (= \sA in the appendix)
main.tex:159:\input{sections/app_theory_nohint}
main.tex:163:experimental budgets (\cref{M:prop:BI}), so they describe scaling only. Without the hint, the
sections/app_truss_conf.tex:52:written as ``noise scales''), they read verbatim as follows.\footnote{The registrations call the relevant variables the hint, and
sections/app_theory_setting.tex:188:\item if the kernel of $a$ is Mat\'ern-$\nu_a$ on the $d_a$ hinted variables, every learner needs
sections/app_theory_setting.tex:198:which is why $\max\{\nu_y,1\}$ appears. For (c) the needles are hidden in $a$ on the hinted variables,
sections/app_theory_nohint.tex:2:\subsection{Without the hint}\label{NH:sec}
sections/app_theory_nohint.tex:7:\paragraph{The analysis does not need the hint.} Without outcome comparisons, the proof of
sections/app_theory_nohint.tex:34:\begin{proposition}[Without the hint, no learner removes $d$ from the exponent; \supp{Prop.~S2.34}]\label{NH:prop:const}
sections/app_theory_nohint.tex:40:\item \emph{(PM-MR, no hint.)} Assume a polynomial information-gain bound for $k_0$ and $\ky$
sections/app_theory_nohint.tex:68:treated as hinted, and of \cref{S:thm:sep}(ii). So without the hint, (i) and (ii) agree in the exponent
sections/app_theory_nohint.tex:72:\begin{remark}[A floor of the bound under the hint]\label{NH:rem:hintfloor}
sections/app_theory_nohint.tex:73:Under A7 every function in the RKHS of $a$ is constant when the hinted variables are fixed. So every
sections/app_theory_nohint.tex:75:$U-g'\circ\hhat$ between designs that share the hinted variables, minimised over admissible $g'$, and the bound keeps at least twice this
sections/app_theory_main.tex:236:predicted outcomes and the $d_a$ hinted variables only (for kernels whose kernel distance is
sections/app_theory_main.tex:261:kernel for $a$ on the $d_a$ hinted variables with $\nu_a>d_a$ (with Lipschitz kernel distances and the
```
Mine: `app_effort.tex:45` is the label `NH:rem:hintfloor` (not text); `app_truss_conf` footnote is intended;
`main.tex:83` is a comment; `main.tex:163` is the theory "Limitations of the analysis" block (not mine). All
others are in theory files.

## 4. Number log (every main-text sentence with a number, before → best-matching after)
Generated by `78_numlog.py style_before icml`. "(cut)" = no after-sentence shares a number. Last column: numbers of
that sentence that no longer occur anywhere in the main text, with the experiment-appendix files where they still
occur ("removed" = nowhere; -20/-34/-200 are parser artefacts of the ranges 10–20, 14–34, 100–200, which remain).
Numbers new to the main text: 5.63 (Table 2, from tab:app-simb-cells); none invented. Genuinely removed from the
whole paper: +1.54 (lifted no-hint \oursSD test), 290 (simulations at d=120), and the cut table rows listed in §2.

| # | Before | After (best match) | Numbers no longer in main text (where they are now) |
|---|---|---|---|
| 1 | On five held-out problems lifted to $d=50$ with a synthetic unmeasured quality, told the hint, its regret after 100 comparisons is 0.65 noise scales (pre-registered variant: 0.63) against 1.45 for BOPE-then-refine, a two-phase instance of the framework, and 5.33 for preference-only BO told the hint (1.25 if also given the unobservable true lift). | Given the relevant variables, our joint method reaches a regret of 0.65 noise scales on five held-out problems lifted to $d=50$ with a synthetic unmeasured quality, against 5.33 for preference-only BO given the same variables. |  |
| 2 | On natural trusses ($d=25$--$120$), not told the hint (outside our bound), \oursSD\ beat preference-only BO (confirmatory, $0.94\pm0.27$ against the stronger at 100 comparisons, not 20) and a guessed-trade-off hybrid (mostly on one truss), and the two-phase BOPE-then-refine was ahead of it by $1.10\pm0.23$ (pre-registered); the hint did not help there. | In a pre-registered confirmatory study on fresh seeds, it had lower regret after 100 comparisons, by $0.94\pm0.27$ noise scales over 20 seeds with Holm $p=0.0027$, and the advantage is positive in all 6 cells. |  |
| 3 | \begin{figure}[t] \centering \figslot{figures/fig1_concept.pdf}{\columnwidth}{4cm} \vskip -0.05in \caption{\textbf{A method that sees only the simulator optimizes the wrong thing.} The heatmap in (a) shows the engineer's trade-off $g$ over two measured outcomes, and the blue line encloses the outcomes the simulator can reach. | \begin{figure}[t] \centering \figslot{figures/fig1_concept.pdf}{\columnwidth}{5cm} \vskip -0.05in \caption{\textbf{A method that sees only the simulator optimizes the wrong thing.} The figure follows a line through the design space of the RE37 problem that passes through two designs. |  |
| 4 | The diamond maximizes the measured part alone and has regret 10 noise scales, while the star is the true optimum. | The simulated engineer answers with Bradley--Terry noise, with $s$ set so that random pairs among the top 10\% of designs are answered wrongly 30\% of the time. |  |
| 5 | Colours span the top 30 (a) and 15 (b) noise scales, and lower values are white.} \vskip -0.1in \end{figure} Both extremes fail in the realistic middle, for different reasons. | Target 2 gives \oursSD\ the flattest median, and at targets 1 and 3 it rises (30 $\to$ 60, 20 $\to$ 40; ).} \vskip -0.1in \end{figure} The pre-registered primary test compares \ours\ with PBO at $d=50$ on five held-out problems, with both methods given the relevant variables. |  |
| 6 | Our contributions are: \begin{itemize}[leftmargin=1.2em,itemsep=1pt,topsep=2pt] \item \textbf{A three-query framework} (): simulations, outcome comparisons and design comparisons for a partially measurable preference. | \begin{itemize}[leftmargin=1.2em,itemsep=1pt,topsep=2pt] \item We propose a \textbf{three-query framework} of simulations, outcome comparisons and design comparisons. |  |
| 7 | On five held-out problems embedded in $d=50$, with a synthetic unmeasured part, \oursSD\ reaches regret $0.65$ noise scales (pre-registered \ours: $0.63$) against $1.45$ for the two-phase schedule and $5.33$ for preference-only BO told the hint ($1.25$ if also given the true lift, which no method observes). | Given the relevant variables, our joint method reaches a regret of 0.65 noise scales on five held-out problems lifted to $d=50$ with a synthetic unmeasured quality, against 5.33 for preference-only BO given the same variables. |  |
| 8 | A proxy hybrid given the true trade-off (an oracle) is ahead of ours by $0.27$; with a guessed one it fails badly on two of five problems; without the hint, the hybrids are ahead. | (cut) |  |
| 9 | \item \textbf{Natural trusses, $d=25$--$120$} (). | \subsection{Truss Design Problems} The 25-, 72- and 120-bar trusses of BOCoDe test the framework where the design variables are natural, the member areas, and $d$ ranges from 25 to 120 (). |  |
| 10 | Not told the hint (outside our $d$-free bound), \oursSD\ passed a confirmatory test against preference-only BO (after 100 comparisons, not 20) and was ahead of a guessed-trade-off hybrid that collapsed on one truss; the two-phase schedule (20 outcome, then 80 design comparisons) was ahead of it by $1.10\pm0.23$, as was a hybrid given the true trade-off. | It runs BOPE for 20 outcome comparisons, and then it fixes the learned trade-off and uses it as the proxy for 80 design comparisons. |  |
| 11 | Told the hint, neither of our variants was reliably better than preference-only BO told it, and \ours\ collapsed on the 72-bar truss (). | Future work includes studies with real engineers, learning the relevant variables, and outcome models that remain accurate on structures such as the 72-bar truss. |  |
| 12 | In words: a gap of one noise scale means the engineer prefers the better of two designs about 73\% of the time; a gap of three, 95\% of the time. | A gap of one noise scale means that the engineer prefers the better of two designs about 73\% of the time, and a gap of three means 95\% of the time. |  |
| 13 | \begin{theorem}[Simulator-free learners; (ii)] Let $h$ range over a ball of a Mat\'ern-$\nu$ RKHS on $[0,1]^d$. | \begin{theorem}[Simulator-free learners; (ii)] Let $h$ range over a ball of a Mat\'ern-$\nu$ RKHS on $[0,1]^d$. |  |
| 14 | \end{theorem} \noindent\emph{In words:} without the simulator, comparisons must locate a narrow bump anywhere in $[0,1]^d$. | \begin{theorem}[Simulator-free learners; (ii)] Let $h$ range over a ball of a Mat\'ern-$\nu$ RKHS on $[0,1]^d$. |  |
| 15 | $N_\mathrm{O}=0$ is allowed; the minimum then takes its first term. | The bound allows $N_\mathrm{O}=0$, in which case the minimum takes its first term. |  |
| 16 | On a toy problem the bound exceeds the utility's range at 100--200 comparisons (); it is a statement about scaling. | Finally, all these bounds are statements about scaling, and on a toy problem the bound exceeds the range of the utility at 100 to 200 comparisons (). | -200: removed |
| 17 | Orders of the proved bounds as $\epsilon\to0$; upper bounds for the last two rows are for PM-MR after burn-in, up to the squared confidence multiplier; $\Gamma$: information gains; $\Delta_a$: blind-spot gap of ; $\bar\nu_y=\max\{\nu_y,1\}$.} \vskip -0.05in \begin{center}\small\setlength{\tabcolsep}{2pt} \begin{tabular}{@{}lll@{}} \toprule Queries & Human effort & Proved limitation . | The BOPE row with $a\equiv0$ is \supp{Cor.~S2.13}.} \vskip -0.05in \begin{center}\small\setlength{\tabcolsep}{2pt} \begin{tabular}{@{}lll@{}} \toprule Queries & Human effort & Proved limitation . |  |
| 18 | \bottomrule \end{tabular} \end{center} \vskip -0.15in \end{table} \section{Method} \paragraph{Joint model.} We follow the structure of the analysed algorithm. | \bottomrule \end{tabular} \end{center} \vskip -0.15in \end{table} \subsection{Ablation Study} The simulator provides more than the lift subspace. |  |
| 19 | \begin{algorithm}[t] \caption{\ours: preferential BO with partially measurable preferences} \begin{algorithmic}[1] \REQUIRE simulator $h$; hint set $\Ss$; budget $n$ of comparisons; width $\omega$; optional outcome stage with target $\tau_\mathrm{O}$ \STATE \textbf{Initialize:} simulate $2(d+1)$ Sobol designs; fit $\hat h$ \FOR{$t=1,\dots,n$} \STATE Fit the joint model; $\hat x\leftarrow\arg\max_x\mu(x)$ (multi-start L-BFGS) \STATE $u(x):=\mu(x)-\mu(\hat x)+\omega\,\mathrm{sd}(f(x)-f(\hat x))$; candidates: random pool, seen designs, local maximizers of $u$; plausible set $\mathcal M\leftarrow\{x:u(x)\ge0\}$ \IF{stage on, $N_\mathrm{O}<\frac n2$, stage 1 not ended} \STATE $(y,y')\leftarrow$ predicted profiles of the plausible maximizers of $g\circ\hat h$ with the most uncertain $g$-difference \STATE \textbf{if} its sd $>\tau_\mathrm{O}$: \textbf{outcome comparison} of $(y,y')$; \textbf{else} end stage 1 \ENDIF \IF{no outcome comparison was asked in line 7} \STATE $(x,x')\leftarrow$ the pair in $\mathcal M$ with the most uncertain $f$-difference \STATE \textbf{if} stage on, $N_\mathrm{O}<\frac n2$ and sd of its $g$-difference $>\max\{\tau_\mathrm{O},\text{sd of its }a\text{-difference}\}$: \textbf{outcome comparison} of $(\hat h(x),\hat h(x'))$; \textbf{else} \textbf{design comparison} of $(x,x')$ \ENDIF \IF{$t$ is even} \STATE \textbf{Simulate} the design in $\mathcal M$ (stage 1: plausible maximizers of $g\circ\hat h$) whose utility is most uncertain due to $\hat h$; refit $\hat h$ \ENDIF \ENDFOR \ENSURE $\hat x=\arg\max_x\mu(x)$ \end{algorithmic} \end{algorithm} \paragraph{Algorithm.} The core of is the $\{\sS,\sD\}$ learner of ( allows $N_\mathrm{O}=0$): it simulates plausibly optimal designs to refine $\hat h$ and asks design comparisons with the analysed pair rule. | The bound allows $N_\mathrm{O}=0$, in which case the minimum takes its first term. |  |
| 20 | Lines 5--12 add an optional outcome stage: outcome comparisons until the trade-off is resolved among plausible maximizers of $g\circ\hat h$, then in place of a design pair whose measured part is less certain than both $\tau_\mathrm{O}$ and its unmeasured part (about 3 of 15 per run at $d=50$). | At $d=50$, it asks about 3 of its 15 outcome comparisons in place of design comparisons. | -12: app_truss.tex |
| 21 | \textbf{Learned first} (BOPE, then refine): BOPE runs for 20 outcome comparisons; its $\hat g$ is then frozen and used as the proxy for 80 design comparisons. | It runs BOPE for 20 outcome comparisons, and then it fixes the learned trade-off and uses it as the proxy for 80 design comparisons. |  |
| 22 | Held-back objectives rarely pass our screening (only RE42 does), so most tasks use a synthetic, smooth, concave ``bump'' $a$ on $\Ss=\{1,2,3\}$, weighted so that ignoring $a$ costs exactly 10 noise scales (). | Most tasks use a synthetic, smooth ``bump'' $a$ on $\Ss=\{1,2,3\}$, weighted so that ignoring $a$ costs 10 noise scales (). |  |
| 23 | \paragraph{Simulated engineer and lifting.} The engineer answers by , with $s$ set so that random pairs among the top 10\% of designs (by $g\circ h$) are answered wrongly 30\% of the time. | The simulated engineer answers with Bradley--Terry noise, with $s$ set so that random pairs among the top 10\% of designs are answered wrongly 30\% of the time. |  |
| 24 | To reach $d=10,20,50$ we set $h(x)=h_0(Wx)$, where each row of $W$ is a weighted average of a disjoint group of design variables, so every variable moves the outcomes; $a$ depends on $x_1,x_2,x_3$ only, so A7 holds. | To reach $d=10$, 20 and 50, we set $h(x)=h_0(Wx)$, where each row of $W$ averages a disjoint group of design variables, so that every variable moves the outcomes, and we call these the lifted problems. | 10,20: app_experiments.tex |
| 25 | Simulator methods all use at most $2(d+1)+50$ simulations. | All simulator methods use at most $2(d+1)+50$ simulations. |  |
| 26 | Budget 100 comparisons; 10 seeds (held-out, first truss study) or 20 (breadth, later truss studies); mean regret at 100 comparisons $\pm$ one SE; exact Wilcoxon signed-rank tests. | We report regret after 100 comparisons, as mean $\pm$ one standard error over 10 or 20 seeds. |  |
| 27 | \begin{table}[t] \caption{\textbf{Where the theory applies and what the evidence shows.} Regret at 100 comparisons; differences against preference-only BO (PBO) unless stated.} \vskip -0.05in \begin{center}\footnotesize\setlength{\tabcolsep}{2pt} \begin{tabular}{@{}>{\raggedright\arraybackslash}p{1.25cm}>{\raggedright\arraybackslash}p{1.75cm}>{\raggedright\arraybackslash}p{4.85cm}@{}} \toprule Setting & Theory & Evidence . | \begin{table}[t] \caption{\textbf{An instance of the framework has the lowest regret in each high-dimensional setting.} Regret after 100 comparisons (lifted problems at $d=50$) for the best instance without oracle information and for preference-only BO (PBO), and ``Theory'' marks whether the $d$-free bound of covers the setting.} \vskip -0.05in \begin{center}\footnotesize\setlength{\tabcolsep}{4pt} \begin{tabular}{@{}lccc@{}} \toprule Setting & Theory & Best instance & Best vs PBO . | 75: app_truss_conf.tex, app_experiments.tex, app_truss_simb.tex, app_truss.tex |
| 28 | \midrule Lifted, told $\Ss$ & A7 exact: $d$-free effort & confirmed: $0.65$ vs $5.33$ at $d=50$ (\ours, registered: $0.63$; PBO given the unobservable $W$: $1.25$); effort grows far less with $d$ than PBO's . | When the relevant variables are reliably known, we recommend our joint method, which reached a regret of 0.65 at $d=50$ on the lifted problems, against 5.33 for preference-only BO. |  |
| 29 | Lifted, not told & no $d$-free bound & \ours\ passes test ($+2.08$; \oursSD\ $+1.54$); simpler hybrids beat both . | (cut) | +1.54: removed; +2.08: app_experiments.tex |
| 30 | Trusses, not told & no $d$-free bound & gain over PBO $+0.94\pm0.27$ at 100, not 20; two-phase BtR strongest, ahead of \oursSD\ by $1.10\pm0.23$, true-$g$ hybrid by $0.84$; guessed-$g$ hybrid behind (one truss) . | In a pre-registered confirmatory study on fresh seeds, it had lower regret after 100 comparisons, by $0.94\pm0.27$ noise scales over 20 seeds with Holm $p=0.0027$, and the advantage is positive in all 6 cells. | +0.94: app_truss_conf.tex |
| 31 | Trusses, told $\Ss$ & A7 holds; needs accurate $\hat h$ & not supported (Holm $p=0.088$); \ours\ collapsed; \oursSD\ worse told than not told in 6/6 cells (means) . | (cut) | 0.088: app_truss_conf.tex |
| 32 | \bottomrule \end{tabular} \end{center} \vskip -0.15in \end{table} \subsection{Both extremes fail} \paragraph{Without design comparisons, the floor appears.} In a pre-registered breadth study (24 tasks on 8 problems at native $d$), an earlier version of our method beats BOPE by $10.26$ noise scales (95\% interval $[8.26,12.27]$) at 100 comparisons, on 8 of 8 problems. | In a pre-registered breadth study with 24 tasks on 8 problems, BOPE has higher regret than an earlier version of the joint method on all 8 problems, by 10.26 noise scales. | 12.27: app_experiments.tex; 8.26: app_experiments.tex |
| 33 | \paragraph{Without a simulator, regret grows with $d$.} On the held-out problems, PBO told $\Ss$ has regret $0.11$--$0.51$ at native $d$ and $3.40$--$6.89$ at $d=50$; the best preference-only arm rises on all five problems (). | Without a simulator, regret grows with $d$, and shows that the regret of preference-only BO rises with $d$ on all five held-out problems, from 0.11 to 0.51 at native $d$ to 3.40 to 6.89 at $d=50$. |  |
| 34 | \begin{figure*}[t] \centering \figslot{figures/fig2_heldout_dimension.pdf}{\textwidth}{5cm} \vskip -0.05in \caption{\textbf{Without the simulator, regret rises with $d$; with it and the hint, our regret stays below 1.4 noise scales up to $d=50$.} Regret after 100 comparisons against design dimension on the five held-out problems (log scale; mean $\pm$2 SE over 10 seeds; native $d$ left-most). | \begin{figure*}[t] \centering \figslot{figures/fig2_heldout_dimension.pdf}{\textwidth}{5cm} \vskip -0.05in \caption{\textbf{Without the simulator, regret rises with $d$, while with it and the relevant variables, our regret stays below 1.4 noise scales up to $d=50$.} Regret after 100 comparisons against design dimension on the five held-out problems (log scale, mean $\pm$2 SE over 10 seeds, native $d$ left-most). |  |
| 35 | Dashed grey: regret of the maximizer of $g\circ h$.} \vskip -0.1in \end{figure*} \subsection{Held-out problems at high dimension} \begin{figure}[t] \centering \includegraphics[width=\columnwidth]{figures/fig_comparisons_vs_d.pdf} \vskip -0.05in \caption{\textbf{\ours\ and \oursSD\ reached regret $\le2$ after a median of 30--40 human comparisons at every $d$; PBO told $\Ss$ needed 30, 50, 80 and over 100.} Exploratory, post hoc; five held-out lifted problems; 50 runs per point; simulations not counted. | The dashed grey line is the regret of the maximizer of $g\circ h$.} \vskip -0.1in \end{figure*} \subsection{Held-Out Lifted Problems} \begin{figure}[t] \centering \includegraphics[width=\columnwidth]{figures/fig_comparisons_vs_d.pdf} \vskip -0.05in \caption{\textbf{\ours\ and \oursSD\ reached regret $\le2$ after a median of 30--40 human comparisons at every $d$, while PBO given the relevant variables needed 30, 50, 80 and over 100.} Exploratory and post hoc, on five held-out lifted problems with 50 runs per point. |  |
| 36 | (a)~Kaplan--Meier median first checkpoint (every 10) with regret $\le2$, censored at 100 (bootstrap 95\% intervals; open: not reached). | (a)~Kaplan--Meier median first checkpoint (every 10) with regret $\le2$, censored at 100 (bootstrap 95\% intervals; open markers, not reached). |  |
| 37 | (b)~Mean first-hit budget (censored $=100$) $\pm$2 SE: the medians hide \oursSD's rise from 28 to 44. | The medians hide \oursSD's rise from 28 to 44. |  |
| 38 | (c)~Fraction reaching the target (95\% Wilson). | (c)~Fraction reaching the target (95\% Wilson). |  |
| 39 | Target 2 gives \oursSD\ the flattest median; at targets 1 and 3 it rises (30 $\to$ 60, 20 $\to$ 40; ).} \vskip -0.1in \end{figure} \paragraph{Pre-registered primary test.} At $d=50$, \ours\ reaches $0.63$ against $5.33$ for PBO told $\Ss$: $D=+4.70\pm0.15$, positive in all 10 seeds (exact one-sided $p=0.001$) and in all 50 problem--seed pairs (). | Target 2 gives \oursSD\ the flattest median, and at targets 1 and 3 it rises (30 $\to$ 60, 20 $\to$ 40; ).} \vskip -0.1in \end{figure} The pre-registered primary test compares \ours\ with PBO at $d=50$ on five held-out problems, with both methods given the relevant variables. | +4.70: app_experiments.tex |
| 40 | Treating the five problems as units gives $4.70\pm1.43$ (95\% $t$-interval), still above the pre-registered threshold of 1; but the problems share one construction, so they are weaker evidence than five independent problems. | (a)~Kaplan--Meier median first checkpoint (every 10) with regret $\le2$, censored at 100 (bootstrap 95\% intervals; open markers, not reached). | 4.70: app_experiments.tex; 43: app_truss_conf.tex, app_experiments.tex, app_truss_simb.tex, app_effort.tex, app_truss.tex |
| 41 | The pre-registered slope of $D$ on $\log d$ is $+2.13\pm0.06$ ($p=0.001$): the gap widens with $d$. | It is better in all 10 seeds and in all 50 problem--seed pairs, with one-sided $p=0.001$, and the pre-registered test of the slope in $\log d$ confirms that the gap widens with $d$. | +2.13: app_experiments.tex |
| 42 | Post hoc, \oursSD\ does the same ($0.65$; $D_{\rm SD}=+4.68\pm0.16$); the two are level. | The two-phase BtR recovers most of the gap to PBO, with regret 1.45, and \oursSD\ improves on it by $0.80\pm0.16$. | +4.68: app_experiments.tex |
| 43 | It also passes ($3.83$ against $5.91$), but there both hybrids of beat \ours\ (). | Lifted, $\Ss$ unknown & $\times$ & proxy hybrid & 2.59 vs 5.91 . |  |
| 44 | From native $d$ to $d=50$, the mean budget rises by $16\pm2$ for \oursSD\ and by $60$--$67$ for PBO told $\Ss$ at every target in $\{1,2,3\}$. | From native $d$ to $d=50$, the mean number of comparisons needed rises by $16\pm2$ for \oursSD\ and by 60 to 67 for PBO at each of the targets 1, 2 and 3. |  |
| 45 | A run at $d=50$ takes about 150 simulations and 9 minutes (PBO: 1 minute). | Finally, the simulator methods need $2(d+1)+50$ simulations per run, about 150 at $d=50$. lists further limitations. |  |
| 46 | \subsection{What drives the gain} \begin{table}[t] \caption{\textbf{The simulator and the hint interact; a plain two-phase pipeline recovers most of the gap.} Pooled regret at $d=50$ (held-out, 10 seeds). | \begin{table}[t] \caption{\textbf{Given the relevant variables, the simulator and the joint model give the lowest regret without oracle information.} Pooled regret at $d=50$ (held-out, 10 seeds). |  |
| 47 | $^\ddagger$Oracle reference.} \vskip -0.05in \begin{center}\footnotesize\setlength{\tabcolsep}{2.4pt} \begin{tabular}{@{}lccc@{}} \toprule & not told $\Ss$ & told $\Ss$ & value of $\Ss$ . | $^\ddagger$Oracle reference.} \vskip -0.05in \begin{center}\footnotesize\setlength{\tabcolsep}{2.4pt} \begin{tabular}{@{}lccc@{}} \toprule & $\Ss$ unknown & $\Ss$ known & value of $\Ss$ . |  |
| 48 | \midrule PBO (no simulator) & 5.91 & 5.33 & $0.59\pm0.17$ . | \midrule PBO (no simulator) & 5.91 & 5.33 & $0.59\pm0.17$ . |  |
| 49 | PM & 3.83 & 0.63 & $3.20\pm0.15$ . | PM & 3.83 & 0.63 & $3.20\pm0.15$ . |  |
| 50 | SD (no outcome comp.) & 4.37 & 0.65 & $3.72\pm0.28$ . | SD (no outcome comp.) & 4.37 & 0.65 & $3.72\pm0.28$ . |  |
| 51 | \midrule BtR, 20 outcome comp. & -- & 1.45 & . | \midrule BtR, 20 outcome comp. & -- & 1.45 & . |  |
| 52 | BtR, 40 outcome comp.$^\dagger$ & -- & 1.27 & . | Target 2 gives \oursSD\ the flattest median, and at targets 1 and 3 it rises (30 $\to$ 60, 20 $\to$ 40; ).} \vskip -0.1in \end{figure} The pre-registered primary test compares \ours\ with PBO at $d=50$ on five held-out problems, with both methods given the relevant variables. | 1.27: app_experiments.tex, app_truss.tex |
| 53 | Proxy, guessed linear $g$ & 2.59 & 3.85 & . | Proxy, guessed linear $g$ & 2.59 & 3.85 & . |  |
| 54 | Proxy, true $g^\ddagger$ & 2.14 & 0.36 & . | Proxy, true $g^\ddagger$ & 2.14 & 0.36 & . |  |
| 55 | \bottomrule \end{tabular} \end{center} \vskip -0.15in \end{table} \paragraph{The simulator and the hint interact.} At $d=50$, the simulator lowers regret by $2.08$ when neither method is told $\Ss$ and by $4.70$ when both are. | \bottomrule \end{tabular} \end{center} \vskip -0.15in \end{table} \subsection{Ablation Study} The simulator provides more than the lift subspace. | 2.08: app_experiments.tex; 4.70: app_experiments.tex |
| 56 | Equivalently, $\Ss$ is worth $0.59$ to PBO but $3.20$ to \ours\ (): the hint pays off only together with the simulator. | \midrule PBO (no simulator) & 5.91 & 5.33 & $0.59\pm0.17$ . |  |
| 57 | \paragraph{How much of this needs our method?} A plain two-phase pipeline told $\Ss$ (BtR: BOPE for 20 outcome comparisons, then 80 design comparisons on $x_\Ss$ with that trade-off frozen) reaches $1.45$, recovering most of the gap. | It runs BOPE for 20 outcome comparisons, and then it fixes the learned trade-off and uses it as the proxy for 80 design comparisons. |  |
| 58 | \ours\ improves on it by $0.82\pm0.19$ (9 of 10 seeds; after Holm over problems, significant only on RE42), \oursSD\ by $0.80\pm0.16$; freezing after 40 outcome comparisons narrows this to $0.64\pm0.14$. | The two-phase BtR recovers most of the gap to PBO, with regret 1.45, and \oursSD\ improves on it by $0.80\pm0.16$. | 0.64: app_experiments.tex, app_truss.tex; 0.82: app_experiments.tex, app_truss_simb.tex |
| 59 | Outcome comparisons are not the source at $d=50$ ($0.02\pm0.08$). | At $d=50$, it asks about 3 of its 15 outcome comparisons in place of design comparisons. | 0.02: app_experiments.tex; 08: app_truss_conf.tex, app_experiments.tex, app_embed.tex, app_truss.tex |
| 60 | \paragraph{Is knowing the lift subspace enough?} Given the true lift matrix $W$, which no method observes, PBO told $\Ss$ falls from $5.33$ to $1.25$, but still ends $0.62\pm0.16$ behind \ours\ (pre-registered, one-sided $p=0.002$), mostly on two problems (). | Given the true lift matrix $W$, which no method observes, PBO with the relevant variables improves from 5.33 to 1.25, but its regret remains $0.62\pm0.16$ higher than that of \ours\ in a pre-registered test with one-sided $p=0.002$. |  |
| 61 | \paragraph{Hybrids that fix the trade-off.} Given the \emph{true} trade-off (an oracle), proxy plus residual is ahead of ours on all five problems ($0.36$ against $0.63$): the price of learning the trade-off. | Given the true trade-off as an oracle, it reaches 0.36, which shows the cost of learning the trade-off. |  |
| 62 | With a \emph{guessed} linear trade-off it is best on three problems but fails badly on RE41 ($14.4$) and RE42 ($4.1$), because a residual on $x_\Ss$ cannot correct a proxy whose error varies along the other variables (). | (cut) | 14.4: app_experiments.tex |
| 63 | Not told $\Ss$, both hybrids beat \oursSD, by about 2 (10 of 10 seeds each). | Most tasks use a synthetic, smooth ``bump'' $a$ on $\Ss=\{1,2,3\}$, weighted so that ignoring $a$ costs 10 noise scales (). |  |
| 64 | \subsection{Small problems and named baselines} At native $d=3$--$7$ the simulator buys little: the pre-registered test of an advantage over matched PBO failed ($-0.05$, 95\% CI $[-0.30,0.20]$; earlier version of our method), and in every pooled native-$d$ comparison PBO is level or nominally ahead. | (a)~Kaplan--Meier median first checkpoint (every 10) with regret $\le2$, censored at 100 (bootstrap 95\% intervals; open markers, not reached). | -0.30: app_experiments.tex; 0.20: app_experiments.tex |
| 65 | Told $\Ss$ at $d=50$, our extension of 's model ends $1.77\pm0.17$ behind ours (problem-level interval includes zero; it failed its trace test in 30 of 50 runs); BOAP ends about 17 behind. | Target 2 gives \oursSD\ the flattest median, and at targets 1 and 3 it rises (30 $\to$ 60, 20 $\to$ 40; ).} \vskip -0.1in \end{figure} The pre-registered primary test compares \ours\ with PBO at $d=50$ on five held-out problems, with both methods given the relevant variables. | 1.77: app_experiments.tex |
| 66 | \subsection{Natural trusses} We ran three pre-registered studies on BOCoDe's 25-, 72- and 120-bar trusses: member areas are the natural design variables ($d=25$--$120$), the outcomes are weight, stress and displacement, $g$ is Chebyshev, and the bump sits on three member areas (). | \subsection{Truss Design Problems} The 25-, 72- and 120-bar trusses of BOCoDe test the framework where the design variables are natural, the member areas, and $d$ ranges from 25 to 120 (). |  |
| 67 | Unlike the lifted problems, $g\circ h$ here needs 14--34 directions, not 2--3. | On the trusses $g\circ h$ needs 14 to 34 directions, compared with 2 to 3 on the lifted problems, which makes $\hat h$ harder to learn. | -34: removed |
| 68 | Instead \ours\ was worse in all 10 seeds ($D=-43.0\pm16.1$; $-0.35\pm0.84$ without the 72-bar truss). | Future work includes studies with real engineers, learning the relevant variables, and outcome models that remain accurate on structures such as the 72-bar truss. | -0.35: app_truss.tex; -43.0: app_truss.tex; 6.1: app_truss.tex |
| 69 | On the 72-bar truss, stress and displacement fall off a cliff near the optimum. | \subsection{Truss Design Problems} The 25-, 72- and 120-bar trusses of BOCoDe test the framework where the design variables are natural, the member areas, and $d$ ranges from 25 to 120 (). |  |
| 70 | \paragraph{Confirmatory study, not told the hint: passed.} In a pre-registered test on fresh seeds (20 seeds) --- on BOCoDe's 25-, 72- and 120-bar trusses, with the unmeasured preference on the originally chosen members and on a second, rule-chosen set of members --- a simulator + design-comparison method that asks no outcome comparisons and is not told which members carry the unmeasured part ended ahead of two preference-only BO baselines after 100 comparisons: by $1.98\pm0.29$ noise scales against the matched one and $0.94\pm0.27$ against the stronger one, ahead of both in 15/20 seeds (of the matched one in 20/20). | In a pre-registered confirmatory study on fresh seeds, it had lower regret after 100 comparisons, by $0.94\pm0.27$ noise scales over 20 seeds with Holm $p=0.0027$, and the advantage is positive in all 6 cells. | 1.98: app_truss_conf.tex, app_embed.tex, app_truss.tex; 29: app_truss_conf.tex, app_experiments.tex, app_truss_simb.tex, app_truss.tex |
| 71 | The pattern was first seen post hoc on seeds 0--9 of the same trusses. | The bound allows $N_\mathrm{O}=0$, in which case the minimum takes its first term. | -9: app_truss_conf.tex |
| 72 | It holds at 100 comparisons, not at 20 ($+0.34\pm0.49$, $-0.01\pm0.43$). | It holds at 100 comparisons but not at 20, and it costs about 196 simulations per run, which PBO does not use. | +0.34: app_truss_conf.tex; -0.01: app_truss_conf.tex, app_truss_simb.tex, app_truss.tex; 43: app_truss_conf.tex, app_experiments.tex, app_truss_simb.tex, app_effort.tex, app_truss.tex |
| 73 | Holm $p=0.0027$; both gaps are positive in 6 of 6 cells (). | In a pre-registered confirmatory study on fresh seeds, it had lower regret after 100 comparisons, by $0.94\pm0.27$ noise scales over 20 seeds with Holm $p=0.0027$, and the advantage is positive in all 6 cells. |  |
| 74 | The method is \oursSD; its advantage costs about 196 simulations per run, which PBO does not use. | It holds at 100 comparisons but not at 20, and it costs about 196 simulations per run, which PBO does not use. |  |
| 75 | \paragraph{Confirmatory study, told the hint: failed.} Told the members, \oursSD\ was not reliably ahead of preference-only BO told the same members: Holm $p=0.088$, mean $-2.04\pm2.88$; 5 of its 120 runs ended worse than the cube centre (one at 333), against none for its comparator. | Among simple simulator baselines, \oursSD\ has lower regret than proxy plus residual with a guessed trade-off, by $4.15\pm0.49$, although this difference comes from the 120-bar truss. | -2.04: app_truss_conf.tex; 0.088: app_truss_conf.tex; 333: app_truss_conf.tex; 88: app_truss_conf.tex, app_truss_simb.tex |
| 76 | Post hoc, $\hat h$'s error was about 10 times larger than on the lifted problems, so we suggest the hint only when $\hat h$ is accurate (untested). | In a post hoc check, the error of $\hat h$ there was about 10 times larger than on the lifted problems, and the guarantee needs an accurate $\hat h$ through the term $\alpha\bar w(N_\mathrm{S})$ of . |  |
| 77 | \oursSD\ ended ahead of the guessed-trade-off simulator hybrid after 100 comparisons, by $4.15\pm0.49$ noise scales (20/20 seeds; Holm-adjusted $p=5.7\times10^{-6}$), on at least four of six cells and with any one truss left out. | We report regret after 100 comparisons, as mean $\pm$ one standard error over 10 or 20 seeds. | 5.7: app_experiments.tex, app_truss_simb.tex, app_truss.tex |
| 78 | This difference comes from the 120-bar truss, where the hybrid often ended worse than the box centre (not diagnosed); without that truss it is $+0.05$. | \subsection{Truss Design Problems} The 25-, 72- and 120-bar trusses of BOCoDe test the framework where the design variables are natural, the member areas, and $d$ ranges from 25 to 120 (). | +0.05: app_truss_simb.tex |
| 79 | Given the true trade-off, the hybrid ended ahead of \oursSD\ ($0.84\pm0.22$), so on the trusses the advantage lies in learning the trade-off, not in a better use of the simulator. | Given the true trade-off as an oracle, proxy plus residual is also lower, by $0.84\pm0.22$, so on the trusses the advantage of \oursSD\ comes from learning the trade-off. quote the registered sentences verbatim. |  |
| 80 | BtR was ahead of it ($1.10\pm0.23$, Holm-adjusted $p=3.9\times10^{-4}$). | The two-phase BtR is the strongest instance here, with regret lower than that of \oursSD\ by $1.10\pm0.23$. | 3.9: app_truss_conf.tex, app_truss_simb.tex |
| 81 | BtR spends 20 of its 100 queries on outcome comparisons, which \oursSD\ does not ask; queries and simulations are matched, query types are not. | It holds at 100 comparisons but not at 20, and it costs about 196 simulations per run, which PBO does not use. |  |
| 82 | At 20 comparisons, before BtR's first design comparison, \oursSD\ was ahead ($8.19\pm3.84$). | It runs BOPE for 20 outcome comparisons, and then it fixes the learned trade-off and uses it as the proxy for 80 design comparisons. | 8.19: app_truss_simb.tex |
| 83 | It was also ahead of Theiner et al.'s model with the guessed trade-off ($9.30\pm2.19$, Holm-adjusted $p=5.7\times10^{-6}$). | The bound allows $N_\mathrm{O}=0$, in which case the minimum takes its first term. | 5.7: app_experiments.tex, app_truss_simb.tex, app_truss.tex; 9.30: app_truss_simb.tex |
| 84 | With a reliable hint, the joint method is best: on the lifted problems, $0.63$ against BtR's $1.45$, and ahead of PBO given the true subspace. | When the relevant variables are reliably known, the joint method is best without oracle information, with regret 0.63 against 1.45 for BtR on the lifted problems. |  |
| 85 | On the trusses, without a hint, the two-phase schedule was ahead ($3.60$ against $4.69$; a different BtR arm). | Trusses, $\Ss$ unknown & $\times$ & BtR & 3.60 vs 5.63 . | 4.69: app_truss_simb.tex, app_embed.tex |
| 86 | (3)~Our positive evidence told the hint comes from one lifting construction ($g\circ h$ with 2--3 effective directions; trusses: 14--34); PBO given the true lift matrix is $0.62$ behind \ours, mostly on two problems; embedded search is untested beyond one HeSBO subspace. | On the trusses $g\circ h$ needs 14 to 34 directions, compared with 2 to 3 on the lifted problems, which makes $\hat h$ harder to learn. | -34: removed |
| 87 | (6)~$2(d+1)+50$ simulations per run (${\approx}150$ at $d=50$, ${\approx}290$ at $d=120$). | Finally, the simulator methods need $2(d+1)+50$ simulations per run, about 150 at $d=50$. lists further limitations. | 290: removed |
| 88 | (7)~At 10--20 comparisons other methods can be ahead. | We report regret after 100 comparisons, as mean $\pm$ one standard error over 10 or 20 seeds. | -20: removed |
| 89 | (8)~The truss results cover three trusses, one load case and one registered $g$ with a synthetic $a$; the test of \ours\ failed (also without the 72-bar truss, $-0.35\pm0.84$); \oursSD's truss results were known when its simulator baselines were registered, and its lead over the guessed-trade-off hybrid rests on one truss. | \subsection{Truss Design Problems} The 25-, 72- and 120-bar trusses of BOCoDe test the framework where the design variables are natural, the member areas, and $d$ ranges from 25 to 120 (). | -0.35: app_truss.tex |
| 90 | Told the hint on lifted problems, our joint method \oursSD\ has regret $0.65$ at $d=50$ (two-phase BtR: $1.45$; PBO: $5.33$). | Given the relevant variables, our joint method reaches a regret of 0.65 noise scales on five held-out problems lifted to $d=50$ with a synthetic unmeasured quality, against 5.33 for preference-only BO given the same variables. |  |
| 91 | Not told it on trusses, it beat PBO after 100 comparisons (a practical gain, not evidence for the $d$-free claim), and the two-phase schedule was ahead of it by $1.10\pm0.23$. | The two-phase BtR is the strongest instance here, with regret lower than that of \oursSD\ by $1.10\pm0.23$. |  |
