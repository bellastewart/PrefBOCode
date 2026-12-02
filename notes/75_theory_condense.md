# 75 — Condensing the theory appendix (2026-12-01)

Long version (untouched): /pscratch/sd/i/istewart/prefbo_runs/paper_backups/icml_before_cuts_20261201/sections/app_theory_*.tex
(~44 pp, pp. 11–55 of the 77-page build). Working copy: paper_work/icml/sections/app_theory_*.tex.

## Conventions taken from the reference papers (Kayal et al. ICML'25: ~9 pp of theory appendix,
## Xu et al. ICML'24: ~14 pp incl. long lemma chains)
1. One appendix section per main-text result; heading names the result ("Proof of Theorem 4.1").
2. Open with 1–3 sentences of prose saying what is proved and the plan ("we bound the regret per round, then sum").
3. Restate the formal statement once (theorem environment), then the proof.
4. Proofs are chains of named lemmas; each lemma is stated, then proved in a few lines.
5. Standard tools are cited, not re-derived (Mercer, sub-Gaussian concentration, self-normalised bounds, elliptical potential: "see, e.g., Chowdhury & Gopalan 2017, Thm 2").
6. Prose between displays: every display is introduced by a sentence saying why it is needed.
7. Displays are few and short; routine algebra is one line or "by direct computation".
8. Short "Preliminaries" section collects definitions/facts used throughout; no long notation tables.
9. No discussion, open problems or remarks inside proofs; caveats sit in one place.
10. Volume: the whole theory appendix is ~9–14 pp for 2–3 theorems; we target <=10 pp.

## Log of what was condensed/removed (per result)
(filled in below after the rewrite)

Result: theory appendix pp. 11–28 of build_theory/main.pdf (~17 pp incl. overview + notation table),
down from pp. 11–55 (~44 pp). Target of 8–10 pp NOT reached: the formal statements of Thm B.4 (main),
B.6 (companion), Cors B.7/B.8/B.10/B.15 and Prop B.26 were kept verbatim (no statement changes allowed)
and alone take ~5 pp. Further cuts would require shortening those statements -> author decision.
Build: build_theory/ (latexmk, TeX Live 2024), 0 undefined refs. Renders: paper_work/renders_theory/theory_p11..p28.png

### Presentation changes (all appendices)
- Every subsection opens with an "In words" paragraph; proofs use named Steps; standard tools cited.
- Appendix Overview: new table "main-text result -> appendix result".
- App. B: symbol glossary table (theta*, hhat, wbar, kappa, Gamma, sigma-bar, beta) + "How to read Thm B.4"
  paragraph + 3-step proof roadmap at the start of the proofs.

### App. A (setting) — per result
- Setting/assumptions: kept A1–A7 formal (numbering preserved, A6 one line). Learner definition
  compressed to prose (seed, measurable queries, stopping time; Ionescu-Tulcea mention moved to T2a proof).
  Lemma cp kept (3-line proof). RKHS lemma: kept parts used ((a) bounds+nets, (b) sup attained, (c) hint);
  dropped "max of finitely many metrics" clause (only used by removed naive learners).
- Prop P1 (identifiability): kept (i)(a), (i)(b) explicit-pair form, (ii)(b) incl. the a-formula, as (i)–(iii).
  REMOVED: general t0-perturbation form of (i)(b), (i)(c) converse, (ii)(a) as separate part (now inside
  proof of (iii)), (ii)(c) constants, (ii)(d) coverage; Examples overlap2/nooverlap, Remarks overlap-scope,
  coverage; Section "what P1 does and does not say"; Prop composite + caveats.
- Thm T2a (floor): statement verbatim; 4-step proof kept (compressed). Cor T2a: kept (a) ties, (b) flat,
  (f)->(c) vanishing, (g)->(d) tightness. REMOVED (c) SE formula, (d) near-ties (inlined into proof),
  (e) curvature form (one sentence of intuition kept), and the last clause of (g) (existence of a
  finite-sample {S,O} learner via the naive learner). Remarks interp/positive removed.
- Tools: divergence decomposition (proof -> 2 sentences, chain rule), KL lemma (2 lines; dropped closed
  forms except the two bounds used), needle lemma (proof kept, compressed), Fourier fact (cited), bump
  lemma (proof kept, 2 lines), packing (proof 1 line). Matern-metric lemma RESTRICTED to nu>1 (Lipschitz),
  the only case still used (NH, Cor B.15); part (b) covering of cube removed (only used by naive rates).
  Attribution paragraph on Bull/Cai condensed into Remark A.18.
