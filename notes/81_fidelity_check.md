# 81 — Fidelity check after cuts + style pass (2026-12-01)

Independent checker; paper not edited. Current: paper_work/icml/ ; previous: paper_backups/icml_before_cuts_20261201/.
Numbers checked against notes 24, 26, 30, 36, 37, 47, 49, 50, 56, 57, 59, 62–64, 67, 71, 72 (and the pre-cut appendix tables).
Verdicts: ERROR (false, mislabelled, or breaks a registration rule), OVERCLAIM (stronger than the evidence or a removed
qualifier), OK.

## A. Editor-flagged items

1. **OK: Table 2, 5.63.** This is the "earlier PBO" mean over the six confirmatory cells (seeds 10–29, tab:app-simb-cells).
   That arm is the registered "stronger" comparator (Δ2) and has the lowest PBO mean on those cells (matched 6.67,
   PBO given 𝒥 5.86). It is consistent with the sources: SD 4.69 + P2 0.94 = 5.63 (notes/49, 71). It is the right
   quantity and the same cells and seeds as BtR's 3.60 (notes/71/72).
   Suggested addition: BtR vs PBO comes from two studies and was never tested, so the caption should say so. The caption also says
   "(lifted problems at d=50)" but does not describe the truss row. Fix: append to the caption "Trusses: mean over the six
   confirmatory cells, 20 seeds; BtR and PBO come from the fifth and third studies (same cells and seeds; descriptive)."
2. **OK: +1.54 removed.** This was SD-not-given vs PBO-not-given on the lifted problems (5.91 − 4.37). No remaining sentence needs
   it. Table 3 still gives both levels, and the lifted 𝒥-unknown row of Table 2 now uses the proxy hybrid.
