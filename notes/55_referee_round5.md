# 55 — Referee round 5: cold ICML review, fact-check, top-3 changes (2026-12-01)

Reader: ICML 2027 reviewer, reading `paper/icml/main.pdf` (67 pp.; main text pp. 1–8, Impact Statement p. 9) and its
sources (`main.tex`, `sections/01–07`, appendix skimmed where the main text points). Part 1 was written before opening
any project note. Part 2 checks the main text against notes/30–31, 36–41, 37–38, 44, 47, 49, 50, 52, 53–54.
Nothing was edited except this file; nobody was contacted.

Tags: **MUST-FIX** = overclaim, number mismatch, or something that blocks submission. **SHOULD-FIX** = accuracy or
clarity. **OK** = checked.

---

## Part 1 — ICML review (cold)

### Summary
The paper models an engineer's utility as U(x) = g(h(x)) + a(x): a simulator h returns measured outcomes, g is an
unknown trade-off, and a is an unmeasured quality. The learner may simulate, ask outcome-profile comparisons, or ask
design comparisons. Theory (App. A–B): (i) without design comparisons there is a worst-case regret floor
(Thm 3.1); (ii) without a simulator, the number of design comparisons has an ε-exponent growing with d (Thm 3.2);
(iii) for an idealised round-batched algorithm PM-MR, under A7 (a depends on a known small "hint" set 𝒥), human
effort in the asymptotic bound is free of d, which is paid in simulations (Thm 3.3, Cor. 3.4); outcome comparisons
only reallocate effort (Prop. 3.5). The practical method PM-PBO (GP joint model of g∘ĥ + a(x_𝒥), Laplace, optional
outcome stage) is evaluated in pre-registered studies: five held-out BOCoDe problems lifted to d = 50 with a
synthetic bump a (0.63 vs 5.33 noise scales for preference-only BO told 𝒥); a failed pre-registered truss test
(d = 25–120); and a confirmatory truss test in which the no-outcome-comparison variant PM-PBO-SD, *not* told 𝒥, beats
two preference-only baselines at 100 comparisons (+0.94 ± 0.27 vs the stronger) while the told-𝒥 variant fails.

### Strengths
1. **Problem formulation is useful and clearly motivated.** "Partially measurable" preferences are real in
   engineering design, and the three-query-type framing (Table 2) is a clean way to organise BOPE, PBO and hybrids.
2. **Theory is coherent and honestly scoped.** The floor (Thm 3.1) and the simulator-free lower bound (Thm 3.2) give
   crisp reasons why each extreme fails; the paper states that the upper bound is asymptotic, vacuous at experimental
   budgets, and covers PM-MR, not the practical method.
3. **Unusual experimental discipline.** Three pre-registered studies, two reported failures, refutation criteria,
   independent re-analysis, problem-level intervals next to seed-level SEs, and explicit "post hoc" labels. The
   negatives (native-d parity, truss collapse, told-𝒥 failure, hybrids beating ours without the hint) are in the
   abstract and limitations, not buried.
4. **Strong baselines and ablations on the lifted problems:** a two-phase pipeline (BtR), proxy-plus-residual
   hybrids with guessed and oracle g, matched PBO with the same model class, named baselines (Theiner et al., BOAP).
   The factorial (simulator × hint, Table 4) is informative.

### Weaknesses
1. **The central thesis is not supported where it matters.** The d-free result needs A7 (the hint). The positive
   told-𝒥 evidence is one synthetic lift, h(x) = h₀(Wx), whose g∘h has 2–3 effective directions, with the same
   synthetic bump on x₁..x₃. On the one natural high-d family (trusses), told the exactly-correct hint, the method
   was not reliably better than PBO and the frozen method collapsed. The configuration that passed (not told 𝒥) is
   outside the corollary. Theory and evidence support different claims.
2. **Missing baseline that targets the lift.** PBO "told 𝒥" must still learn g∘h over 50 ARD dimensions, while g∘h
   is effectively 2–3-dimensional. A PBO with a low-dimensional embedding / sparsity prior (e.g. SAAS-, REMBO- or
   linear-projection-style kernel) would test whether the 4.70 gap is about the simulator or about PBO's kernel. The
   authors acknowledge this (Lim. 3) but do not run it.
3. **Method contribution is thin and partly self-refuted.** The distinctive three-query method is recommended
   against ("outcome comparisons are best left out"), yet every headline table and Fig. 1–3 report PM-PBO *with*
   the outcome stage. A plain BOPE-then-refine pipeline recovers 3.9 of the 4.7; the remaining 0.82 is significant
   on one problem after Holm. Without the hint, simpler proxy hybrids beat the method. The robust idea left (a
   joint GP of g∘ĥ + a learned from design comparisons) is close to composite BO plus a residual.