- Thm sep: kept (i),(ii) verbatim; REMOVED (iii),(iv) (naive-learner upper bounds; main text uses PM-MR
  bounds instead). Prop naive, Lemma clip, Remark naive-rates, Cor sep + caveats, four-classes table,
  Prop amp (signal amplification), "remaining work" list, Conjecture ND: all removed.
- Remark lower-scope: condensed to 4 sentences (asymptotic, minimax, relation to Bull/Cai/Scarlett/Kayal).
- Prop ND (reallocation lower bound): kept (a),(b); (d)->(c); REMOVED (c) (naive-learner upper bound;
  upper bound is Cor B.15). Remark ND-status condensed to 2 sentences.

### App. B (main theorem) — per result
- Model lemmas: aug, missp kept (2-line proofs); dueling-ig and mixed-ig MERGED into Lemma B.3(a),(b)
  (label M:lem:mixed-ig dropped; unused elsewhere).
- Algorithm: box verbatim; parameter definitions verbatim (kappa_r, Theta_r, rho, beta^U, beta^P, zeta,
  LOC, fit rule); comments (i)-(v) -> 2 sentences.
- Thm B.4 (T1) verbatim. "Reading the theorem" (4 bullets) -> 1 paragraph defining (SO).
  Prop BI verbatim; burn-in table -> 2 sentences with the same numbers. Remark kappa removed (one sentence
  kept in the kappa_r paragraph).
- Thm T1-U verbatim (A^U bound inlined). Cor net verbatim; "how d enters" 5 items -> 1 paragraph (keeps the
  min{...} effort statement used by Cor 3.4 in the main text).
- Cor C1 verbatim. Fact ig (cites kept). Cor kernels: table and simulation counts kept; REMOVED the
  sentence on "LOC only, no SO" orders and the parenthetical on SE log powers. Non-vacuous-regime list -> 2 sentences.
- Cor a0: compressed to one sentence statement (same bound); REMOVED the option-(A) variant sentence.
- Cor m0: kept both bounds; comparison with Kayal Cor 4.4 -> 1 sentence. Prop conv (utility vs probability
  gap) REMOVED; the one inequality used (P-1/2 <= Delta/4) stated inline.
- Remark kayal-gap: condensed (2 proof gaps + numerical example + what it does not show), ~40% length.
- Prop cost verbatim (display condensed); scope note -> 1 sentence. "Plain statement" list and
  learner-class summary removed (main-text Table 1 covers them).
- Cor ND verbatim; reading -> 2 sentences. Remarks routeA, amp (is amplification necessary), sbc removed.
- Proofs: operator convention -> 2 sentences + identity; SN, elliptical potential, simulation band now cited
  standard tools (abbasi2011, srinivas2010, chowdhury2017) with 1–3 line proofs. Lemma U kept (3 lines).
  Lemma P (NEW, non-standard): all three steps kept (localisation, exact identity, first/second-order
  decomposition incl. Hoeffding with G-measurable c and the 1/20 constant). Lemma V kept (prose proof,
  both alternatives). Proof of Thm B.4: events/union bound, induction (a_r)-(d_r) all kept, compressed.
  Cor ND proof: all non-standard steps kept (choice of N_D,N_O, localisation for small eps via
  p<1/3 exponents, final epsilon accounting). Volumetric lemma -> one clause in proof of Cor net.

### App. B.5 (no hint)
- Prop split verbatim; proof via (P1)-(P3) kept. Splits (a)/(b) -> 1 paragraph. Lemma linear (absorbed norm)
  REMOVED; its conclusion stated in words. Lemma scale, Assumption IG, Prop const kept verbatim; reading
  condensed; proof kept (uniformity in s, key scaling display, solving for N_D). Remark hintfloor condensed
  (all claims kept). Remark budget removed (one clause in Limitations).
- main.tex: "Open issues" (6 items) replaced by "Limitations of the analysis" (4 lines, label app:theory-open kept).

### Labels removed (none referenced outside my files; verified 0 undefined refs)
S:prop:naive, S:lem:clip, S:rem:naive-rates, S:cor:sep, S:rem:sep-caveats, S:prop:amp, S:conj:ND,
S:prop:composite, S:ex:*, S:rem:overlap-scope/coverage/T2a-*/composite-caveats/ND-status, S:def:ident,
M:prop:conv, M:rem:kappa/routeA/amp/sbc, M:lem:mixed-ig, M:lem:vol, NH:lem:linear, NH:rem:budget.
main.tex preamble macros \SprpNaive, \ScorSep, \SprpAmp, \SconjND now unused (harmless; preamble not mine).