3. **OK (optional restore): 290 removed.** No claim depends on it, and the truss cost is still given ("about 196 simulations per
   run"). Because the trusses are a headline setting, consider restoring it in the Limitations: "about 150 at d=50 and
   290 at d=120."

## B. Theorem statements

4. **OK: Thm 3.3.** It is the same as the pre-cut version (β[A+B] was rewritten as βA+βB, x̂ was named, and the underbraces were
   dropped). It still matches M:thm:main(b) up to the constant c and the (LOC) condition. Both versions left (LOC) implicit
   in "after a burn-in round", so this is unchanged.
5. **OK: Cor 3.4.** The assumptions, quantifiers and conclusion are identical. The only change is "hint variables" → "relevant
   variables". It matches M:cor:C1 + M:cor:net (Õ((γy+γa)min{γy+γa, m+da}/ε²)), and the simulation condition is stated in
   the next paragraph.
6. **OK: Thm 3.1, Thm 3.2, Prop 3.5.** They are verbatim from the pre-cut version and consistent with S:thm:T2a ("but not its
   sign" = "up to its sign"), S:thm:sep(ii) and S:prop:ND + M:cor:ND. The new proof-idea paragraphs agree with the
   appendix proofs. The sentence on the no-relevant-variables result matches NH:prop:const (i)/(ii).

## C. Pre-registered sentences

7. **ERROR (notes/47 §7 M4): the abstract dropped the negative for known relevant variables on the trusses.** The registration says
   "Told them, it was not reliably ahead … The told-𝒥 thesis is not supported on the trusses. This must appear in the
   abstract-level summary of the truss block". The pre-cut abstract had "the hint did not help on the trusses", but the new
   abstract has no equivalent. Fix: after "…after 100 comparisons." in the abstract, add "Given the relevant variables, it
   was not reliably better than preference-only BO given them."
8. **ERROR (notes/47 §7 and notes/67 §7): "the n = 20 values are shown beside it" is no longer met in the main text.** The §5.5 text
   says "It holds at 100 comparisons but not at 20" without the values. Fix: "…but not at 20 ($+0.34\pm0.49$ and
   $-0.01\pm0.43$)". For the simulator baselines, add "(at 20 comparisons \oursSD\ was ahead of the hybrid by 7.27 and of
   BtR by $8.19\pm3.84$, before BtR's first design comparison)".
9. **OVERCLAIM (notes/47 §6 required wording): the main text no longer says that the confirmatory hypothesis was formed post hoc.** The
   registered sentence includes "The pattern was first seen post hoc on seeds 0–9 of the same trusses", and the pre-cut main text
   had it. The main text now says only "pre-registered confirmatory study on fresh seeds". Fix: add "The pattern was first
   seen post hoc on seeds 0–9 of the same trusses."
10. **ERROR: app_truss_simb.tex Disclosure (i) says "(stated in the main text)", but the main text no longer states it.** That
    disclosure is notes/67's context sentence, required in every outcome ("SD's results on these cells were already known
    when this comparison was registered"). Fix: in §5.5 after "…comes from the 120-bar truss.", add "(\oursSD's results on these
    cells were known when these baselines were registered)."
11. **ERROR (notes/62 §5): the embedding disclosures in App. C.6 are not verbatim, and part of them is missing.**
    (a) The mandatory S1 disclosure "it is a documented MAP failure, not a tuned embedding baseline" is missing (only "had
    already failed its development sanity check" remains).
    (b) The S1 mechanism clause (median share_A 0.10 vs 0.2) was cut, although its condition was met (notes/63 §3).
    (c) The scope qualifier "mandatory with any embedding statement" (REMBO/HeSBO/ALEBO/BAxUS, fully Bayesian,
    non-linear embeddings, other problems; SAAS not run) was cut (78 log).
    Fix: restore all three verbatim in App. C.6.
12. **OVERCLAIM (notes/63 P1 wording): §5.4 attributes the remaining gap to the simulator alone.** The new text reads "The simulator provides
    more than the lift subspace … The simulations also provide the nonlinear map h0 and a model of g". The registered
    sentence adds "together with every other difference between the two methods", and "mostly on two problems" (RE41,
    RE61; +0.28±0.16, p=0.08 without RE41) was dropped from the main text. The registered reference/asymmetry
    statement (a reference, not a competing method; ours runs ≈150 simulations) is also absent beside the oracle result.
    Fix: "…0.62±0.16 higher than that of \ours\ (pre-registered, one-sided p=0.002; mostly on two problems). The oracle is a
    reference, not a competing method: it gets W at no cost, while \ours\ runs about 150 simulations. The gap reflects
    what the simulations give beyond the subspace, such as h0 and a model of g, together with every other difference
    between the methods."
13. **OK.** The paraphrases of the truss confirmatory primary (0.94±0.27, Holm 0.0027, 6/6 cells), the "not supported" sentence for known relevant variables, H1 SD-better
    (4.15±0.49; "comes from the 120-bar truss" is weaker than the registration), oracle clause A (0.84±0.22) and H2
    (1.10±0.23) are not stronger than the registered sentences quoted in C.5/C.7. One nit: "Among simple simulator baselines, \oursSD\ has
    lower regret than…" sits close to the phrase that notes/67 bans as a group claim. Suggest "\oursSD\ had lower regret than
    proxy plus residual with a guessed trade-off…".

## D. Framing

14. **OVERCLAIM: "in every high-dimensional setting" (intro bullet 4, Table 2 caption, conclusion) and the abstract's "every
    high-dimensional problem set".** The paper's own "setting" rows include "Trusses, 𝒥 known". In that setting no instance
    given 𝒥 beat PBO given 𝒥 (SD 7.89, PM 35.70 vs 5.86; S1 FAIL; first study refuted). That row was dropped from Table 2. The
    claim is true only per problem family, and only with the best instance taken across information conditions (BtR not given 𝒥: 3.60).
    BOPE on the trusses comes only from the first study (seeds 0–9). BtR vs PBO and proxy vs PBO are descriptive, not
    registered tests.
    Fix: use "On both high-dimensional problem families (lifted problems, trusses), the best instance had lower regret than both
    prior extremes (descriptively)". Restore a Table 2 row "Trusses, 𝒥 known & (×: needs accurate ĥ) & none & SD 7.89 vs 5.86
    (not supported)", or change the caption to "…in each setting except trusses with 𝒥 known".
15. **OVERCLAIM: the schedule recommendation confounds the problem family with knowledge of 𝒥.** The sentences are the abstract's "Which schedule is best therefore depends on
    whether the relevant variables are reliably known", §5.5's "Without them, as on the trusses, the two-phase schedule is the
    strongest", and the conclusion's "Without them … we recommend a two-phase schedule". On the lifted problems without 𝒥 the
    proxy hybrids were best (2.59, 2.14), and BtR was not run there (app C.7: "no lifted counterpart"). BtR given 𝒥 was not run on
    the trusses. Fix (§5.5): "On the trusses, without them, the two-phase schedule was strongest; on the lifted problems without
    them, the proxy hybrids were (BtR was not run there)." Make the abstract and conclusion "Which schedule was best differed
    between settings" and qualify the recommendation as "as on the trusses".
16. **OK: "our joint method has the lowest pooled regret among methods without oracle information" (lifted, 𝒥 given).** PM 0.63 / SD 0.65 vs
    BtR 1.45, BtR-40 1.27, guessed proxy 3.85, Theiner (true g, so oracle info) ≈2.4, BOAP ≈+17, embedding arm worse
    than PBO. The oracles are PBO+W 1.25 and true-g proxy 0.36. True. "Pooled" is needed: the guessed proxy is lower on RE34/35/61.
17. **OVERCLAIM (minor): abstract.** "In pre-registered experiments … our joint method reaches 0.65" uses SD's post hoc
    value. Fix: "…reaches 0.65 (post hoc; the pre-registered variant 0.63)…".
18. **OVERCLAIM: §5.1 "pre-registered every test reported below before running it".** SD vs BtR (0.80±0.16; notes/57)
    and the 𝒥-given proxy arms in Table 3 (run after the held-out analysis, App. C.1 disclosure 4) are post hoc and are not
    labelled as such in §5.4. Fix: "pre-registered every confirmatory test before running it; other analyses are marked
    post hoc", and add "(post hoc)" after "$0.80\pm0.16$" and to the Table 3 proxy rows.
19. **OVERCLAIM (mild): ĥ error as the explanation.** The sentences are the intro's "helped greatly on lifted problems, where the outcome model was accurate, but … not on
    the trusses", §5.5's "error … 10 times larger … and the guarantee needs an accurate ĥ", the conclusion's "where the outcome
    model was less accurate", and the new "which makes ĥ harder to learn" (14–34 directions). The pre-cut text had "(untested)". notes/57 says it is
    a between-family contrast and that within a family the error did not predict the value of 𝒥. NH:rem:hintfloor says "we do not use
    this remark to explain the truss results". Fix: add "(a between-family contrast, not shown to be the cause)" in §5.5,
    and change "makes ĥ harder to learn" to "may make ĥ harder to learn".
20. **OVERCLAIM (minor, ambiguity was already there): §5.3** "rises by 16±2 for \oursSD\ and by 60 to 67 for PBO at each of the targets 1, 2 and 3".
    The 16±2 is target 2 only (targets 1 and 3: +26.4, +13.2). Fix: "by $16\pm2$ for \oursSD\ at target 2 (13 to 26 across
    targets) and by 60 to 67 for PBO at each target".

## E. Renaming ("hint" → "relevant variables")

21. **OK.** No "hint" remains in the main text or appendix prose. Exceptions: verbatim registration quotes ("told"), which are explained by
    the footnote in C.5, plus file and label names. Defining 𝒥 as "the relevant variables of a" (§2) keeps the meaning. No sentence
    changed meaning. 04_method's "design comparisons on 𝒥" is unchanged from the pre-cut text.

## F. Negatives that qualify headline claims

22. **OVERCLAIM (weakened negative): the failure of the frozen method in the first truss study is gone from the main text.** The pre-cut §5 had "First
    study: the frozen method failed … worse in all 10 seeds, D=−43.0±16.1; collapsed on the 72-bar truss". Now it reads only
    "the joint methods were not reliably better than PBO given the same variables, in either the first or the confirmatory
    truss study". That is a refuted primary (0/10 seeds) described as "not reliably better". Fix (§5.5): "In the first truss study the
    pre-registered test failed: \ours\ given them was worse than PBO given them in all 10 seeds ($D=-43.0\pm16.1$; collapse on
    the 72-bar truss; $-0.35\pm0.84$ without it); in the confirmatory study \oursSD\ given them was not reliably better (Holm
    $p=0.088$)."
23. **OK.** BtR strongest on the trusses (1.10±0.23) and the oracle hybrid ahead (0.84) are kept in the abstract, intro, §5.5 and
    conclusion. The hybrids ahead without 𝒥 on the lifted problems are kept in §5.4.
24. **OVERCLAIM (lost qualifiers): the small-problem tie and the scope limits have left the main text.** The native-d tie (PBO level or nominally ahead;
    failed native test −0.05 [−0.30, 0.20]) now appears only in App. "Other checks". No main claim depends on it, so this is acceptable.
    The Limitations, however, now say "\Cref{app:exp-protocol} lists further limitations", and that paragraph lists none. These
    were lost: "the truss results cover three trusses, one load case and one registered g with a synthetic a" (the scope
    required by notes/47 and notes/67), "at 10–20 comparisons other methods can be ahead", and "embedded search untested beyond one
    HeSBO subspace". Fix: add one sentence to the Limitations with these three items, and repoint the reference.

## G. Numbers and labels in the appendix

25. **ERROR: study numbering in app_truss_simb.tex.** The section heading says "fifth pre-registered study", but the
    tab:app-simb-verdicts caption says "Fourth pre-registered study" and the tab:app-simb-cells caption says "(third and fourth
    studies)". Fix: "Fifth" and "(third and fifth studies)".
26. **ERROR (trivial): app_truss_conf.tex "The effects are 65–75% of those…".** The actual ratios are 0.94/1.47 = 64% and 1.98/2.66 = 74%, and
    notes/50 says "about 65–75%". Fix: "about 65–75%" or "64–74%".
27. **OK: all other numbers checked against their source notes.** The main text: 10.26 (notes/24); 0.11–0.51 and 3.40–6.89 (all five problems rise monotonically);
    <1.4 (max 1.38); 0.63/5.33, 10/10, 50/50, p=0.001; 0.65; Table 3 (all cells, incl. 2.59 = mean of residual_lin not
    given 𝒥, 2.14); 0.62±0.16, p=0.002, 5.33→1.25; 0.80±0.16; 0.36; 14–34 vs 2–3; 0.94±0.27, 0.0027, 6/6; 196;
    4.15±0.49; 1.10±0.23; 0.84±0.22; ~10×; Fig. 3 (30–40; 30/50/80/>100; 28→44; 30→60, 20→40; 16±2; 60–67). The appendix:
    Table 7 (heldout d=50), the predictions table, +0.52±1.46, −1.27±0.36, 1.77±0.17 (CI incl. 0; 30/50), BOAP ≈17,
    the confirmatory verdict table, simb verdicts, levels, 20-comparison values, and embedding P1/P2/P3 values.
    Compute ≈29,000 sums to 29,067 from the pre-cut per-study counts. The 20 node-hours now omit the pre-cut qualifier
    "login-node runs not included" (optional to restore).
