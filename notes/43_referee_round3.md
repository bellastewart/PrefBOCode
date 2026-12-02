# 43 — Referee round 3: after the named baselines and the failed truss block (2026-11-30)

Reviewer: independent referee and fact-checker. I did not edit the paper, code, results or earlier notes, and I contacted
nobody. Sources checked: `paper/icml/main.tex`, `sections/*.tex`, the rebuilt PDF, notes/30, 31, 35 (rounds 1–2), 36–42.
I recomputed a few numbers from `analysis/bopeprobs_out/runs.csv` (read-only, login node, seconds) and the node-hours
from `sacct`. Numbers marked **[R43]** are my own post-hoc computations. They have **not** been adversarially reviewed,
and an independent check is needed before any of them goes into the paper.

Tags: **MUST-FIX** = an overclaim, a factual error, or a defect a referee will hold against the paper. **SHOULD-FIX** =
a clear improvement in honesty or clarity. **OK** = checked, and it holds.

---

## 0. Build

- Command: `PATH=/global/common/software/nersc9/texlive/2024-17c650b50c05ee823c6093081103ed0ab76a21df/bin/x86_64-linux:$PATH latexmk -pdf -interaction=nonstopmode main.tex`.
  This is the same TeX Live 2024 tree as `build_truss.log`. latexmk did rerun pdflatex: `app_experiments.tex` had been
  modified at 22:49:33, after `build_truss.log` was written at 22:48:19.
- Result: exit 0, **60 pages**. The main text ends at the bottom of **page 8** (Conclusion). The Impact Statement, the AI
  Use Statement and the References start on page 9.
- **No undefined references or citations.** No LaTeX "Reference"/"Citation" warnings. The only LaTeX warnings are
  "`h` float specifier changed to `ht`".
- Remaining warnings: 6 overfull hboxes (02, 03, 04, 05), which are the same set as in `build_named.log` and
  `build_truss.log`, plus the `OT1/ptm/m/scit` font-shape warnings. Two of the overfull boxes are **visible** in the PDF
  (finding 14).
- Compute numbers added after the last build (`app_experiments.tex:329–331`): checked against `sacct`.
  - Job 62335822 (truss block): 1:22:23 × 3 nodes = **4.12 node-hours**.
  - Job 62336403 (named baselines): 1:41:05 × 2 nodes = 3.37 node-hours. Rerun job 62340716: 0:08:25 × 1 = 0.14.
    Total **3.51**.
  - All jobs since 2026-11-20: **19.65 node-hours**, which matches "about 20 in total".
  - All three are OK. Optionally say "about 20 node-hours in total, including these".

---

## 1. Findings

### A. Claims about the truss failure

**1. MUST-FIX: the abstract gives one cause, and the evidence does not support that.**
- Location: `main.tex:108–110`.
- Current text: "…failed: told the hint, our method was worse than preference-only BO in all 10 seeds, because its model of
  the simulator extrapolates badly where stresses rise steeply."
- Problems:
  - (a) "Because" explains only the 72-bar truss. The primary test fails **without** TRUSS72 too: pooled D = −0.35 ± 0.84,
    p = 0.86, and TRUSS120 has median D = −2.6 with 2/10 seeds positive (notes/39 finding 6). On TRUSS25 and TRUSS120
    there is no cliff (notes/40 §2(b)), so the stated mechanism does not explain the absence of any gain there.
  - (b) "Extrapolates" is what notes/41 finding 2 corrected. The overshoot is **global ringing caused by the cliff
    simulations**. x_rec is close to the data (max k = 0.67–0.83), and refitting without the cliff points removes the
    overshoot.
  - (c) It leaves out the component of our method that triggered the failure. Outcome comparisons on predicted,
    physically impossible profiles taught ĝ to reward the overshoot. In 53 % of cases those profiles had predicted
    stress or displacement > 1.1 (notes/40 §2(a)). Meanwhile, **ours without outcome comparisons did not fail** and beat
    ours in 10/10 seeds (C4). Blaming only "the model of the simulator" shifts the blame onto a generic GP weakness and
    away from our own design.
  - (d) "Where stresses rise steeply" is wrong as physics: on TRUSS72 the "stress" outcome is mostly the KS constant,
    and 6/10 of our final recommendations are *feasible*, lighter trusses (notes/39 finding 3).
