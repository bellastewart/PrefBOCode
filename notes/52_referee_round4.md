# 52 — Referee round 4: after the restructure and the confirmatory truss test (2026-12-01)

Reader: a demanding ICML referee and fact-checker reading the draft fresh. I did not edit the paper and contacted nobody.
I read `main.tex`, `sections/0[1-7]*.tex`, `app_truss_conf.tex`, §C.7 of `app_experiments.tex` and the relevant parts of
`app_theory_main.tex` / `app_theory_setting.tex`. I checked them against notes/30–31, 36–41, 44, 47 (frozen), 48, 49, 50
and 51. To check what "ours w/o OC" means, I also read the frozen code (`v5_bopeprobs` snapshot, `pmpbo/methods/v3.py`).

Tags: **MUST-FIX** = an overclaim, or a mismatch between the theory and the claim that a referee will use against the
paper. **SHOULD-FIX** = accuracy or clarity. **OK** = checked and correct.

## 0. Build and layout

- `main.pdf` (00:42) is newer than every source file. It has 64 pages, and the main text ends on p. 8 (the Conclusion is
  the last block). The Impact Statement starts on p. 9.
- `build_conf.log` has 2 overfull hboxes (1.4 pt and 1.8 pt), which cannot be seen.
- I rendered pp. 1–9 at 110 dpi to `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/r4/p{1..9}.png`.
  - No text overflows, no float runs into the other column, and no figure overlaps text.
  - Algorithm 1 lines 6–7 are the optional stage, as the text says.
  - Figure 2's legend already uses "Ours without outcome comparisons (with hint 𝒥)".
- Two cosmetic layout issues:
  - (a) p. 2, left column: Table 1 sits in the middle of the contribution list. The third bullet starts on p. 1 and
    continues under Table 1, after a gap of about 2 lines.
  - (b) There are visible vertical gaps above "Hybrids that fix the trade-off" on p. 6 and between the paragraphs of
    §5.1 on p. 5. These come from float placement, not from overflow. They are acceptable, but `[t]` placement of
    Table 1 would tidy p. 2.

## 1. Findings

### A. The theory and the claims

**1. MUST-FIX: the Conclusion leaves out the condition under which the theorem removes d, then puts a result outside
that condition next to it.**
- `07_conclusion.tex:16–20`: "In theory, a simulator plus design comparisons removes $d$ from human effort. … On natural
  trusses, not told the hint, it ended with lower regret than preference-only BO after 100 comparisons; told the hint, it
  was not reliably better."
- Cor. 3.4 removes d **only under A7 (the hint)**. `03_theory.tex:73–74` says so itself: "Without A7, γ_a becomes a
  d-dimensional information gain and human effort again depends on d."
- So the only positive natural-high-d result is in the regime where the theory gives *no* d-free guarantee. In the
  regime the theory covers (told 𝒥), the registered test S1 failed. As written, the Conclusion reads as if the truss
  pass supports the theorem.
- Fix: "In theory, a simulator plus design comparisons, with the hint, removes d from human effort. … On natural trusses
  the hint did not help: told it, our method without outcome comparisons was not reliably better than preference-only
  BO; not told it (a setting our d-free bound does not cover), it ended with lower regret after 100 comparisons, but not
  after 20."
- Add one sentence to §5.7, after the M4 paragraph (`05_experiments.tex:259`): "The passing configuration is not told
  𝒥, which is outside Cor. 3.4. The configuration the corollary covers did not pass on the trusses."

**2. SHOULD-FIX (abstract and §4): "outcome comparisons add nothing" is true at d = 50 only.**
- `main.tex:105` says "optional outcome comparisons add nothing". `04_method.tex:49` says "on the lifted problems it
  changes nothing measurable".
- notes/31 l. 19 and l. 217 give, for removing them: +0.02 ± 0.08 at d = 50, but **+0.31 ± 0.11 at d = 20 (8/10,
  p = 0.014)**. Here + means the method with outcome comparisons is better.
