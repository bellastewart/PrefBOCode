# 51 — Paper: integration of the confirmatory truss test (notes/47–50) and restructure (2026-12-01)

Writer: lead paper writer. Sources: notes/47 (frozen pre-registration), 48 (screening), 49 (analysis), 50 (adversarial
review; **all** of its corrections applied), 44 (post hoc no-OC check, verified), 42 (previous change logs and the
figure/abstract standard). No experiment code, results or notes 33–50 changed. Nobody contacted.

## Build

- `PATH=/global/common/software/nersc9/texlive/2024/bin/x86_64-linux:$PATH latexmk -pdf -interaction=nonstopmode main.tex`
  (TeX Live 2024, same tree as build_r3.log). TeX log copied to `paper/icml/build_conf.log`; latexmk stdout in
  `build_conf.latexmk.out`. Exit 0, 64 pages.
- Main text ends on p. 8 (Conclusion is the last block of p. 8, column 2). Impact Statement starts p. 9.
- No undefined references or citations. Warnings: the same 2 pre-existing overfull hboxes (1.4 pt and 1.8 pt), the
  pre-existing `OT1/ptm/m/scit` font warnings, and `h`→`ht` float notes, including those for the 3 new appendix tables.
- Figures are unchanged (still ≥ 7 pt as measured in notes/42). The new tables are appendix tables in `\small` (9 pt).
  The only text below 7 pt in pp. 1–8 is ordinary math sub/superscripts in running text and tables, which were there
  before.
- Rendered pp. 1–9 and 60–63 to PNG with PyMuPDF and checked them by eye: no overflow, Algorithm 1 lines 6–7 are the
  optional outcome stage as the text says, and the appendix tables sit before §C.10 (`\FloatBarrier`).
  PNGs: `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/conf51/final*.png`.
- Pre-edit copies of main.tex and sections/ are in the same scratchpad, in `backup_pre51/`.
- Preamble: `\usepackage{placeins}` added. It is used only for one `\FloatBarrier` at the end of the new appendix
  subsection.

## Story after the restructure

1. Theory: both extremes fail; with the simulator and design comparisons, human effort is free of d; outcome
   comparisons only reallocate effort. (Unchanged.)
2. Method: the core is {S, D}. Outcome comparisons are an optional stage, and the evidence says to leave them out.
   \ours is the frozen held-out version with the stage on, reported as frozen. "ours w/o OC" is the same method with
   the stage off.
3. Results, in order:
   - (a) the held-out lifted test, told 𝒥 (numbers unchanged);
   - (b) the truss test of the frozen method, which FAILED (with its mechanism);
   - (c) the confirmatory truss test of ours w/o OC: PASSED when not told 𝒥 and FAILED when told 𝒥 (P-pass + M4).
4. The hint thesis is scoped to the lifted problems. On the trusses the hint did not help.

## Main-text claims: before → after (line numbers after the edits)

