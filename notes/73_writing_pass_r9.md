# 73 — Writing pass r9: integrate the truss simple-simulator-baseline study (notes/67, 70, 71, 72) (2026-12-01)

Integrated one reviewed, pre-registered result: simple simulator baselines on the six confirmatory truss cells
(frozen registration notes/67, sha256 `ef0b4355…0da2fd2`, re-verified with `sha256sum` this pass; pre-launch review
notes/70; analysis notes/71; adversarial review notes/72). No new experiment or computation. Every number is from
notes/71 / notes/72 / `analysis/truss_simbase_out/report.txt`. Nobody was contacted. The MOPTA08 study is not mentioned.

Backup of pre-r9 sources, PDF and the figure files that changed: `<scratchpad>/r9/pre/`.

**Build.** NERSC TeX Live 2024 `latexmk -pdf` → `paper/icml/build_r9.log`. 77 pages (was 73). No undefined references
or citations. One pre-existing overfull box (1.4 pt); the 81 pt overfull box of the first draft of the new verdict
table was fixed. Main text ends on p. 8 (Conclusion); p. 9 starts with the Impact Statement. Pages 1–9 rendered with
PyMuPDF to `<scratchpad>/r9/p01–p09.png` and checked by eye; appendix pp. 70–73 (`p70–p73.png`) too.
Abstract: 226 words (same counting as r8, which gave 225).

## A. notes/72 required items — where each is applied

| notes/72 item | applied at |
| --- | --- |
| §3 / CONCERN 2: TRUSS120 sentence immediately after the frozen H1 sentence | 05_experiments.tex, "Simple simulator baselines" paragraph (≈ l. 268–272), verbatim except "s" → noise scales and "(…; not diagnosed)" added |
| §3: do not generalise "not explained by … guessed trade-off" | same paragraph: TRUSS120 sentence follows; Table 2 "(one truss)"; abstract "(mostly on one truss)"; Limitation (8) "rests on one truss" |
| §2 / CONCERN 1: required H2 sentence ("…matched in number of queries and simulations (102/196/292), not in query type") | 05_experiments.tex ≈ l. 276–278, verbatim (BtR abbreviated) |
| §2: 94 % consistency of outcome comparisons with g; equal budget only in count | app_truss_simb.tex "The H2 comparison: what is and is not matched" |
| CONCERN 3: no "as good as the true g"; statement 3 + caveats | app_truss_simb.tex exploratory bullet "Learned, true and guessed trade-off" (p = 0.19, "no detectable difference, … not evidence that the two are level") |
| CONCERN 4: "some" → "1 of 40" (SD with 290 simulations) | app_truss_simb.tex arms-table footnote and H2 paragraph |
| CONCERN 5 / §5: no TRUSS72-cliff story for B1; no single "hard" truss; "failures … structure-specific and were not predicted in advance" | main paragraph last sentence; app Disclosure (iv) ("We do not attribute it to the 72-bar cliff mechanism") |
| CONCERN 6: plain-word combined sentence; n = 20 beside H2 | main: "On the trusses, PM-PBO-SD beat preference-only BO and the guessed-trade-off hybrid, but not BtR (which ended ahead of it)"; n = 20 value (+8.19 ± 3.84) right after the H2 sentence; full n = 20 table in app |
| §6: n = 20 BtR value is the pre-refinement recommendation | main ("before BtR's first design comparison") and app "At 20 comparisons" |
| §6: clause A not a strength of PM-PBO-SD | main: "the clause above is not a strength of PM-PBO-SD: BtR learned the trade-off better" |
| §4 "may not be said" (SD best way to learn g; OCs help in general; told-S lifted BtR beside H2) | none said; the family paragraph states lifted vs truss as "different settings and BtR arms", and app has an explicit "Not to be set beside H2" bullet |
| §4 statements 1–2 (OCs as such did not cause failure; told-S PM-PBO consistent with, not a test of, the mechanism) | app exploratory bullet "Outcome comparisons and the truss collapse"; main family paragraph; app_experiments "Outcome comparisons" subsection |