- notes/44 §2.5 adds that at 20 comparisons and native d, outcome comparisons cost 2.79 ± 0.73.
- App. C.9 l. 13 already says "at most 0.31 worse at any d", so the main text contradicts its own appendix.
- Fix, abstract: "and optional outcome comparisons add nothing at d=50". Fix, §4: "on the lifted problems it changes
  regret by 0.02 ± 0.08 at d=50 (at most 0.31 at d=20)".

**3. SHOULD-FIX: say in the main text that Thm 3.3 and Cor. 3.4 cover N_O = 0.**
- The method now recommends the {S,D} core, so a referee will ask whether the theorem covers it. It does:
  - `app_theory_main.tex` Thm B.5(iv) allows N_O ≥ 0, with the convention that the N_O terms are +∞ in the minimum.
  - Cor. C1 (`M:cor:C1`) *assumes* n^O_2 = 0, so its refinement round asks design comparisons only.
  - The {S,D} item at l. 836 cites Thm B.5 with N_O = 0.
- The main-text statement (`03_theory.tex:44–58`) does not say this, and its min{·, Γ_y(N_O)/N_O} reads as if outcome
  comparisons were needed.
- Fix: after "the amplification is α≲…" add "N_O = 0 is allowed (the minimum then takes its first term); the effort
  corollary below uses design comparisons only after burn-in." This makes the theory → {S,D} core → method chain
  explicit. It is the strongest available answer to "you dropped a component after it failed".

**4. SHOULD-FIX: the theory appendix still calls {S,O,D} "this paper".**
- `app_theory_main.tex:843` "$\{\sS,\sO,\sD\}$ (this paper)" and `app_theory_setting.tex:1437` "this paper". The
  PM-MR caption (l. 163) says "with three query types".
- These now contradict §4 ("outcome comparisons are an option our evidence says to leave out").
- Fix: "(three query types; PM-MR with N_O>0)". Leave the PM-MR caption as it is, but add a remark that every result
  holds with N_O = 0.

**5. SHOULD-FIX: Algorithm 1 does not describe the frozen method's outcome stage.**
- In `pmpbo/methods/v3.py` (`plan3`, l. 177–186), \ours also asks outcome comparisons in stage 2.
  - Before a design pair is shown: if `sg > max(tau_O, sa)` (the measured part of that pair is less certain than the
    unmeasured part and than τ_O), it asks the pair's predicted outcome profiles instead.
- Stage 1 also uses a plausible set for g∘ĥ alone, not the 𝓜 built from f.
- `04_method.tex:27–29` (lines 6–7 of the algorithm) shows only "stage on, g unresolved on ĥ(𝓜), N_O < n/2".
- This does not change any result. But the box is the reference description of the frozen method, and the "15 outcome
  comparisons per run" at d = 50 include these substitutions.
- Fix: extend line 6 to "or, in stage 2, the chosen pair's g-difference is less certain than both τ_O and its
  a-difference", or add a sentence to App. C.2 (`tab:app-settings`).
- With the stage off (`types="D"`), the code is exactly the {S,D} core. I verified that "ours w/o OC" =
  `sim_design_composite_v3`, the same `V3_KINDS` entry minus "O". That part is right.

### B. Fact-check of the truss claims

**6. SHOULD-FIX: "did not collapse in this study (regret 1.2–6.1)" hides a run above the box centre in the first truss
study.**
- `05_experiments.tex:214–216` and `app_experiments.tex:297–299`.
- 1.2–6.1 are **cell means**: notes/36 l. 127 gives 1.16 … 6.11 over 25g, 25, 72g, 72 and 120.
- The 6.11 on TRUSS25 includes seed 2 at **23.4** (notes/44 l. 85), above that cell's cube-centre regret of 11.30
  (notes/36 l. 131).