| file:line | before | after | source / why |
| --- | --- | --- | --- |
| main.tex:93–111 (abstract, last 4 sentences) | "On five held-out engineering problems embedded in d=50, with a synthetic unmeasured quality on three variables given as a hint, our regret after 100 comparisons is 0.63 … against 5.33 … (pre-registered); a plain two-phase pipeline … recovers 3.9 of the 4.7. A second pre-registered test, on trusses with 25–120 design variables, failed: told the hint, our method was worse than preference-only BO in all 10 seeds, because outcome comparisons on a badly wrong outcome model drew the search toward physically impossible outcomes; without them it did not collapse." | "…depends on a known small set of variables (a hint); d is paid in simulations. In pre-registered tests on five held-out problems embedded in d=50, with a synthetic unmeasured quality on three hinted variables, our regret after 100 comparisons is 0.63 noise scales, against 5.33 for preference-only BO given the hint; a plain two-phase pipeline recovers 3.9 of the 4.7, and optional outcome comparisons add nothing. On trusses with 25–120 variables the hint did not help: told it, our method was not reliably better than preference-only BO, and with outcome comparisons it collapsed. Not told the hint and without outcome comparisons, it ended with lower regret than two preference-only baselines after 100 comparisons (by 0.94 ± 0.27 noise scales against the stronger) but not after 20, confirming a post hoc finding." Also "round-batched algorithm" → "algorithm". ≈ 223 words (was 207). | The M4 sentence is at abstract level ("hint did not help … not reliably better"; notes/47 §7). P-pass is given with the stronger comparator, "after 100 … not after 20", and the post hoc origin. "Did not collapse" is removed because of notes/50 f.10 (5/120 told-𝒥 runs ended above the cube centre). |
| sections/01_introduction.tex:5–6 | "…not written down anywhere. And some qualities are not simulated at all: whether the sheet thicknesses match standard gauges, or whether the part is easy to weld." | "…written down nowhere, and some qualities, such as ease of welding, are not simulated at all." | space |
| 01_introduction.tex:42–44 | "Our thesis … use the simulator for h, design comparisons for a, and one hint from the engineer, the small set of variables a depends on." | "…use the simulator for h and design comparisons for a, and, as a hint, ask the engineer for the small set of variables a depends on." | separates the core from the hint |
| 01_introduction.tex:49–54 (bullet 2) | "…for an analysed round-batched algorithm with one joint model of g and a, … Outcome comparisons move human effort between question types but do not reduce its order." | "…Outcome comparisons only move human effort between question types. Our method (§4) therefore has the simulator and design comparisons as its core, and outcome comparisons as an option that our evidence says to leave out." | brief item 1 |
| 01_introduction.tex:55–60 (bullet 3; was bullets 3 + 4) | "A pre-registered held-out test … 0.63 (with about 150 simulations) against 5.33 … (no simulations); the gap widens with d." + "What drives the gain … hint is worth 0.6 … 3.2 … BtR reaches 1.45; ours improves on it by 0.8, and outcome comparisons add nothing measurable here. Hybrids … beat ours given the true one … fail on two of five … without the hint, they beat ours. At native dimension … level or nominally ahead (by 0.01–0.25)." | "**Lifted problems, told the hint** … our regret is 0.63 … against 5.33 for preference-only BO told the hint; a plain two-phase pipeline recovers 3.9 of the 4.7. Hybrids with a fixed trade-off beat ours given the true one (an oracle) and fail on two of five problems with a guessed one; without the hint, they beat ours. At native d (3–7) preference-only BO is level or nominally ahead (by 0.01–0.25)." | merged for space. Every negative is kept. Dropped positives: "gap widens with d", 0.6/3.2, "+0.8" (all in §5.3–5.4). The simulation count is in Limitations (7). |
| 01_introduction.tex:61–66 (bullet 4) | "**A failed test and a failure mode** … told the hint, our method was worse … in all 10 seeds. Outcome comparisons … drove it to bad designs that design comparisons on the hint could not repair; without outcome comparisons it did not collapse." | "**Natural trusses, d=25–120** (§5.6, 5.7). The pre-registered test of our frozen method, told the hint, failed (worse than preference-only BO in all 10 seeds): outcome comparisons on a badly wrong outcome model drew it to bad designs. A pre-registered confirmatory test without outcome comparisons passed when not told the hint (lower regret than two preference-only baselines after 100 comparisons) and failed when told it. On the trusses the hint did not help." | brief items 2–3; literal "lower regret" (notes/50 f.7) |
| sections/02_setting.tex:46 | "Assumptions. The formal statements are in App. A; here they are in words." | "Assumptions (formal statements in App. A)." | space |
| 02_setting.tex:60–61 | separate paragraph "A ceteris paribus question (A4) is well posed iff … (A3)" | the same sentence appended to the A7 paragraph | space |
| sections/03_theory.tex:28–31 | "…the measured part is just an unknown d-dimensional function … The statement concerns the exponent of 1/ε: it is asymptotic and minimax, and with the constants we can prove it says nothing at the accuracies of any experiment … It is a short adaptation of known lower bounds…" | "…comparisons must find a narrow bump anywhere in [0,1]^d. The statement is asymptotic and minimax and says nothing at the accuracies of any experiment; it adapts lower bounds for scalar feedback … to Bradley–Terry feedback." | space; caveats kept |
| 03_theory.tex:36–40 | PM-MR description (2 sentences) | same content, shorter | space |
| 03_theory.tex:72–76 | "…For a squared-exponential kernel on h this takes N_S=Õ(m(Γa+Γy)/ε²) simulations, with d hidden in a log^{2(d+1)} factor; for a linear kernel, Õ(…d²/ε²) … On a small toy problem the bound exceeds the range…" | "…(for a linear kernel on h, N_S=Õ(m(Γa+Γy)d²/ε²); other kernels: Cor. B.x)… On a toy problem the bound exceeds the utility's range at 100–200 comparisons; it is a statement about scaling, which the experiments test." | space; the SE-kernel rate is in the appendix |
| 03_theory.tex:117 | "These results say which information to combine. The next section turns the analysed algorithm into a practical method." | removed | space |
| sections/04_method.tex:11–12 | "an outcome comparison of (y,y') is a duel of the g-component alone" | "…, if used, is a duel…" | optional component |
| 04_method.tex:20, 27 (Algorithm 1) | REQUIRE "outcome-stage target τ_O; cap n/2 on outcome comparisons"; IF "g not yet resolved … to τ_O and N_O<n/2" | REQUIRE "optional outcome stage with target τ_O"; IF "stage on, g unresolved on ĥ(M), N_O<n/2" | the outcome stage is marked optional; behaviour of the frozen method unchanged |
| 04_method.tex:43–50 | "Algorithm 1 first asks outcome comparisons until …, then design comparisons … With N_O=0 it is the {S,D} variant 'ours without outcome comparisons'." | "The core of Alg. 1 is the {S,D} learner of §3: it simulates plausibly optimal designs to refine ĥ and asks design comparisons with the pair rule of the analysed algorithm. Lines 6–7 add an optional outcome stage … The version frozen for the held-out test, PM-PBO, has this stage on, and we report it as frozen; with it off we write *ours w/o OC*. Our evidence says to leave it out: on the lifted problems it changes nothing measurable, and on the trusses it drove a collapse (§5.4, 5.6)." | brief item 1: core plus optional OC; the frozen method is not renamed or retro-fitted |
| 04_method.tex:52–53 | "The same framework contains simpler methods. They use the same simulator…" | "Simpler methods use the same simulator, design comparisons on 𝒥 and search, and differ only in…" | space |
| 04_method.tex:62–63 | "Learned jointly: ours. Both comparison types update g for the whole run." | "…Design comparisons (and outcome comparisons, if used) update g for the whole run." | optional OC |
| 04_method.tex:66–70 | "\ours differs in ways the proof does not cover: … The theory motivates the design; the experiments evaluate the method." | "The proof does not cover PM-PBO's Laplace posterior …, fixed width ω=1 instead of β, lack of rounds and elimination, refitted outcome model, and continuous search." | space; same list of gaps |
| sections/05_experiments.tex:8–10 | "A second pre-registered study uses BOPE's own two problems and three trusses (§5.6)." | "Two further pre-registered studies use BOPE's own two problems and three trusses (§5.6, 5.7)." | new study |
| 05_experiments.tex:12–14 | "…(they put the optimum on a corner of the cube or cost nothing to ignore; only RE42 passes)…" | "…rarely pass our screening (only RE42 does)…" | space (reasons in App. C.1) |
| 05_experiments.tex:30–31 | "…in at most three pre-declared rounds…" | "…in at most three rounds…" | space ("pre-declared" is in App. C.3) |
| 05_experiments.tex:34 | "10 (held-out) or 20 (breadth) seeds" | "10 (held-out, first truss study) or 20 (breadth, truss confirmatory) seeds" | new study |
| 05_experiments.tex:51 | "The next question is whether the combination avoids both failures on these lifted problems; on naturally high-dimensional trusses it failed in a different way (§5.6)." | removed (§5.6/5.7 now carry the truss answer) | space |
| 05_experiments.tex:101–108 | separate "Without the hint." and "Costs." paragraphs; "The next subsection asks where the 4.70 comes from." | the same text run into the primary-test paragraph with *Without the hint:* and *Costs:* lead-ins; the transition sentence is removed | space; all numbers kept |
| 05_experiments.tex:157–166 | "…Our method improves on it by 0.82 ± 0.19 (9 of 10 seeds), most on RE42 (1.99). Per problem the gain is at least 2 SE on RE34, RE41 and RE42 (unadjusted … 0.027, 0.027, 0.002); after Holm … only RE42 remains. … (pooled 1.27; change 0.18 ± 0.15, p = 0.14; RE35 worse). Outcome comparisons are not the source: dropping them changes our regret by 0.02 ± 0.08." | "…0.82 ± 0.19 (9 of 10 seeds); after Holm correction over the five problems, only the gain on RE42 (1.99) is significant. … narrows the gap nominally to 0.64 ± 0.14 (change 0.18 ± 0.15, p = 0.14; RE35 worse). Outcome comparisons are not the source: dropping them changes our regret by 0.02 ± 0.08 (post hoc: ours w/o OC keeps 4.68 of the 4.70 over PBO)." | notes/44 §2.5 (+4.68 of +4.70, post hoc) added; the unadjusted per-problem p values are dropped (still in App.) |
| 05_experiments.tex:173–175 | "The failure is entirely in the measured part (14.28 of 14.4 on RE41), because a residual on x_𝒥 cannot correct a wrong proxy in the other 47 variables." | "The failure is in the measured part (14.28 of 14.4 on RE41): a residual on x_𝒥 cannot correct a wrong proxy." | space |
| 05_experiments.tex:179 | "…not yet adversarially reviewed. On these problems outcome comparisons add nothing measurable (App. C.7), so the method works without them; on the trusses they hurt (§5.6). We turn to the regime…" | "…not yet adversarially reviewed." | now said in §4 and in §5.4 (l. 164–166); avoids repetition |
| 05_experiments.tex:183–190 | "…failed (−0.05, …). This used an earlier version … Post hoc (not pre-registered), the two are equivalent within ±0.25 noise scales on the whole curve. The frozen method … Per problem, the earlier version is ahead on RE61 (d=3, five outcomes; 0.55) … (Fig. 4, App. C.4). In every pooled native-d comparison we ran, including block B of §5.6, …" | "…failed (−0.05, …), with an earlier version of our method (no continuous search or outcome stage). The frozen method … Per problem … RE61 (0.55) and RE33 (0.45) … (Fig. 4). In every pooled native-d comparison we ran, including BOPE's problems (§5.6), preference-only BO is level or nominally ahead." | space. Dropped the post hoc ±0.25 equivalence (a point in our favour; it remains in App. C.4). The native-d negative is kept. |
| 05_experiments.tex:204 (subsection title) | "BOPE's problems and trusses: a failed high-dimensional test" | "Natural trusses: the frozen method failed" | results order (b) |
| 05_experiments.tex:206–210 | "BOPE's problems." paragraph (ceiling-limited block; BOPE 10.2–21.8; ours 0.25–1.14, PBO 0.11–0.89, PBO ahead 0.25 ± 0.11, p = 0.053; told, tie −0.01 ± 0.09) | one sentence: "…and on BOPE's two problems (d=5,7), where preference-only BO is level with or nominally ahead of ours (by 0.25 ± 0.11 not told 𝒥; told 𝒥, a tie at 0.01 ± 0.09) and BOPE fails once the bump is added (App. C.8)." | space. The native-d tie is kept; the ceiling-limited block A is in App. C.8. 0.01 is the same tie written in the "PBO ahead by" direction. |
| 05_experiments.tex:210–216 | "Trusses: the test failed. … D=−43.0 ± 16.1 … Every other truss prediction failed too (one, C5, in the positive direction; Table 11). Being told 𝒥 … raised our regret on 5 of 7 truss cells (by 3.8 on TRUSS120 and 129 on TRUSS72) and lowered it only on the two 25-bar cells. Ours without outcome comparisons did not collapse (regret 1.2–6.1 on the five primary cells) and beat ours in 10 of 10 seeds. The truss g∘h has 14–34 effective directions…" | "The primary test failed. … D=−43.0 ± 16.1 (per truss +0.63, −128, −1.33; −0.35 ± 0.84 without the 72-bar truss). Every other truss prediction failed too (one in the positive direction; Table 11). Being told 𝒥, exactly right here too, raised our regret on 5 of 7 truss cells. Ours w/o OC, told 𝒥, did not collapse **in this study** (regret 1.2–6.1; better than ours in 10 of 10 seeds)." | "in this study" scopes it (notes/50 f.10). The per-cell 3.8/129 values and the 14–34 directions are now in App. C.8 and Limitations (3). |
| 05_experiments.tex:218–228 ("Why.") | full mechanism, including "(refitting without them removes this)", "(regret up to about 1600)", "Not told 𝒥, the same failure occurs early and design comparisons later repair it" | the same mechanism, shorter: cliff near the optimum → the outcome GP predicts unattainable stresses → outcome comparisons teach ĝ to favour them → more cliff simulations (11.9 % vs 2.0 %) → told 𝒥, no design-space term, worse than the box centre in 7 of 10 runs; not told 𝒥, design comparisons on all variables later repair it; the simulator-error term of Thm 3.3 | space; mechanism kept; details in App. C.8 |
| 05_experiments.tex:230–238 (new §5.7 "Design.") | — | "Post hoc, on that study's seeds, ours w/o OC *not* told 𝒥 had lower regret than every preference-only arm at 100 comparisons; told 𝒥, it was ahead on 2 of 3 trusses. We registered a confirmatory test (App. C.9) on fresh seeds (10–29), with a on the original members and on one new, rule-chosen set of three members per truss (the same trusses, not new problems). Primary: not told 𝒥, against matched PBO and the stronger earlier PBO (both must pass five criteria); secondary (S1): told 𝒥, against PBO told 𝒥; Holm over the two." | notes/47 §2, §5–6; notes/44 §2.1–2.2. The new member sets are never called held-out problems. |
| 05_experiments.tex:240–250 (new "Not told the hint: passed.") | — | the frozen P-pass sentence verbatim (notes/47 §7), with notes/50 f.12 applied: "(n = 20)" → "(20 seeds)", and "ahead in Z/20 seeds" → "ahead of both in 15/20 seeds (of the matched one in 20/20)"; X = 1.98 ± 0.29, Y = 0.94 ± 0.27; "The pattern was first seen post hoc on seeds 0–9 of the same trusses. It holds at 100 comparisons, not at 20 (+0.34 ± 0.49, −0.01 ± 0.43)." Then: "Holm p=0.0027; both gaps are positive in 6 of 6 cells and leaving out any truss (Table 15); descriptively, it is also ahead of PBO told 𝒥. We claim lower regret, not that a was learned: on 5 of 6 cells some near-maximizers of g∘h are nearly optimal for U too. Simulations are not budgeted." | notes/49 §1, §3–4; notes/50 f.7 (no "learning a" framing), f.8, f.12, f.16. The optional suffix is allowed (Δ vs PBO told 𝒥 = +1.17 > 0). |
| 05_experiments.tex:252–259 (new "Told the hint: failed.") | — | the frozen M4 sentences: "Without being told the unmeasured members, the variant replicated. Told them, it was not reliably ahead of preference-only BO told the same members: Holm p=0.088, mean −2.04 ± 2.88 (median +1.45, 15/20 seeds ahead), ≤ 0 on TRUSS72 and on the new members; 5 of its 120 runs ended worse than the cube centre (one at 333), against 0 for its comparator. The failure turns on that one valid run; we do not discount it. The told-𝒥 thesis is not supported on the trusses. PM-PBO, run as a reference, again lost to PBO told 𝒥 on 2 of 3 trusses (median D<0; cliff-scale on the 72-bar truss only), consistent with, but not shown to be, the mechanism above." | notes/47 §7 M4 (also at abstract level); notes/50 f.10 ("5/120 … one at 333", not "one collapse"), f.11 (turns on one valid run; not rescued), f.13, f.14 (cliff scale only on TRUSS72; attribution untested) |
| sections/06_related.tex:3–25 | four paragraphs (Everything measured / Nothing measured / Measured signals… / Composite…) | two paragraphs ("Everything or nothing measured", "Measured signals plus design preferences" ending with the composite/misspecification sentences) | space; text and citations unchanged |
| sections/07_conclusion.tex:3 (lim. 1, 2) | "(1) The engineer is simulated (Bradley–Terry, no fatigue or drift). (2) … a synthetic bump on most tasks, the same on every problem." | "(1) The engineer is simulated (no fatigue or drift). (2) The unmeasured part is the same synthetic bump on most tasks." | space |
| 07_conclusion.tex:4–7 (lim. 3) | "Our positive high-d evidence comes from one lifting construction…" | "Our positive evidence told the hint comes from one lifting construction…" | the truss evidence is now positive for the not-told variant only |
| 07_conclusion.tex:7–8 (lim. 5) | "…learning it failed, and without it simpler proxy hybrids beat ours." | "…learning it failed; without it, simpler hybrids beat ours on the lifted problems; on the trusses it did not help." | hint thesis scoped |
| 07_conclusion.tex:10–11 (lim. 8) | "At 10–20 comparisons proxy baselines and PBO-EUBO can be ahead." | "At 10–20 comparisons other methods can be ahead; on the trusses ours w/o OC was not ahead at 20." | notes/49 n=20 |
| 07_conclusion.tex:11–12 (lim. 9) | "The truss test failed, also without the 72-bar truss (−0.35 ± 0.84); told 𝒥, design comparisons do not repair a badly wrong outcome model (§5.6)." | "The truss test of PM-PBO failed, also without the 72-bar truss (−0.35 ± 0.84)." | the repair statement stays in §5.6 "Why." |
| 07_conclusion.tex:12–13 (new lim. 10) | — | "The confirmatory truss result covers three trusses, one load case and one g, and shows lower regret, not learning of a." | notes/47 §7 "no claim covers other structures…"; notes/50 f.7 |
| 07_conclusion.tex:16–21 (Conclusion) | "In our theory and on the lifted tasks, neither end … suffices … removes d from human effort in our guarantee and, with the hint, lowers lifted held-out regret … On naturally high-dimensional trusses our method failed: … without outcome comparisons it did not collapse. The hint was the most valuable question we measured on the lifted tasks; on the trusses it raised our regret on 5 of 7 cells." | "In theory, a simulator plus design comparisons removes d from human effort. On lifted held-out problems at d=50, told the hint, this lowers regret from 5.33 to 0.63, mostly also reached by a plain two-phase pipeline. On natural trusses, not told the hint, it ended with lower regret than preference-only BO after 100 comparisons; told the hint, it was not reliably better. The hint helped on lifted tasks, not on trusses; outcome comparisons are best left out." | brief item 3 |

