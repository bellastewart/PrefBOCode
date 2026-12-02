# 65 — Referee round 6: cold ICML review, fact-check, top-3 changes (2026-12-01)

Reader: ICML 2027 reviewer. Read `paper/icml/main.tex` and `sections/01–07` (main text pp. 1–8; 73-page PDF; Impact
Statement p. 9), appendix only where the main text points or a placeholder search hit. Part 1 is based on the main
text alone. **Disclosure:** I opened notes/55 (round 5) and notes/60 (writing pass r6) before I finished Part 1, so
Part 1 is not fully blind to them. The findings in Part 1 come from the main text. Notes 55 and 60 affected only
the comparison with round 5. Part 2 checks the main text against notes/30–31, 36–41, 37–38, 44, 47, 49–50, 53–54, 56,
57 (its "Revision after review" section overrides the rest of 57) + 59, and 62–64. Nothing was edited except this file.
Nobody was contacted.

Tags: **MUST-FIX** = an overclaim, a number mismatch, or something that blocks submission. **SHOULD-FIX** = accuracy,
balance or clarity. **OK** = checked.

---

## Part 1 — ICML review (cold)

### Summary
The engineer's utility is U(x) = g(h(x)) + a(x). Here h is a simulator, g is an unknown trade-off between outcomes,
and a is an unmeasured quality. The learner can ask for simulations, for comparisons of outcome profiles, and for
comparisons of designs.

The theory has four parts:
- Without design comparisons, there is a worst-case regret floor (Thm 3.1).
- Without a simulator, the number of design comparisons has an ε-exponent that grows with d (Thm 3.2).
- For an idealised round-batched algorithm PM-MR, under A7 (a depends on a known small "hint" set 𝒥), the human
  comparisons in an asymptotic bound do not depend on d; d is paid in simulations (Thm 3.3, Cor. 3.4).
- Outcome comparisons reallocate effort; they do not reduce it (Prop. 3.5).

The recommended practical method is PM-PBO-SD: a joint GP g(ĥ(x)) + a(x_𝒥), trained only with simulations and design
comparisons. The experiments are:
- **Five held-out BOCoDe problems lifted to d = 50**, with a synthetic bump as a. Regret is 0.65 for PM-PBO-SD
  against 5.33 for PBO told 𝒥. A two-phase pipeline (BtR) recovers 3.9 of the 4.7 gap. PBO given the true lift matrix
  reaches 1.25.
- **An exploratory effort-vs-d figure.** At d = 50, the simulator methods need far fewer comparisons than PBO to
  reach regret ≤ 2. PM-PBO-SD's own effort still rises: its mean is 28 → 44.
- **Trusses.** A failed pre-registered truss test, and a confirmatory truss test. In the confirmatory test,
  PM-PBO-SD *not* told 𝒥 beats two PBO baselines at 100 comparisons (+0.94 ± 0.27 against the stronger), but not at
  20. Told 𝒥, it is not reliably better than PBO told 𝒥 (Holm p = 0.088).

### Strengths
1. **A clear and useful formulation.** "Partially measurable" preferences are real. The three query types, and the
   table that sorts them into learner classes (Table 1), organise BOPE, PBO and the hybrids cleanly.
2. **The theory is crisp about why each extreme fails, and it is scoped honestly.** The paper says that the bounds
   are asymptotic, vacuous at its budgets, and about PM-MR rather than the method that was run. It says the no-hint
   theory gives no d-free guarantee.
3. **Unusually disciplined experiments.** There are four pre-registered studies. Failures are reported in the
   abstract. Problem-level intervals sit next to seed-level SEs. Post hoc labels are used throughout. A
   theory→evidence map (Table 2) says plainly that the configuration that passed on trusses lies outside the
   corollary.
4. **Strong comparators on the lifted problems:** BtR, proxy+residual hybrids with guessed and oracle g, matched PBO,
   and an oracle PBO given the true lift matrix. The last one directly answers the obvious objection that PBO's kernel
   is the problem.