- Proposed text: "A second pre-registered test, on trusses with 25 to 120 natural design variables, failed: told the hint,
  our method was worse than preference-only BO in all 10 seeds (pooled over three trusses), and it showed no advantage
  even without the worst truss. There, simulations on a cliff in the response made its outcome model predict unattainable
  outcomes, and outcome comparisons on those predictions drew the search to bad designs; without outcome comparisons the
  method did not fail."

**2. MUST-FIX: the conclusion repeats the single-cause, "extrapolated" diagnosis.**
- Location: `07_conclusion.tex:19`.
- Current text: "On naturally high-dimensional trusses the method failed: its outcome model extrapolated badly."
- Proposed text: "On naturally high-dimensional trusses it failed: told the hint, it was worse than preference-only BO.
  Where the simulator's response has a cliff, the outcome model's errors, amplified by outcome comparisons on its
  predictions, drove it to bad designs."
- Also see finding 9, which proposes what the conclusion should say the reader should take away.

**3. SHOULD-FIX: the intro bullet and limitation (9) use the same "extrapolates badly" wording.**
- Locations: `01_introduction.tex:67–68` and `07_conclusion.tex:11–13`.
- Current text: "When its outcome model extrapolates badly, our method can fail, and design comparisons on the hint cannot
  repair it." Limitation (9) has the same wording.
- Proposed text: "When its outcome model is badly wrong, outcome comparisons on its predictions can drive the method to
  bad designs, and told 𝒥, design comparisons cannot repair it; the variant without outcome comparisons did not fail."
- Also add to (9): "even without the 72-bar truss, ours showed no advantage over PBO (−0.35 ± 0.84)."

**4. SHOULD-FIX: §5.6 says "ours without outcome comparisons did not fail", which is undefined, and leaves out a number
the reader needs.**
- Location: `05_experiments.tex:233–234`.
- The reader cannot tell whether the *information thesis* (simulator + design comparisons + hint) failed on the trusses,
  or only our *particular method*. The data answer this, but only post hoc. [R43], on the three primary cells, D over
  PBO told 𝒥 (positive = arm better), per-seed pooled, exact one-sided Wilcoxon:

  | arm (not registered for this comparison) | pooled vs PBO told 𝒥 | seeds | p | vs best preference-only arm per cell |
  | --- | --- | --- | --- | --- |
  | ours w/o OC, told 𝒥 (`sim_design_composite_v3_knownS`) | +1.28 ± 0.73 (TRUSS25 −1.65, 72 +2.32, 120 +3.17) | 9/10 | 0.042 | +0.51 ± 0.81, p 0.053 |
  | ours, not told 𝒥 (`ours_v3`) | +1.33 ± 0.43 | 8/10 | 0.010 | +0.56 ± 0.40, p 0.16 |
  | ours w/o OC, not told 𝒥 | +2.12 ± 0.27 | 10/10 | 0.001 | +1.35 ± 0.32, p 0.001 |
  | earlier ours (`ours_v2_beta1`) | — | — | — | +1.11 ± 0.22, p 0.002 |

  The "best preference-only arm per cell" is chosen after seeing the data, which favours PBO.
- Reading: every simulator + design-comparison arm *without* the outcome-comparison stage ends ahead of preference-only
  BO, by 0.5–2 s. Only our told-𝒥 method with outcome comparisons collapses.
- This is the most useful fact for the story (finding 9), but it is unregistered, chosen after the failure, and fragile.
  The 0.5 against the best preference-only arm is not significant, and notes/39 finding 8 already rejected promoting C5.
- Proposed text (one sentence, clearly labelled): "(Not registered: every simulator arm without outcome comparisons ended
  ahead of PBO told 𝒥, by 0.5–2 pooled; App. C.8.)"
- Prerequisite: an independent check of the table above, per the project rule that every finding gets an adversarial
  review. If it is not checked, at least replace "did not fail" with "did not show the catastrophic failure (regret ≤ 6.1
  on every primary truss)".