Unchanged on purpose: all held-out numbers, Table 3, Table 4, Figs. 1–3, the decomposition, the hybrids, the
Theiner/BOAP sentences, the native-d failure, and every pre-registered refutation. The frozen held-out method (\ours) is
not renamed. The text says it had the outcome stage on, and that dropping the stage changes its d = 50 regret by
0.02 ± 0.08 (+4.68 of +4.70).

## Appendix

- **New `sections/app_truss_conf.tex`** (App. C.9, "Trusses: confirmatory test without outcome comparisons (third
  pre-registered study)"), input after `app_truss` in `app_experiments.tex`. It contains:
  - **Why this test exists:** the notes/44 numbers (+2.66, +1.47, n = 20 values, told-𝒥 +1.28 on 2 of 3 trusses,
    378 tests looked at, none survives correction). It also gives the lifted no-OC equivalence (0.02 ± 0.08;
    +4.68 vs +4.70; at most 0.31 worse at any d).
  - **Registration and integrity:**
    - the SHA-256 `d2681f8d…882384` was frozen before screening and before any method run; code hash 9f44b6cd13255cf5;
    - the registration's required cell wording, verbatim, with the clarification "one new set of three members per
      truss";
    - no seed ≥ 10 existed before launch; 720/720 runs valid; N_O = 0 checked three ways;
    - analysis script hash `6a95c270…`, and its unverifiable timing stated (notes/50 f.15); the adversarial
      recomputation is mentioned.
  - **Table 14:** the arms, with roles (\ours as a reference, never tested), and the cells: members, λ and rule.
  - **Design:** P1/P2/P^S definitions and the tests. It also gives the registered power (primary 0.96 and S1 0.53 at
    half the in-sample effect), so S1 was the registered weak link.
  - **Screening caveat:** the near-maximiser check failed on 5/6 cells, with the cost_min values, so lower regret is
    not evidence of learning a (notes/50 f.7).
  - **Table 15:** every criterion with PASS/FAIL: primary C1–C5 PASS; S1(a) FAIL, (b) FAIL, (c) PASS (≤ 0 on TRUSS72),
    (d) FAIL; the \ours reference "replicates".
  - **Primary:** the t-interval, Hodges–Lehmann intervals, raw p values, and the unregistered sign and t tests. It
    names the registered outcome category (P-pass + M4) and the 65–75 % shrinkage against the discovery seeds.
  - **Table 16:**
    - per-cell Δ1, Δ2 and ΔS (mean ± SE, median, wins);
    - R-only and H-only values; leave-one-truss-out values; pooled values at 20 comparisons;
    - mean regret for all 6 arms per cell, including \ours;
    - cube-centre regret per cell. TRUSS25-R = 11.3 was taken from `screening_bopeprobs/rows_C1.json`; the other
      values come from notes/48–50.
  - **S1:** all five runs that ended above the cube centre, each with its centre value; 0/120 for PBO told 𝒥 and for
    not-told ours w/o OC; 1/120 for the earlier PBO. The 333 run is valid, and its regret is in g∘h. Being told 𝒥
    nominally raised the mean regret in all 6 cells (by 0.07–17.6; this is arithmetic on Table 16, not tested).
  - **Further registered descriptive results:**
    - against PBO told 𝒥: +1.17 ± 0.26, only +0.12 on TRUSS72 new;
    - against the per-cell best PBO: +0.75 ± 0.27;
    - the capped sensitivity, worded as notes/50 f.10 asks ("changes all five runs", not "only the one collapse");
    - at 20 comparisons, TRUSS120 Δ1 and Δ2 are negative in both cells;
    - \ours reference D per cell and truss medians: it replicates, at cliff scale only on TRUSS72 (30/40 runs above
      the cube centre); on TRUSS120 it is a loss of about 4. The attribution to the mechanism is labelled untested
      (notes/50 f.14);
    - simulations are not budgeted (about 196 per run on TRUSS72).
  - **Exploratory, labelled "not registered; no claims":**
    - S1 without seed 20 would pass. This is stated in both directions (notes/50 f.11): the run is a real failure, and
      even without it TRUSS72 is only +0.03;
    - the late instability of told-𝒥 runs (trajectory of seed 20).
  - **Disclosures:**
    - the "read-only" snapshot had write permission but was not written (notes/50 f.2);
    - the screening note was completed after the runs ended, but λ and the task files are pinned by hashes from before
      the first method run (notes/50 f.15);
    - compute: 720 runs, 3 nodes, 55 min, about 2.7 node-hours.