4. **Theory–practice gap.** PM-MR (finite candidates, frozen ĥ, rounds, known B) is not PM-PBO; the burn-in is
   10³–10⁹ comparisons on a toy; the experiments use Matérn-5/2 with d ≥ 25, where the kernel corollaries give no
   rate. The experiments never test the corollary's actual prediction (comparisons needed to reach ε vs d, and
   simulations scaling with d); they report regret at a fixed budget and a fixed simulation budget 2(d+1)+50.
5. **The natural-problem positive is modest and narrow:** 0.94 ± 0.27 noise scales over the stronger PBO, only at
   100 comparisons (not at 20), on three trusses with one load case and one g, confirming a post hoc pick; on 5 of
   6 cells near-maximisers of g∘h are nearly optimal for U, so the test mostly measures optimising g∘h; ≈200
   unbudgeted simulations per run vs 0 for PBO.
6. **Clarity.** The argument does not build simply in §5. The abstract has ~12 numbers and four method/setting
   qualifiers; the reader must track PM-PBO, PM-PBO-SD, PM-MR, BtR, two proxy hybrids, matched PBO, "the stronger
   earlier PBO", PBO-EUBO, Theiner, BOAP, told/not told. §5.6–5.7 read as a lab notebook of registered outcomes
   (verdict lists, Holm p, "the failure turns on one valid run") rather than as an argument. Fig. 1 shows "an
   earlier version of our method".
7. **Unfinished submission artefacts.** Visible violet "[Author check: …]" boxes in the Impact Statement, a
   placeholder AI Use Statement, author checks in App. overview/C/B, "five references could not be verified", and
   "not yet adversarially reviewed" in §5.3. As submitted this risks desk rejection.

### Questions for the authors
1. How does PBO with a low-dimensional embedding or sparse-axis prior do on the lifted d = 50 problems, told and not
   told 𝒥?
2. Can you show, from existing logs, the number of comparisons needed to reach a fixed regret ε as a function of d
   (the quantity Cor. 3.4 bounds), for PM-PBO-SD and PBO?
3. Why does the hint hurt on the trusses? Is the told-𝒥 failure explained by outcome-model error outside 𝒥 (your
   Remark NH:rem:hintfloor), and is that error measurable on the lifted vs truss cells?
4. With the outcome stage recommended against, why are Tables 3–4 and Figs. 1–3 headlined with PM-PBO rather than
   PM-PBO-SD?
5. On the trusses, what is the regret of a BO-on-g∘ĥ-only baseline with the true g (i.e. ignoring a)? If it is
   close to PM-PBO-SD, the truss test is not about partial measurability.
6. Do any results hold with a real (non-synthetic) unmeasured quality other than RE42's held-back objective?

### Scores
- Soundness: 3/4 (theory and statistics careful; claims mostly scoped; gap between analysed and run algorithms).
- Presentation: 2/4 (honest but dense; placeholders; headline method ≠ recommended method).
- Significance: 2/4 (formulation useful; main thesis supported only on a synthetic lift).
- Originality: 3/4.
- **Overall: 4/10 (weak reject). Confidence: 4/5.**
- What would move me to 5–6: headline the {S,D} method consistently, give one theory–evidence map, show the
  effort-to-ε vs d curve, and add an embedding-PBO baseline. A second natural high-d problem where the hint helps
  would move me to 6+.

---

## Part 2 — Fact-check against the notes

Round-4 status (notes/52): findings 1, 2, 3, 5, 6, 7, 8, 10 applied; 4 applied (no "this paper" left in the
{S,O,D} sense); 9 applied (`app_experiments.tex:304`); 11 half-applied (g∘h sentence present, composite-BO pointer
absent). Notes/54 corrections are reflected in `app_theory_nohint.tex` (g′ in NH1, NH5 retitled, B_h dependence,
hint floor as a Remark with inf over g′).

### MUST-FIX