**5. SHOULD-FIX: the main text never says that being told 𝒥 hurt on the trusses.**
- Location: §5.6, and `05_experiments.tex:156–157`.
- The lifted tasks call the hint "the most valuable single question". On the trusses, 𝒥 is also exactly right by
  construction, yet telling it to our method **raised** regret on 5 of 7 cells: +3.8 on TRUSS120, +129 on TRUSS72, +29 on
  TRUSS120 ttm (notes/36 §5). It helped only on the 25-bar cells (+0.35 and +0.23). This bears directly on limitation (5)
  and on the conclusion's "most valuable question".
- Add to §5.6: "Being told 𝒥, which is exactly right here too, raised our regret on every truss except the 25-bar ones."

**6. SHOULD-FIX: the gap in effective dimension between lifted and truss tasks is only in the appendix.**
- Location: `07_conclusion.tex:5–6` (limitation 3) and §5.6. The source is `app_truss.tex:30–32`.
- The truss g∘h needs 14–15 directions (d = 25–72) and 34 (d = 120) to explain 99 % of E[∇∇ᵀ]. The lifted tasks need
  **2–3**. This is the single most informative fact about how far the d = 50 headline generalises, and it is the obvious
  question a referee will ask. Limitation (3) says "nearly separable", which is a different property: the trusses are
  *as separable* as the lifted tasks.
- Proposed limitation (3): "Our positive high-d evidence comes from one lifting construction whose measured part has 2–3
  effective directions (trusses: 14–34); …"

**7. SHOULD-FIX: §5.6 says "every other truss prediction failed too", which hides that one failed in our favour.**
- Location: `05_experiments.tex:233`.
- C5 failed in the positive direction. Write "Every other truss prediction failed too (one, C5, in the positive
  direction; App. C.8)". That keeps the reader from inferring that all of them went against us, without promoting C5.

**8. MUST-FIX: the appendix contradicts its own feasibility disclosure.**
- Location: `app_truss.tex:197–198`. Compare `:172–175`.
- Current text: "…the search is drawn to low-weight designs whose true stresses are far beyond the limits."
- Twenty lines earlier, disclosure (2) says 6 of 10 of these recommendations are *feasible*, and three of them weigh half
  as much as the centre. "Far beyond the limits" comes from notes/40, and notes/39 finding 3 corrected it: large
  negative *normalised* values occur at 25 % of allowable stress.
- Proposed text: "…drawn to low-weight designs whose true normalized stress or displacement outcomes are far below the
  model's prediction (some infeasible, some feasible but scored badly by the registered g)."
- Do the same in the main text if finding 1's wording is not adopted.

### B. Story, theory link, and what the reader takes away

**9. SHOULD-FIX (high value): link the failure to the theory, and say plainly which component is fragile.**
- At present the truss failure reads as an appended negative. Two sentences would make it part of the argument:
  - (i) *Theory.* Theorem 3.3's only d-dependent term is the simulator error α·w̄(N_S). The trusses are a case where
    about 200 simulations did not make ĥ accurate in 72 dimensions. Our practical method also departs from PM-MR exactly
    where the failure arose: it refits ĥ during the run at adaptively placed designs, and the cliff simulations came from
    that placement. PM-MR freezes ĥ (`04_method.tex:68–69`). So the failure is "the term the theory says d is paid in,
    made worse by a component the theory does not cover". Whether PM-MR's frozen, space-filling ĥ would avoid it is
    untested, so present this only as a reading, not as a claim.
  - (ii) *Outcome comparisons.* The theory says they are optional (Prop. 3.5). The lifted tasks show they add 0.02 ± 0.08.
    In block B, ours without them is 0.22 ± 0.09 better. On the trusses they cause the collapse. The paper should draw
    the consequence: "we recommend the variant without outcome comparisons unless the outcome model is known to be
    reliable". That follows from the experiments, which this project ranks above theory. It does not change the analysed
    model, but it changes what the paper recommends.