- This is the same failure the paper counts as a failure in the confirmatory study ("5 of 120 runs worse than the cube
  centre"). Stating it in one study and not the other is inconsistent.
- It also foreshadows the S1 failure, which makes the story *more* coherent: told 𝒥, the variant is unstable on the
  trusses in both studies.
- Fix: "Ours w/o OC, told 𝒥, did not collapse in this study (mean regret 1.2–6.1 per cell; one 25-bar run ended at 23.4,
  above the box centre)".

**7. SHOULD-FIX: in the abstract, "with outcome comparisons it collapsed" is too general.**
- `main.tex:106–107`.
- \ours told 𝒥 *beat* PBO told 𝒥 on TRUSS25 in both studies: +0.63 (notes/36 l. 141), and +1.72 and +3.70 (notes/49 §4).
- On TRUSS120 it lost by about 1.3–4.7. That is a loss, not a collapse; notes/50 f.14 says cliff scale applies to
  TRUSS72 only.
- The abstract's "told it, our method …" is also ambiguous about which method it means.
- Fix: "told it, our method without outcome comparisons was not reliably better than preference-only BO told it, and
  with them it collapsed on the 72-bar truss."

**8. SHOULD-FIX: the intro and the Conclusion drop "not at 20", which the registration makes mandatory.**
- notes/47 §7, "In every outcome": "at 100 comparisons" is mandatory and "the n = 20 values are shown beside it".
- The abstract and §5.7 comply.
- The intro (`01_introduction.tex:64–66`, "lower regret than two preference-only baselines after 100 comparisons") and
  the Conclusion (`07_conclusion.tex:18–19`) leave out "not after 20".
- Lim. (8) has it, but a reader of the intro or the Conclusion alone does not see it.
- Fix: add "(not after 20)" in both places. The intro should also say that this confirms a post hoc observation, as the
  abstract does.

**9. SHOULD-FIX (minor): §C.7 "lost … in both truss studies".**
- `app_experiments.tex:296–297`. In both studies \ours told 𝒥 was ahead on TRUSS25.
- Fix: "lost to PBO told 𝒥 on 2 of 3 trusses in both studies, at cliff scale on the 72-bar truss".

**10. SHOULD-FIX (clarity): the recommended method has no name, and "Ours" means the other one.**
- Table 3, Table 4, Figs. 2–3 and the abstract's "our regret … 0.63" all refer to \ours *with* the outcome stage.
- The tested truss arm, which the paper recommends, is "ours w/o OC". In §5.7 it is "a simulator + design-comparison
  method" (the pre-written sentence) and then "the variant" (`05_experiments.tex:252`). "The variant" has no antecedent
  in that paragraph.
- Fix: give the {S,D} core a name in §4, for example "PM-PBO-SD", or say "\ours\ (stage off)". In §5.7 write "This
  method (ours w/o OC) …" once before the frozen sentences. Do not edit inside the frozen sentences.

**11. SHOULD-FIX (presentation): say the near-maximiser caveat plainly where it matters.**
- §5.7 l. 249–250 says "on 5 of 6 cells some near-maximizers of g∘h are nearly optimal for U too". That is correct and
  honest. But a referee reads it as "the confirmatory trusses barely test partial measurability".
- Add half a sentence: "so this test mainly measures how well each method optimizes g∘h from comparisons. The simulator
  arm ends at 3.7–5.9, below the cost of 10 of the g∘h maximizer used for matching (App. C.9)."

### C. Checked and OK

**12. OK: P-pass is used faithfully.** `05_experiments.tex:240–247` is the notes/47 §7 sentence verbatim, with only the
two clarifications notes/50 f.12 requires: "(20 seeds)", and "ahead of both in 15/20 seeds (of the matched one in
20/20)". X = 1.98 ± 0.29, Y = 0.94 ± 0.27 and Z = 15 match notes/49 §1 and notes/50 f.8. "It holds at 100 comparisons,
not at 20 (+0.34 ± 0.49, −0.01 ± 0.43)" is correct. The optional suffix is allowed, because Δ vs PBO told 𝒥 is
+1.17 > 0.