- `sections/app_experiments.tex`:
  - **§C.7 Outcome comparisons:** added "On the trusses they hurt: with them, \ours told 𝒥 lost to PBO told 𝒥 in
    both truss studies, at cliff scale on the 72-bar truss; without them it did not collapse in the first study, although told 𝒥 it ended worse than the cube centre
    in 5 of 120 runs of the third."
  - **§C.11 Compute:** added "that of §C.9 720 (about 2.7 node-hours)". 54:46 elapsed on 3 nodes, from notes/48.

## notes/50 corrections, and where each is applied

| note 50 item | applied at |
| --- | --- |
| 1. "one collapse" → "5/120 … worse than the cube centre (one at 333 s)" | 05:255; app_truss_conf S1 paragraph; capped bullet ("changes all five runs") |
| 2. the S1 failure turns on one valid run; do not rescue | 05:256 ("we do not discount it"); app exploratory bullet, in both directions |
| 3. "(n = 20)" → "(20 seeds)", and both seed counts | 05:240, 245–246 |
| 4. the \ours "known cliff failure" attribution is exploratory | 05:257–259 ("consistent with, but not shown to be"); app bullet ("an untested reading") |
| 5. no "learning the unmeasured preference" framing | 05:249–250; app screening caveat; Lim. (10); intro/abstract/conclusion say "lower regret" |
| f.12 the confirmatory effects are 65–75 % of the discovery effects | app "Primary" paragraph |
| f.13 the TRUSS72 and H means are driven by the 333 run (cell medians +1.06 / +1.64) | app Table 16 (medians shown) and S1 paragraph |
| f.2 / f.15 disclosures | app "Disclosures" |