- Proposed conclusion: "Neither end suffices in our theory, and on lifted tasks the combination lowers regret at d = 50
  from 5.33 to 0.63, mostly also reached by a plain two-phase pipeline. On naturally high-dimensional trusses our method
  failed: outcome comparisons on a poor outcome model drove it to bad designs. Our evidence favours using the simulator
  and design comparisons without outcome comparisons, and checking the outcome model before trusting it."

**10. SHOULD-FIX: the native-d "roughly matches" claim omits the block-B data, which all point the same way.**
- Locations: `01_introduction.tex:63–64` and `05_experiments.tex:228–230`.
- Every native-d comparison puts preference-only BO nominally ahead:
  - breadth study (earlier version): −0.05;
  - frozen method against PBO told 𝒥: 0.11, p = 0.058;
  - block B, not told 𝒥: PBO ahead in 4/4 cells, −0.25 ± 0.11, p = 0.053;
  - block B, told 𝒥: −0.01 (a tie).
- "Our method and matched PBO end at 0.11–1.14" hides that PBO is lower in every cell, and that ours is the one above 1
  (B2 failed).
- Proposed intro text: "At native dimension (3–7) preference-only BO is level or nominally ahead (by 0.05–0.25)."
- In §5.6 replace with: "our method ends at 0.25–1.14 and matched PBO at 0.11–0.89 (PBO ahead in all four cells,
  0.25 ± 0.11)."

**11. SHOULD-FIX: the named prior methods are absent from the main text.**
- Locations: §5.5 and `06_related.tex:18–23`.
- The related-work section says we "include their model form in our family of baselines", but the reimplementations of
  Theiner et al. and BOAP are reported only in App. C.5 (`app_experiments.tex:244–267`). Referees look for the closest
  prior work in the results section.
- Add one sentence to §5.5 "Baseline construction matters", built from the corrected notes/37 §10 text: "Our
  reimplementation of Theiner et al.'s model, given the true trade-off, is ahead of ours at 20 comparisons on 5 of 8 small
  problems and behind at 100 on 8 of 8; at d = 50, extended with 𝒥, it ends 1.77 ± 0.17 behind ours (problem-level 95 %
  interval −0.40 to 3.94; 30 of 50 runs fail its pre-written trace test). BOAP, adapted to our setting, reduces to BO on
  a proxy and ends ≥ 10 behind (App. C.5)."
- Keep the qualifiers: "our extension", "run, not validated" (notes/38 findings 9 and 12).

**12. SHOULD-FIX: §5.6 packs three studies and a mechanism into one paragraph of about 25 lines.**
- Location: `05_experiments.tex:224–242`.
- This is the hardest paragraph in the paper to read, and it is where the reader decides whether to trust us.
- Split it into "BOPE's problems." (2 sentences), "Trusses." (the test, the numbers, findings 5 and 7) and "Why."
  (the mechanism, finding 1's wording).
- Replace "BOPE loses 10.2–21.8" with "BOPE's regret is 10.2–21.8". "Loses" is ambiguous.
- Space: the "Roughly flat in d (not pre-registered)" paragraph (`05:104–108`) can shrink to one sentence. The "Costs"
  paragraph can lose "This is where the theory's dependence on d lands" once finding 9(i) says it better.

**13. SHOULD-FIX (minor): scoping and transitions.**
- `05_experiments.tex:51–53`: "whether the combination avoids both failures … on naturally high-dimensional trusses it
  did not". On the trusses the method did not fall into either *extreme's* failure; it failed in a third way. Write "on
  naturally high-dimensional trusses it failed in a different way (§5.6)".
- `07_conclusion.tex:20–21`: "the most valuable question to ask the engineer". Restore "that we measured", as §5.4 has
  it (round-2 fix). With finding 5, also add "(on the trusses, the hint did not help)".
- `07_conclusion.tex:15`: "Neither end of preferential BO suffices when preferences are part measured". On the trusses,
  preference-only BO beat our method. Scope it: "In our theory and on the lifted tasks, neither end suffices".
- Abstract, "worse … in all 10 seeds": add "pooled over the three trusses". On TRUSS25 ours is better in 7/10 seeds, and
  a reader checking Table 13 will see that.

**14. MUST-FIX (formatting, existed before this round): two displays run into the other column.**
- Page 4: the joint-model display (`04_method.tex:6–9`, overfull by 78 pt) prints over the right column's "A family of
  hybrids" bullet.
- Table 2 (`03_theory.tex:110–121`, overfull by 45 pt) runs into Algorithm 1. Algorithm 1's lines 4–5 also overlap.
- Fix: break the kernel onto a second line (`\begin{align*}` with `k_f` on its own line). Shorten the last column of
  Table 2, for example by moving the `max{ν_y,1}` exponent into a footnote, or set `\tabcolsep` to 1.5 pt.

**15. SHOULD-FIX (minor): an appendix inconsistency about BOPE with a ≡ 0.**
- Location: `app_experiments.tex:285–287`.
- It says "With a ≡ 0, BOPE is ahead of our method on all four tasks tried, by 0.6–1.0". Block A (`app_truss.tex:56,
  113–114`) finds ours not worse than BOPE at a ≡ 0 (p = 0.84) and better on CC pwl (p = 0.019).
- These are different tasks and a different metric (whole curve, not final), so the two do not contradict each other.
  Still, add "(earlier tasks, whole-curve metric; on BOPE's own problems at a ≡ 0 ours was not worse at the final
  recommendation, App. C.8)".