Frozen-sentence handling: H1 (with oracle clause A), H2, H3 and the combined sentence are the notes/67 §7 texts with
values from notes/71; "s" written as noise scales; "PM-PBO-SD"/"BOPE-then-refine" abbreviated where already defined.
The context sentence is shortened in the main text (all its content kept: frozen before truss data, not told, the
three arms, not-told BtR vs told lifted BtR, "PM-PBO-SD's results … already known …; the baselines' were not"); the
reference sentence is printed verbatim in the appendix and summarised in the main text by a pointer (space). This is
disclosed in the app "Design" paragraph.

## B. Main-text changes (file:line before → after; line numbers before = pre-r9 file, after = current file)

**main.tex abstract (l. 106–124 → 106–123).** Truss part replaced; new abstract verbatim:
> Engineering preferences are often part measured, part judged: a simulator returns outcomes, but their trade-off is
> unknown and qualities such as manufacturability are not simulated. Preferential Bayesian optimization (BO) assumes
> everything or nothing is measured; both fail in the middle. Without whole-design comparisons, regret has a worst-case
> floor; without a simulator, the exponent of the comparisons needed grows with the dimension d. With a simulator for
> the measured part and design comparisons for the rest, we prove for an analysed algorithm that, asymptotically, human
> effort is independent of d when the unmeasured quality depends on a known small set of variables (a hint); d is paid
> in simulations. Our method, PM-PBO-SD, learns the trade-off from design comparisons. On five held-out problems lifted
> to d=50 with a synthetic unmeasured quality, told the hint, its regret after 100 comparisons is 0.65 noise scales
> (pre-registered variant: 0.63) against 5.33 for preference-only BO told the hint (1.25 if also given the
> unobservable true lift) and 1.45 for BOPE-then-refine, which first learns the trade-off from outcome comparisons. On
> natural trusses (d=25–120), not told the hint (outside our bound), PM-PBO-SD beat preference-only BO (confirmatory,
> 0.94±0.27 against the stronger at 100 comparisons, not 20) and a guessed-trade-off hybrid (mostly on one truss), but
> not BOPE-then-refine, which was ahead by 1.10±0.23 (pre-registered). No method won everywhere; the hint did not
> help on the trusses.

Removed: "a plain two-phase pipeline recovers most of the gap" (replaced by its level 1.45); "outcome comparisons led
to a collapse on one truss" (now inconsistent with H2; the PM-PBO collapse is in intro, §4, §5.6, Table 2).

**01_introduction.tex**
- l. 30–31 (Fig. 1 caption) "seed 0 on the development problem; final regret 0.03 … in (a) and its compared designs
  in (b)" → "seed 0, development problem; regret 0.03 … (a) and compared designs (b)" (space).
- l. 41 → 41–43: added "Methods of this kind get g fixed in advance, learned first from outcome comparisons, or learned
  jointly (ours); which is best depends on the problem." (family framing).
- l. 48–50 → 50–52: "for an analysed round-batched algorithm" → "for an analysed algorithm" (space).
- l. 56–58 → 58–59: "(1.25 if it is also given the true lift, a reference; no method observes it; §5.4); a plain
  two-phase pipeline recovers 3.9 of the 4.7" → "(1.25 if also given the true lift, which no method observes) and 1.45
  for a plain two-phase pipeline".
- l. 64–67 → 65–71 (truss bullet): "Told the hint, neither variant … PM-PBO collapsed … Not told the hint, PM-PBO-SD
  passed a confirmatory test (…), outside our d-free bound" → not told first: passed vs preference-only BO (100 not
  20), "ahead of a guessed-trade-off hybrid that collapsed on one truss; but the two-phase pipeline (20 outcome, then
  80 design comparisons) was ahead of it by 1.10 ± 0.23, and so was a hybrid given the true trade-off"; told-hint
  sentence kept.

**03_theory.tex l. 71–72 → 71** (In words after Cor. 3.4): removed the explicit linear-kernel N_S formula, kept the
pointer to Cor. B.9/B.11 (space; formula is in App. B).

**04_method.tex**
- l. 53 "PM-PBO-SD, which we recommend" → "PM-PBO-SD, our main variant".
- l. 54–58 → 54–57: removed the effort numbers (28→44 etc.; they remain in §5.3 and the Fig. 3 caption) and "On the
  trusses the stage drove a collapse; without it, truss cell means did not collapse" → "On the trusses told 𝒥, PM-PBO
  collapsed on one truss and PM-PBO-SD did not; not told 𝒥, a method that asks outcome comparisons first was the best
  without oracle information (§5.6)".