## Not done / for the author

- The abstract is ≈ 223 words (the brief asked for ≈ 200). Cutting more would drop either the M4 sentence or the
  post hoc / "not after 20" qualifiers, all of which the registration requires.
- The Impact and AI-use statements are untouched (still `\authorcheck`).
- The adversarial review of the told-𝒥 proxy arms (the "not yet adversarially reviewed" disclosure) is still open, as
  before.

## Round-4 fixes (2026-12-01, after notes/52)

No experiments or numbers changed. No one was contacted. Pre-edit copies are in the session scratchpad
(`sections_pre_r4/`, `main_pre_r4.tex`). Each item was checked against the source notes and the frozen code
(`v5_bopeprobs/pmpbo/methods/v3.py`, which is identical to `v5_R3`), read-only.

- **f.1 MUST-FIX (theory scope):**
  - Conclusion: "a simulator plus design comparisons, **with the hint**, removes d from human effort". "Not told it,
    outside our d-free bound, PM-PBO-SD had lower regret after 100 comparisons, not after 20: evidence that a
    simulator plus design comparisons lowers regret in practice, not for the d-free claim."
  - §5.7: a "*Scope:*" sentence at the end of "Told the hint: failed". The passing configuration is outside Cor. 3.4,
    where human effort depends on d (03_theory "Without A7 …"). The covered configuration did not pass.
  - Abstract and intro: "(outside our d-free bound)".
  - No `\authorcheck` about a no-hint result was added, because none fitted naturally.