**16. SHOULD-FIX (minor): the status of the told-𝒥 proxy-arm review is out of date.**
- Locations: `05_experiments.tex:27`, `05_experiments.tex:198–199` and `app_experiments.tex:153–156`.
- They say "not yet adversarially reviewed". notes/38 (findings 1 and 2) has since recomputed the hybrid arms'
  d = 50 numbers from the raw logs with independent scripts (2.04 ± 0.18, −0.22 ± 0.12, and the per-problem values).
- More precise text: "their numbers were independently recomputed (notes/38), but their fairness was not reviewed". This
  keeps the caveat and is correct.

### C. Checked and OK

**17. OK: the held-out and factorial numbers.**
- Values checked in the main text: 0.63, 5.33, 4.70 ± 0.15, 4.70 ± 1.43, +1.55, slope 2.13 ± 0.06, 1.15–3.09,
  0.11–0.51 / 3.40–6.89, 3.83/5.91/2.08 ± 0.19, 1.24 and 1.69, 0.59 ± 0.17, 3.20 ± 0.15, 5.61, 1.45, 3.88, 0.82 ± 0.19
  (9/10), 1.99, p 0.027/0.027/0.002, 1.27, 0.64 ± 0.14, 0.18 ± 0.15 (p 0.14), 0.02 ± 0.08, 0.27 ± 0.07, 0.19–0.40,
  14.4/14.28/4.1, 2.59 → 3.85, 10.26 [8.26, 12.27], 9.8–36.7, 0.035, 0.11 (13/20, p 0.058), and "leads from comparison
  20".
- All match notes/30, 31 and 35 (round 2 recomputed the factorial from the logs).
- The abstract arithmetic is right: 5.33 − 1.45 = 3.88 ≈ 3.9; 4.70; 0.82 ≈ 0.8.

**18. OK: the truss and BOPE-problem numbers in §5.6 and App. C.8 against notes/36 and 39–41.**
- Values checked: D = −43.0 ± 16.1, 0/10, p 1.0; per truss +0.63/−128/−1.33; −0.35 ± 0.84; C4 44.3 ± 16.3 (10/10);
  C5 +1.87 ± 0.47 with the fragility paragraph (+0.68, p 0.19; +0.76, p 0.08; 0.79); block A 0.80 ± 0.36 (p 0.032)
  and the ceiling wording (notes/39 finding 9 applied); B1 10.2–21.8 and min seed 9.99; 7/10 above centre on both 72-bar
  utilities (8/10 on 120 ttm); 1612 and 1198; 53 %; 11.9/16.6 % against 2.0/3.3 %; 392/593 and 494/605; 6/10 at
  n = 20 (128–456) and 9/10 on ttm; â removal 9/10 and 10/10; the BOPE single seed (644) and ttm 6/10; the
  counterfactual values 4.7/13.5/0.4/12.3 and the nulls 7.7/12.0/28.9/10.0; 0.04 s near-maximiser wording (notes/39
  finding 7); TRUSS25 127 %/65 %; KS 0.086; medians 0.95/0.88 and 72/43 %, 9/2.5 %.