### For the adversarial reviewer: places to check
1. Thm sep now has only (i),(ii); Prop ND part (d) renumbered (c) (NH proof updated).
2. Matern-metric lemma restricted to nu>1: check all uses have nu>1 (NH: nu>1 assumed; Cor ND: nu_y>m>=1, nu_a>d_a>=1).
3. Cor T2a(d) dropped the finite-sample learner clause; main text only claims "tight within factor 2".
4. Lemma P proof compression (Step 3) and Thm B.4 union bound (delta/2+delta/4+delta/4).

## Main text (03_theory.tex): wall-of-math spots and suggested rewrites (for the style editor)
1. Thm 3.3 (main-informal): the multline with three underbraces is the densest object in the paper.
   Suggest: state in words first ("regret <= design term + outcome term + amplified simulation term"),
   then one display  r <~ beta*sqrt(Gamma_a/N_D) + beta*sqrt(Gamma_y/max(N_O,N_D)-ish) + alpha*wbar(N_S)
   on one line (drop the min{} by writing "N = N_O if outcome comparisons are used, else N_D"), and move the
   definitions of beta, wbar, alpha into a sentence after it ("beta is a confidence multiplier ..."). 
2. The paragraph before Thm 3.3 defines Gamma_y, Gamma_a, gamma_x inline in one sentence; split into
   a short bullet list or a 3-row mini-table (symbol / meaning), or reuse Table 4.
3. Cor 3.4: the inline O~((gy+ga)min{gy+ga, m+d_a}/eps^2) is hard to parse in running text; display it,
   and add "i.e. roughly (information gain)^2 / eps^2, and never more than (m+d_a) x gain / eps^2".
4. Prop 3.5: two exponents in one sentence; suggest a two-row table (all learners: total effort
   >= eps^-(2+m/nu_y); PM-MR with outcome comparisons: design comparisons eps^-(2+d_a/nu_a)).
5. Table 1 caption is long and symbol-heavy (Gamma, Delta_a, nu-bar); move symbol definitions to a footnote
   row or reference Table 4; keep the bold message sentence.
6. Thm 3.2: fine; consider replacing "Omega(eps^-(2+d/nu))" with "grows like (1/eps)^(2+d/nu)" in the "In words".

---------------------------------------------------------------------------------------------
## v3 (SUPERSEDES the v1 page numbers above): two documents, user's-paper style
Model: paper_work/ref_user_theory/main.tex ("Overview of the ideas" with \paragraph{Why X gives Y.},
compact theorems with (a)/(b), "Proof idea." prose; appendix proofs start with \textbf{Recall}, then
"The proof has N ingredients", then \paragraph{<claim in words>.} blocks, one short display each).

### (a) Paper appendix: icml/build_theory/main.pdf, theory = pp. 11-19 (~8.3 pp incl. overview map
table and notation table). 0 undefined refs. Renders: renders_theory/theory_p11..p19.png
- A (app_theory_setting.tex): Setting paragraph (A1-A7 by name; learner; kernel distance in words);
  Lemma cp; A.1 identifiability (Recall, clean Prop (a)-(c), Proof idea); A.2 floor (Recall, blind-spot
  gap display + "In words", Thm, 3 named claim paragraphs, Cor (a)-(c)); A.3 no-simulator lower bound
  (Recall, Thm (i)/(ii), 3 named claims: needles fit / each question informs <=2 needles / a correct
  learner must find the needle; Remark scope); A.4 reallocation lower bound (Recall, Prop (a)-(c), Proof idea).