**M1. Submission placeholders are visible in the PDF.** `main.tex` Impact Statement `\authorcheck`, AI Use
Statement `\authorcheck` (p. 9), `app_overview.tex:10` ("Five textbook or journal references could not be
verified"), `app_experiments.tex:5` (supplementary archive), `app_theory_main.tex:863–921` (Kayal remark),
"Open issues" subsection consisting only of an author check. These must be resolved (the AI Use statement must be
written by the author) before submission.

**M2. The told-𝒥 hybrid results are used in the intro but their fairness review is still open.** §5.3 ends "These
arms were checked from raw logs, not yet adversarially reviewed"; notes/51 l.165 confirms the review is open;
notes/43 f.16 said the numbers were since recomputed independently (notes/38) but fairness was not reviewed, and
asked for that wording — not applied. The intro bullet ("Hybrids with a fixed trade-off beat ours given the true one
…, fail on two of five problems with a guessed one") and Fig. 4 rely on them. Per the project rule (every finding
gets an independent refutation attempt before reliance), either run the fairness review or replace the sentence
with "numbers independently recomputed; fairness not reviewed" and drop the hybrid clause from the intro.

### SHOULD-FIX

**S1. No-hint theory sentence omits the qualifier notes/54 required.** `03_theory.tex` ("a bound matching a lower
bound for every learner only in an idealised regime (ν>d, accurate outcome model)"). notes/54 §"Proposed corrected
statements": "matches that lower bound's order up to logarithmic and d-dependent factors". Add "in order, up to
logarithmic and d-dependent factors".

**S2. "Outcome comparisons are best left out" (Conclusion) is a recommendation stronger than the data.** Evidence:
+0.02 ± 0.08 at d = 50 (none), **+0.31 ± 0.11 helpful at d = 20** (notes/31; post hoc), cost 2.79 ± 0.73 at 20
comparisons on native d (notes/44 §2.5), collapse on TRUSS72. Suggest: "Outcome comparisons added nothing at d = 50,
helped slightly at d = 20, and drove the truss collapse; we recommend the {S,D} core."

**S3. Headline method ≠ recommended method.** Table 3, Table 4, Fig. 1 ("an earlier version of our method"), the
abstract's 0.63 and Fig. 2 caption report PM-PBO with the outcome stage; the paper recommends PM-PBO-SD. The
SD numbers exist (Fig. 2 plots them; notes/44: SD keeps +4.68 of +4.70). Not a numeric error, but a referee reads it
as "the headline method is the one you tell us not to use". See top-3 change 1.

**S4. Unbudgeted simulations on the trusses are not quantified in the main text.** §5.7 says only "Simulations are
not budgeted". notes/50 f.7: PM-PBO-SD makes ≈196 simulator calls per run vs 0 for PBO. Add the number (as §5.3 does
for d = 50).

**S5. Composite-BO pointer missing at the near-maximiser caveat** (notes/52 f.11, half applied). §5.7: "this test
mainly measures how well each method optimizes g∘h" — add "(as composite BO would; §6)" and that the SD arm ends at
3.7–5.9 s, below the 10 s cost of the g∘h maximiser (notes/50 f.7), so it is not just optimising g∘h.

**S6. Required registration wording is only paraphrased in the main text.** notes/47 §6 requires "fresh seeds
(10–29) … plus three new choices of the unmeasured members … Those seeds are not pooled into the test." The main
text has "seeds 10–29; one new member set per truss". notes/52 f.15 found the verbatim text in App. C.9, which
satisfies "paper and notes"; acceptable, but add "not pooled" to §5.7 for safety.

**S7. §5.2 sentence is unclear:** "At d=50, BOPE ends at 9.8–36.7, above 10 where the cheapest near-maximizer of
g∘h differs." RE35's 9.8 is below 10. Rewrite: "BOPE ends at 9.8–36.7; it exceeds the 10-s cost of ignoring a
where its recommendation is not the cheapest near-maximiser of g∘h."

**S8. "matches it (+0.035)" at native d** (§5.5): the frozen method vs the earlier version — say which direction
(+ = frozen better?) as for every other Δ.

### Checked and OK (numbers re-grepped against the notes)
- Held-out: 0.63/5.33, D = +4.70 ± 0.15, 4.70 ± 1.43 (n = 5 problems), +1.55 smallest pair, slope +2.13 ± 0.06,
  1.15–3.09 per log d, RE42 0.17→1.38, factorial 5.91/5.33/3.83/0.63, 0.59 ± 0.17, 3.20 ± 0.15, 2.08 ± 0.19, BtR 1.45,
  3.88 of 4.70, 0.82 ± 0.19 (notes/30–31).
- Original not-told primary passing (+2.08) and both proxy hybrids beating ours without the hint (1.24, 1.69):
  reported (notes/31 f.2, item 2 of "report" list).
- Named baselines: Theiner extension 1.77 ± 0.17 with problem-level [−0.40, 3.94]; "run, not validated"; BOAP ≥10
  behind (≥10.6 pooled, notes/37 l.254); BOAP described as reducing to BO on the proxy (notes/38 f.10–11).
- First truss study: D = −43.0 ± 16.1, per truss +0.63/−128/−1.33, −0.35 ± 0.84, 5 of 7 cells, 11.9 % vs 2.0 %,
  7/10 runs worse than centre, SD told 𝒥 cell means 1.2–6.1 with the 23.4 run (notes/36, 41, 44).
- Post hoc: "not told, lower than every PBO arm at 100; told, ahead on 2 of 3 trusses" (notes/44 §2.1–2.2).
- Confirmatory: P-pass sentence verbatim with "(20 seeds)" and "15/20 (matched 20/20)"; X = 1.98 ± 0.29,
  Y = 0.94 ± 0.27; n = 20 values +0.34 ± 0.49 / −0.01 ± 0.43; Holm 0.0027; 6/6 cells and leave-one-out; optional
  suffix allowed (+1.17); M4 in abstract, intro, §5.7 and Conclusion with Holm 0.088, −2.04 ± 2.88, median +1.45,
  15/20, TRUSS72 and H cells named, 5/120 runs above centre (one at 333) vs 0, "we do not discount it"; PM-PBO
  reference D with "consistent with, but not shown to be, the mechanism" (notes/49, 50 f.10–14).
- "lower regret, not that a was learned" and "not evidence for the d-free claim": present (notes/50 f.7, 52 f.1).
- No-hint theory: main text says no d-free guarantee and no coverage of the truss runs (notes/54 f.10). OK apart
  from S1.

### Missing negatives (none critical)
- notes/31 f.5: RE35 native violates the frozen inclusion rule (optimum beaten by ≥ 0.17). Affects only T2; check it
  is in App. C (not required in main text).
- notes/37 l.244–245: Theiner/BOAP fail their own acceptance criteria on 20–36 % of native runs, 60 % for
  `theiner_ar1_knownS_trueg` at d = 50. Main text says "run, not validated"; fine, but the appendix should give the
  percentages.

---

## Part 3 — Three highest-leverage changes (no new unsupported claims)

**1. (a) Writing/structure — make the paper about the {S,D} method, with one theory–evidence map.**
- Headline PM-PBO-SD everywhere (Tables 3–4, Fig. 2 primary line, abstract's 0.63 → its SD value, regenerate Fig. 1
  with it); move the outcome stage to one ablation paragraph ("tested, rejected"). Title/abstract framing: "simulator +
  design comparisons" with the hint as an optional accelerator.
- Add a 2×2 table: {told 𝒥, not told} × {lifted d = 50, trusses}: theory coverage (Cor. 3.4 / none) and evidence
  (+4.7 / +2.08; S1 fail / +0.94). This pre-empts "theory and experiments support different methods" by stating it.
- Cut the abstract to ~5 numbers; turn §5.6–5.7 into one section ("Natural trusses"), verdict detail to App. C.9.
- Clear all placeholders (M1) and resolve M2.
- Cost: writing only. Expected effect: +1 (to 5) with most reviewers (consistent with notes/52's estimate).

**2. (b) Cheap analyses of existing results.**
- **Effort-to-ε vs d:** from the logged checkpoints (10…100 comparisons) on the held-out d-sweep, plot the number of
  comparisons to reach regret ε ∈ {1, 2, 3} s vs d for PM-PBO-SD, BtR and PBO told 𝒥 (censored at 100). This is the
  quantity Cor. 3.4 bounds; currently no figure tests it. Label as descriptive (not registered).
- **SD numbers in Tables 3–4** (data exist; notes/44 recomputed them).
- **Why the hint fails (exploratory):** per cell, compare value of 𝒥 (told − not told) with the outcome-model error
  of ĥ off 𝒥 (from logged simulations / ĥ predictions, or re-evaluate h at the recommendations: minutes of CPU) on
  lifted and truss cells. Ties the negative to Remark NH:rem:hintfloor without claiming a test.
- Compute: login-node minutes to <1 node-hour.

**3. (c) New experiments (engineering problems only).**
- **(i) Embedding/sparse-prior PBO baseline on the lifted held-out problems** (told and not told 𝒥; 5 problems × 10
  seeds × 2 = 100 runs at d = 50, plus d = 20). PBO runs take ~1 min each (§5.3); with a heavier kernel ≈ 5–10 min →
  ~0.5–1 node-hour on one packed CPU node. Directly answers Weakness 2 / Lim. 3; must be pre-registered with the
  pass/fail outcome reported either way.
- **(ii) A second natural high-d problem, pre-registered** (MOPTA08, d = 124; approved binary, checksum + isolated
  dir + compute node), arms PM-PBO-SD told/not told, PBO matched/stronger/told, 20 seeds × 2 member sets = 240 runs.
  The truss confirmatory block (720 runs, d ≤ 120) took ≈2.7 node-hours, so ≈1–3 node-hours plus simulator cost
  (≈200 calls/run). This is the only change that can rescue or definitively retire the told-𝒥 thesis on a natural
  problem; report whatever it shows.
- Of the three changes, 1 is the most leverage per hour; 3(i) is the most leverage per node-hour.