**13. OK: M4 is used faithfully and is at abstract level.** `05_experiments.tex:252–257` is the M4 text verbatim, with
[values]:
- Holm p 0.088; −2.04 ± 2.88; median +1.45; 15/20;
- ≤ 0 on TRUSS72 and on the new members;
- 5/120 runs above the centre, one at 333, against 0/120 for its comparator;
- "we do not discount it".

These match notes/49 §2 and notes/50 f.9–11. The abstract (l. 105–107) and the intro (l. 65–66) carry the M4
substance: "told it, … not reliably better", "the hint did not help". The Conclusion does too.

**14. OK: there is no "learned a" framing.** §5.7 l. 249 says "We claim lower regret, not that a was learned", and
Lim. (10) agrees. The abstract, intro and Conclusion say "lower regret". A grep for "learn… unmeasured", "learned a" and
"generali" finds nothing in the truss text.

**15. OK: no "held-out" wording for the new member sets.** The truss sections use "held-out" for nothing. §5.7 says
"one new, rule-chosen set of three members per truss (the same trusses, not new problems)". App. C.9 l. 23–26 has the
registration's required cell description verbatim, plus "(Concretely: one new set of three members per truss.)".
"Natural trusses" is used, not "new trusses".

**16. OK: confirmatory numbers.** I checked these against notes/48–50:
- Table 14: λ values 2.27, 3.4 and 1.03 against the notes/48 rows.
- Table 15: every criterion.
- Table 16: every cell; mean regrets; cube centres 11.3/14.3/12.1/17.4/16.8/12.3.
- The S1 paragraph: 5 runs, each with its centre value.
- The capped sensitivity: "changes all five runs".
- The \ours reference D and the medians, with "untested reading".
- "Raised the mean regret in all six cells by 0.07–17.6": arithmetic on Table 16, correct.
- The 65–75 % shrinkage.
- Compute: 54:46, about 2.7 node-hours.
- The disclosures (notes/50 f.2 and f.15).

**17. OK: first-truss-study numbers.**
- From notes/36 and 39–41: D = −43.0 ± 16.1, 0/10; per truss +0.63/−128/−1.33; −0.35 ± 0.84; C5 in the positive
  direction; 5 of 7 cells.
- From notes/41: 11.9 % against 2.0 %; 7/10 runs worse than the centre on both 72-bar utilities.
- BOPE problems: 0.25 ± 0.11; told 𝒥, a tie of 0.01 ± 0.09, which is notes/36 B3 −0.01 written in the "PBO ahead"
  direction.
- Post hoc numbers in App. C.9 (from notes/44): +2.66, +1.47, −0.33, −1.55, +1.28 (9/10), −1.65/+2.32/+3.17, +0.34, 378
  tests, +4.68 of +4.70.

**18. OK: held-out and baseline numbers.** These are unchanged since round 3 and I re-grepped them against notes/30, 31,
37 and 43:
- 0.63/5.33; 4.70 ± 0.15; 4.70 ± 1.43; slope 2.13 ± 0.06; +1.55;
- 1.15–3.09; 3.88; 0.82 ± 0.19 (9/10); 0.64 ± 0.14; 0.18 ± 0.15;
- 0.27 ± 0.07; 1.24/1.69; 1.77 ± 0.17; 10.26; 0.035/0.058; 0.02 ± 0.08.

All match. The native-d negatives and every registered refutation are kept.

**19. OK: algorithm box vs text vs appendix on optional outcome comparisons.**
- Optionality appears consistently in §4 (the "if used" clauses, the REQUIRE line, line 6), the bullet "Learned
  jointly", §3.3 ("outcome comparisons are an option"), Table 2 and §C.7.
- The settings table's "outcome-stage target" and "cap n/2" describe the frozen \ours, which is correct.
- Exceptions: findings 4 and 5.

## 2. Referee judgement