- l. 70 → 69–70: added "All are members of one family within our three-query framework; which is best depends on the
  problem (§5)."

**05_experiments.tex**
- l. 35 Table 2 caption: "+ unless stated".
- l. 43–46 Table 2: lifted-told row "PBO also given W: 1.25, a reference; no method observes W" → "PBO given the
  unobservable W: 1.25"; lifted-not-told "passes registered test" → "passes test"; **trusses-not-told row**
  "pre-registered practical gain: +0.94±0.27 at 100, not at 20" → "gain over PBO +0.94±0.27 at 100, not 20; BtR ahead
  of PM-PBO-SD by 1.10±0.23, true-g hybrid by 0.84; guessed-g hybrid behind (one truss)"; trusses-told row "had higher
  mean regret than not told in 6/6 cells" → "worse told than not told in 6/6 cells (means)".
- l. 59: dropped "(Table 10)" pointer after BOPE range (space).
- l. 81–104 → deleted from main: Table 3 (per-problem held-out SD/PM/PBO/BtR/D_SD/D) **moved unchanged to App. C**
  (`app_experiments.tex` before Table app-heldout); l. 125 → 100 text now cites it as "(per problem: Table 9)".
- l. 110–114, 117–119 (Fig. 3 caption) shortened; every number and "target 2 gives it the flattest median" kept.
- l. 138–141 → 113–115 ("Costs"): "pooled at d = 50 it leads from 20 on" dropped (positive; space).
- l. 143–149 → 117–123 (Human effort): reworded shorter, all numbers and the caveats kept.
- l. 185–208 → 159–174: "How much of this needs our method?" — list "(trade-off learned throughout, simulation
  placement, model form)" → "from BtR"; "Is knowing the lift subspace enough?" condensed: kept 0.87, 5.33→1.25, 0.62 ±
  0.16, 0.60 ± 0.15, p = 0.002, the registered "remainder …" sentence, RE41/RE61 concentration, +0.28 (p = 0.08),
  learned-embedding failure, HeSBO, untested REMBO/ALEBO/BAxUS; dropped the 95 % CI, "not a competing method or formal
  upper bound", "search still covers all d", the RE41-corner explanation and the Holm detail (all in App. C.12).
- l. 211–220 → 177–186 (Hybrids): condensed; all numbers kept; "level on RE61" dropped.
- l. 225–238 → 191–200: the two §5.5 paragraphs merged; "unlike our adaptation in §4 it keeps the published AR1 model
  and EUBO" dropped; all negatives kept.
- l. 243–246 → 205–207: first truss study design sentence shortened ("BOPE's two problems (d = 5, 7)" → pointer).
- l. 250–258 → 211–219: "better than PM-PBO in 10 of 10 seeds" dropped (positive).
- l. 270–278 → 231–236: "descriptively, it is also ahead of PBO told 𝒥" dropped (positive); "(as composite BO
  would; §6)" → "(as composite BO would)"; "Here, 'the variant' is PM-PBO-SD. Without being told …, the variant
  replicated. Told them, it was …" → "Told the members, PM-PBO-SD was …". "The told-𝒥 thesis is not supported on the
  trusses" kept.
- **new l. 249–274 "Simple simulator baselines"** (fourth pre-registered study): context (shortened), H1 frozen
  sentence, notes/72 TRUSS120 sentence (27/40, +12.4, +0.05, −0.84, not diagnosed), oracle clause A (0.84 ± 0.22),
  H2 frozen sentence + 17/20, 6/6 cells, every leave-one-out, notes/72 required "matched in number … not in query type"
  sentence, n = 20 (+8.19 ± 3.84), H3 (9.30 ± 2.19, Holm 5.7e-6), BtR lowest non-oracle mean (3.60 vs 4.69), combined
  sentence, clause A not a strength of PM-PBO-SD, structure-specific failures not predicted.
- **new l. 276–280 "One family, no single winner"**: lifted told 𝒥: ours 0.63 vs BtR 1.45; trusses not told: BtR
  3.60 vs 4.69; "different settings and BtR arms"; "As BtR asks outcome comparisons first, these alone do not explain
  the told-𝒥 collapse of PM-PBO."