- All corrections from notes/39 and 41 have been applied in the appendix. The one exception is finding 8 above.

**19. OK: named baselines (App. C.5) against notes/37 §10 and 38.**
- The text applies every notes/38 correction:
  - one counting rule (0.3 threshold), giving ahead on 5/8 (level on 3) at 20 comparisons and behind on 8/8 at 100;
  - BOAP reframed as "reduces to BO on the proxy", with the told-𝒥 correlation 0.94 and 0.51 without 𝒥;
  - "at least 10.1 … at least 10.6";
  - the problem-level CI for 1.77;
  - 25 of 30 failures attributed to A3, with low-fidelity variance labelled as a development diagnosis;
  - "our extension … run, not validated";
  - "At d = 50" on the linear-guess sentence;
  - the complete-data numbers (−1.32 ± 0.50; +0.88 ± 0.25).
- The intro's "Proxy-plus-residual hybrids … beat ours on all five" is now correctly narrowed to exclude Theiner.

**20. OK: the main-text page budget, and the negative results that were kept.**
- The main text ends on page 8.
- Still in the main text: the two refuted hybrid predictions, the RE35 worsening, the native-d failure, the "without
  the hint, simpler hybrids beat ours" result, and the anytime caveat.

---

## 2. Referee judgement

**Is the story still coherent?** Mostly, but in the current text the truss block reads as an appended negative rather
than part of the argument. The argument still builds:
1. Both extremes fail, in theory and in practice.
2. The information (simulator + design comparisons + hint) carries the result on lifted tasks.
3. A plain pipeline gets most of it.
4. Outcome comparisons add nothing.

The truss block then shows that our full method collapses on a natural high-d problem. Two things are missing that would
make this coherent rather than merely honest:
- (a) the truss failure sits in the d-dependent simulator term and in the outcome-comparison stage, which the theory
  already called optional (finding 9);
- (b) the lifted tasks' measured part has 2–3 effective directions, against 14–34 for the trusses (finding 6).

With those two points, the paper tells a simple, defensible story: "Information is what helps. Our evidence for high d
is limited to low-effective-dimension simulators. The outcome-comparison stage is a liability when the outcome model is
poor."

**Does the argument build clearly and simply?** Sections 1–5.5 do, and they read well. §5.6 is a dense block
(finding 12). The abstract's last sentence gives a different cause from the appendix's diagnosis (finding 1).

**The most damaging referee comment, and whether the paper pre-empts it.**
> "The only evidence that the method works in high dimension is a synthetic lift whose simulator has 2–3 effective
> directions, with a hint that is exactly right by construction. On the one natural high-dimensional problem the method
> is worse than preference-only BO in every seed, shows no advantage even when the worst truss is removed, and the
> correct hint makes it worse. On the lifted tasks a plain two-phase pipeline recovers 3.9 of the 4.7. The method's
> distinctive ingredient, outcome comparisons on a learned outcome model, contributes 0.02 there and causes the truss
> collapse. The theorem covers a different algorithm and is vacuous at these budgets. What, concretely, should a
> practitioner use, and why should I believe it beyond the lifting construction?"

The paper pre-empts most of the parts separately and honestly: abstract, limitations (3), (5), (6), (8), (9), and the
3.9-of-4.7 split. It does **not** yet pre-empt:
- the effective-dimension contrast (finding 6);
- the hint hurting on the trusses (finding 5);
- that the failure is specific to the outcome-comparison stage, and what to recommend as a result (findings 1, 4, 9).

The abstract and the conclusion currently attribute the failure to the outcome model alone. That is the one place where
the paper's wording is more flattering than its own appendix.

**Verdict.** The paper is honest in substance and accurate in its numbers. Every number checked reproduces, the build is
clean, and the page limit is met. Before it goes to the author, fix findings 1, 2, 8 and 14 (MUST-FIX). Findings 4–6 and
9–11 are the changes that would most improve a referee's view of the paper. Finding 4's [R43] numbers need an
independent check before any use.