- **f.2:**
  - Abstract: "add nothing at d=50".
  - §4: "0.02 ± 0.08 … at d=50 (it helps by 0.31 at d=20)".
  - §5.4: "At d=20 they help, by 0.31 ± 0.11 (p=0.014; not pre-registered)" (notes/31 l.19 and §8).
- **f.3:**
  - Thm 3.3 (informal): "N_O=0 is allowed; the minimum then takes its first term".
  - Cor 3.4: "after burn-in it uses design comparisons only" (Cor. C1 assumes n^O_2=0).
  - §4 says the theory covers the {S,D} core.
- **f.4:**
  - app_theory_main {S,O,D} item: "(three query types; PM-MR with N_O>0)".
  - app_theory_setting table: "three query types".
  - PM-MR Comments (i): "Every budget n^O_r may be 0: Theorem B.5 holds with N_O=0 … Cor. C1 assumes n^O_2=0; only
    results about reallocation need N_O>0."
  - The PM-MR caption is unchanged.
- **f.5 Algorithm 1:** now follows `plan3`:
  - stage 1 uses the plausible maximizers of g∘ĥ, asks an outcome comparison if the g-difference sd > τ_O, and
    otherwise ends for good;
  - stage 2 takes the max-variance pair in 𝓜 and asks its predicted profiles instead if sd_g > max(τ_O, sd_a)
    (v3.py l.182–186);
  - the cap is N_O < n/2 (`max_frac_O`);
  - in stage 1 the simulation is chosen from the g∘ĥ plausible set.
  - Text: about 3 of the 15 outcome comparisons per run at d=50 are stage-2 substitutions (notes/31 §8: 2.7/run).