**06_related.tex l. 3–18 → 3–14**: the two paragraphs merged; "with simple-regret and sample-complexity results" →
"(theory: …)"; LILO "language feedback" gloss and "under Bradley–Terry feedback / for Thompson sampling" dropped; all
citations kept.

**07_conclusion.tex**
- Limitations l. 3–14 → 3–15: (4) and (6) merged ("A3 is assumed; the bounds are asymptotic …"), renumbered to (1)–(8);
  (5) adds "and BtR and a true-trade-off hybrid on the trusses"; (8) "BOPE was the only other simulator-using method
  run on them" (now false) → "PM-PBO-SD's truss results were known when its simulator baselines were registered, and
  its lead over the guessed-trade-off hybrid rests on one truss".
- Conclusion l. 17–20 → 18–21: "We recommend the {S,D} core (outcome comparisons drove the truss collapse), with the
  hint only when ĥ is accurate" → "Not told it on trusses, it beat PBO after 100 comparisons (a practical gain, not
  evidence for the d-free claim), but BOPE-then-refine was ahead of it: which member of the family is best depends on
  the problem. Use the hint only when ĥ is accurate; it never lowered mean regret in a confirmatory truss cell."

## C. Appendix

- **New `sections/app_truss_simb.tex` = App. C.11 "Trusses: simple simulator baselines (fourth pre-registered
  study)"**, input after C.10 in `app_experiments.tex`: why; registration hash and integrity (frozen 3 s before job
  start, notes/70 fixes, byte-copied code families e679…/8f7a…, bit-identical reproduction checks, 720/720 valid,
  analysis-script hash and file-time caveat, adversarial recomputation); disclosures (i) PM-PBO-SD results known
  beforehand, (ii) BtR is the not-told round-2 arm, lifted BtR was told 𝒥, no lifted counterpart, (iii) the "can only
  favour PM-PBO-SD" disclosure did not hold, (iv) the wrong pre-stated TRUSS72 expectation (B1 collapsed on TRUSS120,
  Theiner-lin on TRUSS72; undiagnosed; not attributed to the cliff mechanism); Table 19 arms + simulation counts
  (102/196/292; one SD run 290); design; Table 20 criteria (i)–(iv) for H1–H3 with classes; registered results
  (t-intervals, HL, verbatim reference sentence, capped values); Table 21 per-cell mean regret [n = 20] of every arm
  (with the confirmatory arms), Δ per cell with wins, regret split, R1–R3 leave-one-out; n = 20 paragraph; H2
  matching paragraph (94 %-consistent outcome comparisons, no oracle access); exploratory bullets (rank by truss,
  learned/true/guessed with p = 0.19 caveat, outcome comparisons and the collapse, not beside H2, lifted
  counterparts); compute.
- `app_experiments.tex`: held-out Table 3 moved here (before Table app-heldout); "Outcome comparisons" subsection: "On
  the trusses they hurt" → told-𝒥 PM-PBO statement + "Not told 𝒥, BOPE-then-refine … lowest mean truss regret of all
  arms without oracle information and was ahead of PM-PBO-SD by 1.10 ± 0.23; so outcome comparisons alone do not
  explain the collapse"; Compute adds "that of App. C.11 720 (about 4.4 node-hours)".

## D. Figures (space only; data unchanged)

Fig. 1 height 1.85 → 1.72 in, Fig. 2 1.75 → 1.6 in, Fig. 3 4.0 → 3.3 in (legend moved down; its ε = 1/3 appendix
versions regenerated identically). Font sizes unchanged. `data_fig2.csv` and `data_fig_comparisons_vs_d.csv` are
byte-identical after regeneration. Noted in `figures/README.md`.

## E. Judgement calls for the user

1. The main-text context sentence is condensed and the registered reference sentence (R1–R3 levels, paired Δ, wins)
   is in the appendix only; the main text gives BtR 3.60, SD 4.69, the R1 clause (0.84 ± 0.22) and a pointer.
2. Table 3 (per-problem held-out results) moved to the appendix to fit 8 pages; pooled values remain in Table 3
   (formerly 4) and the text.
3. The explicit linear-kernel N_S formula was removed from §3 "In words" (still in App. B).