5. **Clear progress since round 5.**
   - The recommended method (SD) is now the headline.
   - The effort-vs-d quantity that Cor. 3.4 bounds is measured and reported without spin ("does not show that effort
     is independent of d").
   - The embedding question was pre-registered and run.

### Weaknesses
1. **The central thesis is still supported only by a construction built to satisfy it.** The d-free claim needs A7.
   - The told-𝒥 evidence is one linear lift, h₀(Wx), whose g∘h has 2–3 effective directions, plus one synthetic bump
     on x₁..x₃.
   - On the only natural high-d family (trusses, where 𝒥 is exactly right), being told 𝒥 did not help. It raised the
     regret of PM-PBO on 5 of 7 cells. In the confirmatory study, SD told 𝒥 failed against PBO told 𝒥.
   - The new oracle result makes the reading sharper. Giving PBO the true subspace closes 87% of the gap. The
     residual 0.62 rests mostly on RE41: without RE41 it is +0.28, p = 0.08. The lifted gain is therefore largely
     "the simulator reveals a low-dimensional linear structure". That is real, but narrower than the abstract's
     framing.
2. **The natural-problem positive is compared only with preference-only baselines.** On the lifted problems, not told
   𝒥, the paper's own simple simulator hybrids beat SD by 1.78 and 2.23 (10/10 seeds). On the trusses, not told 𝒥,
   no simulator baseline (proxy+residual, BtR, or BO on ĝ∘ĥ alone) was run. The paper also concedes that the truss test
   "mainly measures how well g∘h is optimized". So it is unknown whether the one confirmatory natural-problem pass
   is due to the method or to any use of the simulator. This is the most obvious missing experiment.
3. **The practical guidance on the hint is unclear.** The introduction tells the engineer to give the hint. The
   evidence says the hint helps hugely on the lift and hurts on trusses. The conclusion recommends "the {S,D} core"
   without saying whether to use 𝒥. A user cannot tell when to ask for the hint.
4. **There is still a gap between theory and practice.** PM-MR (finite candidates, frozen ĥ, rounds, known B) is not
   the method that was run. The burn-in is huge. Simulations in the experiments follow a fixed 2(d+1)+50 schedule, so
   the "d is paid in simulations" half of the corollary is never tested.
5. **Clarity, improved but still dense.**
   - §5.4 "Is knowing the lift subspace enough?" packs about 15 statistics into one paragraph.
   - The confirmatory-truss paragraph is a run of registered clauses.
   - The reader must track PM-PBO, PM-PBO-SD, PM-MR, BtR, BtR-40, two proxy hybrids, matched/stronger/told PBO,
     oracle PBO, learned-embedding PBO, HeSBO, PBO-EUBO, a Theiner "adaptation" (proxy+residual) and a Theiner
     "reimplementation" (AR1), plus told/not told.
   - The two Theiner-derived arms give opposite verdicts, and nothing in the text explains why.
   - Fig. 1 still shows "an earlier version of our method".
6. **Submission artefacts are still visible.** These are:
   - the Impact Statement author check;
   - the AI Use Statement author check;
   - the supplementary archive author check (App. C);
   - the Kayal remark inside an author-check box (App. B);
   - an orange "[CHECK: routine; the reduction to 𝒮 should be written out once in the paper's appendix]"
     (`app_theory_main.tex:995`);
   - draft-provenance phrases ("first-draft multiplier", "an earlier draft of this remark", "ported from the two
     reviewed theory drafts", "we believe").

   This is a desk-reject risk.

### Questions for the authors
1. On the confirmatory truss cells, not told 𝒥, how do the guessed-linear proxy+residual hybrid, BtR and BO on ĝ∘ĥ
   (true g, ignoring a) compare with PM-PBO-SD?
2. On the trusses, does PM-PBO-SD told 𝒥 ever beat PM-PBO-SD not told 𝒥? When should a practitioner give the hint?
3. Is the told-𝒥 failure on trusses explained by ĥ error? The appendix reports about 10× larger ĥ error on trusses
   than on the lifted problems. Can that be a stated, testable precondition (e.g. a cross-validated ĥ error threshold)?
4. Is there any natural (non-lifted) high-d engineering problem on which the hint helps?
5. Why does the Theiner-style proxy+residual with true g beat yours by 0.27, while the Theiner AR1 reimplementation
   with true g trails yours by 1.77?

### Scores
- Soundness: 3/4. Careful statistics and theory, honestly scoped. The analysed and run algorithms differ.
- Presentation: 2.5/4. The argument now builds: extremes fail → theory → method → evidence map. Placeholders and
  dense §5.4/§5.6 remain.
- Significance: 2/4. The formulation is useful. The told-𝒥 thesis rests on one synthetic lift. The natural-problem
  pass is outside the theory, and it lacks simulator baselines.
- Originality: 3/4.
- **Overall: 5/10 (borderline reject). Confidence: 4/5.**
- **Compared with round 5 (4/10): up one point.** All four items that round 5 said would move it to 5–6 were done:
  SD headlined, the theory–evidence map, the effort-vs-d figure, and the embedding/oracle baseline. They were reported
  honestly, including the unfavourable parts (SD's effort rises; the oracle closes 87%).
- What would move me to 6+:
  - a second natural high-d problem where the hint helps; or
  - an explicit reframing that makes the paper's claim "simulator + design comparisons", with the hint as a
    conditional accelerator, plus simulator baselines on the trusses.

---

## Part 2 — Fact-check of the main text against the notes

**Round-5 status (notes/55).**
- Applied:
  - M2: the K7 fairness review was done (notes/56), and its F1–F6 corrections are in §4, §5.4 and the intro.
  - S1–S8, and top-3 item 1 (SD headline, Table 2, merged §5.6).
  - Top-3 item 2: SD in Tables 3–4, and the effort figure per notes/57 R1–R2.
  - Top-3 item 3(i): embedding, notes/62–64.
- Not done: top-3 item 3(ii), a second natural problem.
- Partly done: M1 (placeholders), see M1 below.

### Numbers re-checked: OK
- **Held-out (notes/30–31).**
  - 0.63 / 5.33; D = +4.70 ± 0.15; 10/10 seeds; 50/50 pairs; 4.70 ± 1.43 (n = 5); slope +2.13 ± 0.06.
  - Per-problem rise of 1.15–3.09 per log d; RE42 0.17 → 1.38; BOPE at d = 50 9.8–36.7; cost 549 s vs 62 s (≈9 min
    vs 1 min).
  - N_O ≈ 15; RE61 −6 to −8 at 20 comparisons; leads from 20 pooled.
  - Not-told primary +2.08 ± 0.19; hybrids 1.24/1.69 (2.59/2.14 vs 3.83).
  - BtR 1.45, 3.88 of 4.70, +0.82 ± 0.19 (Holm-significant only on RE42 1.99: unadjusted 0.002 × 5 = 0.01;
    0.027 × 4 > 0.05).
  - Factorial 5.91/5.33/3.83/0.63, 0.59/3.20.
  - Table 3 SD and D_SD columns agree with notes/30 table and notes/44 §2.5 to rounding. The caption's "5–18×" holds
    (SD 5.1–14.3; PM 5.0–18.1).
- **SD (notes/44 §2.5, 57 R5).** 0.65; +4.68 ± 0.16; not told 4.37, +1.54 ± 0.28; 3.72 ± 0.28; SD − PM not told
  0.54 ± 0.32 (6/10 seeds); level told (0.02 ± 0.08); d = 20 +0.31 ± 0.11 (p = 0.014).
- **Effort (notes/57 R1–R2).** KM medians 30/30/40/40 (SD), 40 throughout (PM), 30/50/80/>100 (PBO told); means
  28 → 44 (+15.8 ± 1.9), PM +4.2 ± 2.3; PBO +60 to +67 at every ε; ε = 1/3 median rises 30 → 60 and 20 → 40. The
  disclosure "targets fixed after 20/40/60 regrets seen" is present. "Flat" and "d-free" are never used for SD.
- **K7 hybrids (notes/56).** 0.36 vs 0.63; 0.27 ± 0.07, 9/10 seeds, significant on two problems; guessed hybrid
  0.11/0.22/0.40, 14.4/4.1, split 14.28 and 4.02; "best arm without oracle information"; residual-on-x_𝒥 wording
  (F3); "two of four predictions refuted" (F4); SD 0.29 ± 0.06, 1.78/2.23.
- **Named baselines (notes/37–38).** Theiner extension 1.77 ± 0.17, problem-level CI includes 0, "not validated";
  BOAP ≥ 10 behind; PBO-EUBO leads at R20 (−0.86) and trails at R100 (+0.51).
- **First truss study (notes/36, 39–41, 44).** D = −43.0 ± 16.1; +0.63/−128/−1.33; −0.35 ± 0.84; 5 of 7 cells (PM
  told vs not told, notes/36 §5); 11.9% vs 2.0%; 7/10 runs worse than the centre on both 72-bar cells; SD told 1.2–6.1;
  the 23.4 run vs centre 11.30 (notes/36 l.46).
- **Confirmatory truss (notes/47, 49, 50).** P-pass sentence with "(20 seeds)" and "15/20 (matched 20/20)" (notes/50
  f12); 1.98 ± 0.29 / 0.94 ± 0.27; n = 20 values +0.34 ± 0.49 / −0.01 ± 0.43; Holm 0.0027; 6/6 cells and
  leave-one-out; descriptive told-PBO suffix; M4 with 0.088, −2.04 ± 2.88, median +1.45, 15/20, TRUSS72 and new
  members; 5/120 runs worse than the cube centre, one at 333 (notes/50 f10); PM reference on 2 of 3 trusses with
  "consistent with, but not shown to be" (f14); ≈196 simulations; "not that a was learned" and composite-BO pointer
  (f7); SD cell means 3.7–5.9 (3.66–5.86).
- **Embedding (notes/62–64).**
  - P1 0.62 ± 0.16 and P2 0.60 ± 0.15, p = 0.002, with "mean difference positive in 4/5" (never "consistently").
  - G = 0.87 [0.80, 0.93]; RE41 +1.98 and RE61 +0.86 the only Holm-significant (against SD, only RE41); without RE41
    +0.28, p = 0.08.
  - RE41 corner clause; learned embedding 4.69, p = 0.001, with the mandatory "failed its development check"
    disclosure, not in a results table.
  - HeSBO narrowed to a single subspace; REMBO/ALEBO/BAxUS stated as untested. All as notes/64 required.
- **No-hint theory (notes/53–54).** "Matches … in order, up to logarithmic and d-dependent factors, only in an
  idealised regime (ν > d, accurate outcome model); no d-free guarantee; does not cover our truss experiments." OK.

### MUST-FIX
**M1. Visible placeholders remain** (round-5 M1, partly resolved):
- `main.tex` Impact Statement `\authorcheck`;
- the AI Use Statement `\authorcheck`, which the author must write;
- `app_experiments.tex:5`, the supplementary archive;
- `app_theory_main.tex:863–921`, the Kayal remark in a violet box;
- **`app_theory_main.tex:995` `\CHECK{routine; the reduction to 𝒮 should be written out once…}`**, which renders in
  orange and is **not** on notes/60's remaining-items list.

Also remove draft-provenance wording:
- `app_theory_main.tex:369` "first-draft multiplier";
- `:916` "An earlier draft of this remark";
- `app_overview.tex:10` "ported from the two reviewed theory drafts";
- `app_theory_setting.tex:511` "we believe".

### SHOULD-FIX
**S1. Overstated "effort" wording in §4 (notes/57 R1).**
- Current text: "With the stage, effort was nearly flat in d … without it, effort grows mildly with d."
- The data:
  - PM's mean is flat only at ε = 2–3. At ε = 1 it rises +17.6 ± 3.7 (46 → 64).
  - SD's mean rises 56% (28 → 44), and its ε = 1 median doubles (30 → 60). "Mildly" understates this.
- Suggested: "With the stage, mean effort to regret ≤ 2 rose little with d (partly by its schedule; more at ε = 1);
  without it, it rose from 28 to 44 comparisons — far less than PBO's 34 → 100."

**S2. The hint's value for SD on trusses is never stated, although the abstract claims "the hint did not help".**
- In the confirmatory study, SD told 𝒥 has a higher mean regret than SD not told 𝒥 in **6/6 cells** (4.58 vs 4.51,
  5.10 vs 4.86, 3.76 vs 3.66, 21.60 vs 4.04, 6.28 vs 5.86, 6.05 vs 5.24; notes/49 §4 table, descriptive).
- In the main text, the only support for the abstract's claim is the comparison with PBO told 𝒥, plus PM's 5-of-7
  from the first study.
- Add one descriptive sentence. It strengthens the honesty of the abstract's claim and answers Question 2.

**S3. No practical guidance on when to use the hint (intro vs evidence).** The introduction's thesis says "ask the
engineer for the small set of variables". The evidence says this helps where ĥ is accurate (the lifted problems) and
hurts on trusses. notes/57 R3 has an appendix-only, exploratory finding: ĥ error was about 10× larger on the trusses
(0.13–0.46 vs 0.005–0.065). Bring the R3 recommended sentence into §5.6, labelled post hoc and not evidence for the
floor. Make the conclusion's recommendation conditional: "{S,D}; add 𝒥 only when ĥ is accurate".

**S4. Pre-registered mandatory text is missing where the oracle appears in the intro and in Table 2** (notes/62:
"mandatory wherever the oracle appears" / "beside any oracle result"). §5.4 has it in condensed form. The intro
("1.25 if it is also given the true lift, an oracle") and Table 2 ("oracle PBO given W: 1.25") have neither the
reference statement nor the information asymmetry. Minimum fix: add "(a reference; no method observes W; §5.4)" in
both places.

**S5. The abstract omits the oracle result,** although it bears directly on the 5.33 baseline (87% of the gap is
closed by the true subspace). A reviewer who finds it in §5.4 will read the omission as selective. Suggested: add
"(1.25 if preference-only BO is also given the true lift)", and shorten elsewhere, e.g. drop "(0.63 for the
pre-registered variant …)" to a parenthetical "0.63 registered".

**S6. §5.2 "our method beats BOPE by 10.26".** This is the breadth study, run with the earlier version
(`ours_v2_beta1`, notes/24). §5.5 says "with an earlier version of our method" for the same study. Say so in §5.2
too.

**S7. "Every other truss prediction failed too" (§5.6).** C5 "failed" in the favourable direction: not told 𝒥, PM
beat PBO by +1.87 ± 0.47, above the predicted (0, 1) band (notes/36 §5). Literally true, but it hides the one positive
that seeded the confirmatory test. Add "(one, C5, by being better than predicted)".

**S8. Limitation (7), "About 150–200 simulations per run".** The schedule is 2(d+1)+50, which is ≈292 at d = 120
(the truss mean is 196). Write "2(d+1)+50 simulations (≈150 at d = 50, up to ≈290 on the 120-bar truss)".

**S9. Two Theiner-derived arms with opposite verdicts, unexplained.** §4 has the "adaptation" (proxy+residual,
oracle beats ours by 0.27). §5.5 has the "reimplementation" (AR1 + EUBO, oracle trails by 1.77; fails its acceptance
test in 30/50 runs, notes/37–38). Add one clause in §5.5: "unlike the proxy+residual adaptation of §4, this keeps the
published AR1 model and EUBO, and failed its pre-written trace test in 30 of 50 runs".

**S10. §5.3 "Both are roughly flat in d on four problems".** The flatness criterion was the analyst's own, set after
the fact (notes/31 item 4: "must not appear as a confirmed finding"). Add "(exploratory)". Note also that
notes/57 R1 shows that at ε = 1 SD's effort is not flat.

**S11. Fig. 1 still shows "an earlier version of our method"** (round 5). Regenerate it with PM-PBO-SD, or keep the
dots out.

### Missing negatives (in the appendix, absent from the main text; acceptable unless noted)
- The S1 failure on trusses turns on one valid run (notes/50 f11). Without seed 20, S1 would pass (Holm 0.030, mean
  +0.79). The main text gives the median (+1.45) and 15/20, which is balanced. OK.
- TRUSS25's utility optimum is infeasible under BOCoDe's displacement limit, and on the 72/120-bar trusses the "peak
  utilisation" outcomes are mostly the KS constant (notes/39 f3–f4). This is disclosed in App. C. The main text calls
  the trusses "natural". Add "(natural design variables; registered g, see App. C)" or similar.
- No simulator baseline was run on the trusses (Weakness 2). It is not hidden, but it is not acknowledged either. Add
  it to Limitations unless top-3 #1 is run.
- The effort target ε = 2 is the one that gives SD the flattest median (notes/57 R0). The caption mentions ε = 1/3.
  Adding "ε = 2 is the most favourable of the three for SD" would complete the disclosure.

---

## Part 3 — Three highest-leverage remaining changes

**1. New experiment (cheap): simulator baselines on the confirmatory truss cells, not told 𝒥.**
- Arms:
  - the guessed-linear proxy+residual (`residual_two_phase_lin`, not told);
  - BtR, not told (BOPE 20 outcome comparisons, then ĝ frozen + 80 design comparisons on x);
  - BO on ĝ∘ĥ only, or the true-g proxy without residual, as the "composite BO" reference the paper invokes.
- Setup: the 6 confirmatory cells, the same seeds 10–29, frozen code, pre-registered with a prediction and its
  refutation. 3 arms × 6 cells × 20 seeds = 360 runs. The hybrids cost about 0.6× an SD run (322–387 s vs 549 s at
  d = 50). The 720-run confirmatory block took 3 nodes × 55 min ≈ 2.7 node-hours (notes/48).
- Estimate: **≈1–1.5 node-hours on 1–2 fully packed CPU nodes, interactive QOS**.
- Why: this is the obvious reviewer question (Weakness 2, Question 1). If SD beats them, the one natural-problem
  pass becomes evidence for the method. If not, the paper must say "any simulator use helps; ours is not needed
  there", and it is better to learn that now.
- Report the result either way.

**2. Writing, plus cheap analysis of existing logs: make the hint conditional and clear the artefacts.**
- Clear every M1 placeholder, including the missed `\CHECK` at `app_theory_main.tex:995`. The AI Use and Impact
  statements are for the author.
- Reframe the thesis sentence (intro, conclusion) as: "simulator + design comparisons; the hint accelerates it when
  ĥ is accurate". Add the S2 sentence (told vs not told SD on trusses, 6/6 cells worse) and the notes/57 R3 ĥ-error
  sentence (S3). These are login-node minutes from existing logs and notes.
- Apply S1, S4–S10. Regenerate Fig. 1 with SD (S11; one run, minutes).
- Compress §5.4's oracle paragraph to three sentences, with the rest in App. C.11.
- Cost: writing only, plus under an hour of CPU. Expected effect: removes the desk-reject risk and the "practical
  guidance" objection. Worth about +0.5 with most reviewers.

**3. New experiment: a second natural high-d engineering problem, pre-registered, told and not told 𝒥.**
- Problem: MOPTA08 (d = 124; approved binary: checksum + isolated directory + compute nodes only). Use m ≈ 3
  outcomes (mass + aggregated constraint violation) and a synthetic bump on 3 rule-chosen variables, as on the
  trusses.
- Arms: SD told / not told; PBO matched / stronger / told; the guessed proxy+residual not told (from change 1).
  6 arms × 20 seeds × 2 member sets = 240 runs, ≈300 simulations each.
- Estimate: **≈1.5–3 node-hours, plus binary-evaluation time** (scale from the truss block: 720 runs ≈ 2.7
  node-hours at d ≤ 120).
- Why: this is the only change that can rescue the told-𝒥 thesis on a natural problem, or retire it. If it fails
  again, follow "experiments drive theory": retitle and reframe the paper around {S,D} with the d-free corollary as
  explanation for the lifted regime, and state an accurate-ĥ precondition for A7's benefit.

Order: change 1 gives the most leverage per node-hour, change 2 the most per hour of writing, and change 3 is the
only one that could raise significance to 6+.