- B (app_theory_main.tex): B.1 Overview of the ideas (3 "Why ..." paragraphs + Table 5 "which questions
  control which term"); B.2 PM-MR (structural algorithm box; exact constants -> Suppl. Alg. 1);
  B.3 main theorem (Notation paragraph; clean Thm (a)/(b) with ONE display; "The constants in words"
  list; Table 6 = 4-box proof roadmap; 4 named claim paragraphs); Remark burn-in; B.4 human effort
  (clean Cor + consequence display; Remarks net and simulations); B.5 reallocation (Cor + Proof idea;
  cost Prop + Proof idea); B.6 relation to preference-only BO (Remarks m=0, Kayal gap);
  B.7 no hint (Recall, "Why the analysis survives", Prop split, Prop const (i)-(iii), Proof idea, Remark floor).
- Every hidden constant is named and described in words with an exact pointer (Suppl. S2.x).
  Statements stay literally true: hidden constants use <~ / O(.) / "explicit multiplier with
  beta^2 = O(...)". Where Cor C1 had two sufficient conditions, the paper uses the stricter wbar
  condition eps/(4+2 sqrt(120 G)), which implies both. Assumptions kept: lambda=lambda_S=1, eps<=1,
  R=2, finite Xc / (H_inf), nu>d, nu_y>m, gamma_x^2/n->0, (IG), Lipschitz kernel metrics, eta=eps/4.

### (b) Technical supplement: paper_work/tech_supplement/supplement.pdf (57 pp), compiles cleanly
(latexmk; 0 undefined refs/cites). It is the long version from the backup, verbatim, plus a standalone
preamble (article, natbib, same theorem envs/macros; \ours, \oursSD, \Ss provided; sections S1/S2).
The paper cites it by hard-coded numbers via \supp{} (macros_theory.tex). If the supplement changes,
re-check: P1=S1.6, T2a=S1.15, CorT2a=S1.16, needle=S1.21, Def Tsep=S1.29, sep=S1.30, cube=S1.35,
ND=S1.36, aug=S2.1, missp=S2.2, T1=S2.5, BI=S2.6, T1-U=S2.8, net=S2.9, C1=S2.10, Fact ig=S2.11,
kernels=S2.12, m0=S2.14, cost=S2.16, CorND=S2.17, kayal-gap=S2.18, Lemma P=S2.26, split=S2.31,
const=S2.34, Alg. 1, Sections S1.1 and S2.2.

### Moved to the supplement only; labels kept on short remarks so the main-text \cref calls resolve
- M:prop:BI -> Remark "Burn-in". Cited in 03_theory: "On a toy problem the bound exceeds the utility's
  range at 100-200 comparisons (\cref{M:prop:BI})"; and in main.tex Limitations.
- M:cor:net -> Remark "Continuous designs". Cited in 03_theory, Cor 3.4 header "\cref{M:cor:C1,M:cor:net}".
- M:cor:kernels -> Remark "Where d is paid". Cited in 03_theory after Cor 3.4 "(\cref{M:cor:C1,M:cor:kernels})".
- M:cor:m0 -> Remark "No simulator". Cited in 06_related "(\cref{M:cor:m0,M:rem:kayal-gap})".
- M:thm:U (companion theorem): not in the paper, not cited by the main text.
- M:cor:a0: not in the paper. Table 1 row {S,O} "N_O ~ Gamma_y/eps^2 if a=0" relies on it: suggest adding
  "(Suppl. Cor. S2.13)" to the caption, or dropping that cell.
Suggested rewording: citations now print "Remark B.x", which is acceptable; optionally cite
"Appendix B.4" for the two Cor 3.4 citations and "Appendix B.3" for the toy-problem sentence.
Thm 3.3's "alpha <~ sqrt(Gamma_a+Gamma_y)" hides kappa_R (appendix: A_R = 2 + O(kappa_R sqrt(...)));
suggest "up to the local curvature constant kappa_R < 6".

### Main-text 03_theory.tex changes to follow the user's-paper pattern (for the style editor)
1. Section intro: 2 sentences ("This section answers: what does each kind of question buy? Proofs: App. A-B").
2. Add \subsection{Overview of the ideas} BEFORE any theorem, with three paragraphs:
   \paragraph{Why outcome-only learners have a floor.} (+a vs -a indistinguishable; near-ties);
   \paragraph{Why simulator-free learners pay for d.} (needles in h; each comparison sees <= 2 needles);
   \paragraph{Why a simulator plus design comparisons removes d from human effort.} (one parameter (g,a);
   the error of h-hat is a bounded logit misspecification; the net covers only m outcomes + d_a hinted
   variables). Light inline math only.
3. Optional figure: 3 panels (needle in h; +-a with two near-tied designs; the three-term bound), or reuse
   Table 5 of App. B ("which questions control which term") in the main text.
4. Theorems compact with (a)/(b) parts; replace each "\emph{In words:}" line with
   "\paragraph{Proof idea.}" (4-6 sentences).
5. Thm 3.3: replace the multline with underbraces by one short display on one line:
   regret <~ C [ sqrt(Gamma_a(N_D)/N_D) + sqrt(Gamma_y(N)/N) ] + A wbar(N_S), with N = N_O if outcome
   comparisons are used and N = N_D otherwise; define C, A, wbar, Gamma in bullets after it (as in
   App. B "The constants in words").
6. Move the inline definitions of Gamma_y, Gamma_a, gamma_x (paragraph before Thm 3.3) into the Overview.
7. Cor 3.4: give the effort formula its own display; add "in words: about (information gain)^2/eps^2,
   never more than (m+d_a) x (information gain)/eps^2, and no d".
8. Prop 3.5: split into (a) the lower bound for every learner and (b) the PM-MR upper bound, one line each.
9. Table 1 caption: keep the bold message; move symbol definitions to a pointer to Table 4.

---------------------------------------------------------------------------------------------
## Fixes after notes/79 (adversarial review) — all applied with the note's LaTeX
1 (ERR) Thm A.2 both-bounds-on-one-instance -> "expected regret >= Delta/2 on one of ..., and regret >= Delta/2 w.p. >= 1/2 on one of them (possibly the other)".
2 (ERR) "(LOC) holds once the round is long enough" -> holds for long rounds provided the information gain grows slower than sqrt(n) and the simulations keep wbar sqrt(N_D) bounded (Suppl. Thm S2.5).
3 (ERR) C_R bullet -> correction kappa_R zeta_R with zeta_R<=1 for long rounds when also wbar+ <= N_D^{-1/2}; Cor B.3 -> same proviso with pointer to Suppl. Cor S2.10(a).
4 (ERR) determinant sentence -> det(I+P+Q) <= det(I+P)det(I+Q) for PSD P,Q.
5 (ERR) Thm B.1(a) -> "best candidate survives round 1"; sigma-bar_1 over all pairs of candidates after round 1; overview paragraph now says the best design is never removed once burn-in holds.
6 option (A) added to Thm B.1, Cor B.6, Prop B.10, Prop B.11(i).
7 "logit errors" -> response-probability biases mu(u_i+e_i)-mu(u_i), norm <= (wbar/4) sqrt(n^D_r).
8 A_R bullet -> "for lambda of order one".
9 Prop A.1(b) -> requires B_g, L, B_a > 0; existential form with the explicit pair.
10 Thm A.3 class -> y->y_1 with norm <= B_g, L>=1, B_a>0.
11 Remark A.4 -> "numerically ... (numerical estimates, not proved bounds)".
12 Prop A.5 -> cube map exists for X=[0,1]^d, d>=m, Matern k_x, Y ⊇ [-B_h,B_h]^m; matching upper bound only for nu_y>m, nu_a>d_a.
13 Remark B.2 -> adds wbar+ <~ 1/(kappa_1 sqrt G_1); smallest tested lengths 3,000 / 10,000; not reached at 100,000 for B_g=B_a=1. Cor B.3 burn-in -> "satisfying the sufficient condition of Suppl. Prop S2.6".
14 Remark B.5 -> counts are for A_R wbar+ <= eps/2; zeta_R<=1 multiplies them by O((m+d_a) log(1/eps)).
15 Remark B.8 -> "up to an additive correction zeta_R in the multiplier".
16 Remark B.9 -> "applies an inequality ..., stated for norm-bounded parameters, to the unconstrained fit"; delta=0.1; "below the nominal 0.1 for lambda>=0.1".
17 Prop B.7 -> fixed variance target AND tau; "cost-optimal mixed budget that guarantees this target is cheaper than the design-only budget that guarantees it iff".
18 Prop B.11 -> B_h added to hidden constants; (ii) regime eps <= 4^{-nu} s/(2 C_phi).
19 Remark B.12 -> "it can be 0, for example if h-hat = phi∘h with phi invertible and g∘phi^{-1} in the B_g-ball".
20 "\supp{S1.1}" -> "\supp{Section~S1.1}".
21 Table 1 a≡0 cell (main text, not mine): style editor should add "(Suppl. Cor. S2.13)".
23 Table 5 overflow fixed (middle cell shortened; rows now "d_a variables under A7" and "gain of h (d variables), amplified by A_R"). No overfull boxes remain in the theory appendix.

## Style pass (user rules, skills/ml-paper-writing-style §2, §5)
Removed every "In words" label/sentence; "Why ..." headings -> factual claims ("One parameter describes both comparison
types.", "The simulator's error is a bounded misspecification.", "Elimination in rounds.", "The analysis does not need the
hint."); "The constants in words." -> "The constants."; removed "pays"/"is paid", em-dashes, colon-led reveals,
"X, not Y" reveals (Prop A.5 title -> "Lower bounds with outcome comparisons"; Remark B.12 title -> "A floor of the bound
under the hint"; Remark B.9 title -> "On Theorem 4.7 of Kayal et al."). "needles" is defined once ("which we call
needles") and reused; "blind-spot gap" is defined and matches the main text's Table 1.

Build after fixes: build_theory/main.pdf, theory pp. 11-19, 0 undefined refs/cites, no overfull boxes in theory files.
Renders: renders_theory/theory_p11..p19.png.