**Does the argument build?** Mostly. The order is problem → both extremes fail (theory + breadth) → the {S,D} core is
d-free under the hint (theory) → held-out lifted test → what drives it → native d → trusses (failure, then confirmatory
test). Each section is short and every number has a source. §5.6–5.7 now read as a sequence (failure → diagnosis →
post hoc observation → registered test) and not as an appended negative. That is a clear improvement over round 3.

**Is the contribution coherent, or a method with dropped parts?** The draft is honest, but it still partly reads as a
method with dropped parts:
1. The outcome-comparison stage is in the title-level framing of the theory appendix ("this paper", finding 4) and in
   every headline number (Table 3, Figs. 2–3). Yet the paper recommends leaving it out, and the method it recommends
   has no name (finding 10).
2. The hint (A7) is the assumption that makes the theory d-free. It is also the ingredient that the paper's own
   natural-problem evidence says "did not help". The only natural-high-d pass is for the configuration outside the
   theorem (finding 1).

What saves coherence is that the theory never needed outcome comparisons (Prop. 3.5, Table 2, Cor. C1 with
n^O_2 = 0). If the paper said so in the main text (finding 3), the stage would read as a tested and rejected option,
not as a rescue.

**The single most damaging review.**
> "The theorem's dimension-free claim rests on A7, a known hint set. On the only natural high-dimensional problem, the
> hint did not help: told the exactly correct members, the method was not reliably better than preference-only BO, and
> the frozen method collapsed. What survived is a no-hint, no-outcome-comparison simulator + design-comparison model,
> whose advantage (0.94 noise scales over the stronger baseline, only at 100 comparisons, confirming a post hoc pick)
> is in a regime where the authors' own corollary says human effort depends on d. Their screening shows the unmeasured
> part barely separates from g∘h's optimum set on 5/6 cells, so the truss test mainly measures composite modelling of
> g∘ĥ, which is a known idea (composite BO). The positive told-hint evidence is a synthetic lift with 2–3 effective
> directions, where a plain two-phase pipeline recovers 3.9 of 4.7. The theory and the experiments support different
> methods."

**How to pre-empt it honestly** (no new experiments are needed):
- (i) State the theory–evidence map in one place, either §5.7 or the Conclusion.
  - Told the hint: the corollary applies. The evidence is positive on the lifted tasks and negative on the trusses.
  - Not told the hint: there is no d-free guarantee. The evidence is positive on both (lifted +2.08; trusses +0.94
    against the stronger baseline).
- (ii) Say plainly that the robust empirical finding is the {S,D} joint model of g∘ĥ + a learned from design
  comparisons. It is covered by Thm 3.3 with N_O = 0 (finding 3), but its d-free effort guarantee is not what the truss
  test checks.
- (iii) Give the near-maximiser caveat its consequence (finding 11), and cite composite BO at that point.
- (iv) Keep the hint thesis scoped to low-effective-dimension simulators. This already holds in Lim. (3) and (5).

**Score: 4/10 (weak reject).**
- Strengths:
  - unusually rigorous pre-registration, with three registered studies reported as registered, including two failures;
  - a sound and complete theory with honest scope remarks;
  - clean, accurate numbers. Every figure I checked reproduces, and P-pass and M4 are used faithfully.
- Weaknesses that keep it below the bar:
  - The central d-free thesis (with the hint) is supported only on a synthetic lift with 2–3 effective directions, and
    is not supported on the one natural high-d family.
  - The natural-problem positive is modest (0.94 ± 0.27), only at the final budget, and falls outside the theorem's
    regime.
  - The method's distinctive three-query design is now recommended against.
- Fixing findings 1–3 and 10 would not change the evidence. It would remove the impression of a mismatch between
  theory and method, which is worth about one point (to 5, borderline) with most referees.

**Before the author:** fix finding 1 (MUST-FIX). Fix findings 2, 3, 6, 7 and 8, which are short wording changes, and
findings 4, 5 and 10 for consistency.