- **f.6:** §5.6 and §C.7: "mean regret 1.2–6.1 per cell …, but one 25-bar run ended at 23.4, above the box centre
  (11.3)" (notes/44 l.85, notes/36 l.131).
- **f.7:**
  - Abstract: "told it, our method without outcome comparisons was not reliably better than preference-only BO told
    it, and with them it collapsed on the 72-bar truss".
  - TRUSS120 is a loss, not a collapse (notes/50 f.14), so it is not called a collapse.
- **f.8:** Intro: "after 100 comparisons, not after 20, confirming a post hoc observation". The Conclusion has "not
  after 20".
- **f.9:** §C.7: "lost to PBO told 𝒥 on 2 of 3 trusses in both truss studies (it was ahead on the 25-bar truss)".
- **f.10 (naming):**
  - New macro `\oursSD` = PM-PBO-SD, defined in §4 as \ours with the stage off.
  - Every "ours w/o OC" in the main text and appendices was renamed.
  - §4 states that "ours" in tables and figures is \ours.
  - Captions of Table 3, Table 4, Fig. 2 and Fig. 3 say "Ours: PM-PBO (with outcome comparisons)".
  - §5.7: "Here, 'the variant' is PM-PBO-SD" is placed before the frozen M4 text. The frozen sentences are unedited.
- **f.11 (extra):** §5.7 adds "so this test mainly measures how well each method optimizes g∘h".
- **Space** (the main text had run onto p.9):
  - The paragraph "Relation to the analysed algorithm" moved to App. C.2. A 3-line version stays in §4.
  - The hybrid list became prose.
  - Algorithm lines 4–5 were merged.
  - Wording was trimmed in §3, §5.1–5.5, Related Work and Limitations. No result was dropped.
  - Table 1 is now `[b]`: p.2 has no float gaps, and Table 1 sits at the foot of p.3.
- **Build:** NERSC TeX Live 2024 latexmk (`build_r3.log`).
  - 63 pages; the main text ends on p.8, and the Impact statement starts on p.8.
  - No undefined references; the same 2 sub-2pt overfull hboxes as before.
  - Abstract ≈ 231 words.
  - Figures are unchanged, so fonts are unchanged.
  - Renders: scratchpad `r4fix/p1–8.png`.

---

## No-hint theory integration (2026-12-01)

Source: notes/53, revised after the review in notes/54 (see "Revision after review" in notes/53).

**Edits**
- **New file** `paper/icml/sections/app_theory_nohint.tex`, a copy of `paper/theory_nohint.tex`.
  - It is the subsection "Without the hint: design comparisons only" (`\label{NH:sec}`) in App. B (`app:main`), after
    `app_theory_main` and before "Open issues".
  - Labels: NH:sec, NH:prop:split, NH:eq:split, NH:lem:linear, NH:lem:scale, NH:prop:const, NH:rem:hintfloor,
    NH:rem:budget. None collides with an existing label.
  - Notation: the hint set is \sA, as elsewhere in the appendix (= \Ss = 𝒥 in the main text).
- **`main.tex`**: one line, `\input{sections/app_theory_nohint}`, after `\input{sections/app_theory_main}`.
- **`sections/03_theory.tex`**: one sentence in the paragraph after Cor. 3.4. It replaces "Without A7, γ_a becomes a
  d-dimensional information gain and human effort again depends on d." with:
  "Without A7, a design-comparison-only version has a bound matching a lower bound for every learner only in an
  idealised regime ($\nu>d$, accurate outcome model), no $d$-free guarantee, and no coverage of our truss experiments
  (\cref{NH:sec})."
  - A longer first wording pushed the last two lines of the Conclusion onto p. 9, so it was shortened.
  - Nothing else was trimmed.
- **§5.7 and the Conclusion**: checked and unchanged. Neither cites the new theory. Both already say the passing
  configuration is "outside our d-free bound" / "outside \cref{cor:effort-informal}" and call it "evidence … in
  practice, not for the d-free claim".

**Build**
- `PATH=/global/common/software/nersc9/texlive/2024/bin/x86_64-linux:$PATH latexmk -pdf -interaction=nonstopmode main.tex`
  - Exit 0, 67 pages (was 64).
  - 0 errors, 0 undefined references or citations.
  - The same 2 overfull boxes as before (1.4 pt, 1.8 pt).
  - Log: `build_nh.log`; latexmk stdout: `build_nh.latexmk.out`.
- Main text: the Conclusion ends on p. 8. The Impact Statement moved from p. 8 to p. 9; it is not main text.
- The NH subsection is on p. 51.
