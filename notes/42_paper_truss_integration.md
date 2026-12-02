# 42 — Paper: integration of the BOPE-problem / truss block (notes/33, 36, 39, 40, 41) (2026-11-30)

Writer: paper writer. Sources: notes/33 (pre-registration), 36 (analysis) with 39's corrections, 40 (diagnosis) with
41's corrections. No experiment code, results or notes 33–41 were changed. Nothing was submitted and nobody was contacted.

Build: `latexmk -pdf -interaction=nonstopmode main.tex` with
`PATH=/global/common/software/nersc9/texlive/2024/bin/x86_64-linux:$PATH` (TeX Live 2024, the same tree as
`build_named.log`). Log: `paper/icml/build_truss.log`. Result: compiles (60 pages). The main text ends at the bottom of
page 8; Impact Statement, AI Use Statement and References start on page 9. There are no undefined references or
citations. The only warnings are the pre-existing ones: six overfull hboxes in 02/03/04/05, also present in
build_named.log, and the `OT1/ptm/m/scit` font-shape warnings. One new overfull table, the truss table in the
appendix, was fixed with `\resizebox`.

Line numbers below refer to the files **after** the edits.

## 1. Main-text claims: before → after

| file:line | before | after | why |
| --- | --- | --- | --- |
| main.tex:108–110 (abstract, end) | (ended at "Without the hint, simpler hybrids beat ours.") | added: "A second pre-registered test, on truss problems with 25 to 120 natural design variables, failed: told the hint, our method was worse than preference-only BO in all 10 seeds, because its model of the simulator extrapolates badly where stresses rise steeply." | failed registered test stated up front |
| sections/01_introduction.tex:60 | "and outcome comparisons contribute nothing measurable." | "…contribute nothing measurable on these problems." | on the trusses they hurt (C4) |
| sections/01_introduction.tex:65–68 (new contribution bullet) | — | "**A failed test and a failure mode** (§5.6). On trusses with d = 25–120 natural variables, the pre-registered test failed: told the hint, our method was worse than preference-only BO in all 10 seeds. When its outcome model extrapolates badly, our method can fail, and design comparisons on the hint cannot repair it." | negative result among the contributions |
| sections/01_introduction.tex (after the itemize) | "The next section makes the setting precise." | removed | space |
| sections/01_introduction.tex:24 | fig1 at 0.72\textwidth | 0.68\textwidth | space |
| sections/02_setting.tex (end) | "The next section asks what each combination of query types can achieve." | removed | space |
| sections/04_method.tex:70 (end) | "…evaluate the method. / The experiments now test whether this works where it should: at high d, on problems the method was never tuned on." | second sentence removed | it suggested a general high-d claim; also space |
| sections/05_experiments.tex:8–9 | (Problems paragraph ended at "…normalized outcomes.") | added "A second pre-registered study uses BOPE's own two problems and three trusses (§5.6)." | pointer |
| sections/05_experiments.tex:21 | "…so A7 holds. The same bump, with a fixed centre, is used on every problem." | "…so A7 holds." | space; the fact remains in Limitations (2) and App. disclosure (4) |
| sections/05_experiments.tex:36 | "…earlier version (§5.5). Further disclosures are in App. C.3." | "…earlier version (§5.5)." | space; the pointer remains in Limitations |
| sections/05_experiments.tex:43 | "…on all 24 tasks by at least 2 SE, and in 479 of 480 paired runs." | "…on all 24 tasks by at least 2 SE." | space (a positive detail; no negative dropped) |
| sections/05_experiments.tex:51–53 | "The next question is whether the combination avoids both failures." | "…avoids both failures on these lifted problems; on naturally high-dimensional trusses it did not (§5.6)." | scope the "avoids" claim |
| sections/05_experiments.tex:57, 173 | fig2, fig3 at \textwidth | 0.93\textwidth | space |
| sections/05_experiments.tex:156 | "On our tasks, where 𝒥 is exactly right by construction, the hint is the most valuable single question…" | "On the lifted tasks, …" | on the trusses being told 𝒥 helped only on the 25-bar truss |
| sections/05_experiments.tex:164–166 | "Both arms search continuously. They differ in how the trade-off is learned (updated by every comparison, against frozen after 20 outcome comparisons), in where simulations are placed (at plausible optima during the run, against all before the first design comparison), and in the model form. We do not attribute the 0.82 to any one of these." | "Both arms search continuously; they differ in how the trade-off is learned (throughout, or frozen after 20 outcome comparisons), in where simulations are placed, and in model form, and we do not attribute the 0.82 to any one of these." | space; same content |
| sections/05_experiments.tex:196–198 | "Our predictions, written before these runs, fared as follows: 'the true-trade-off hybrid ties ours within 0.5 on at least 4 of 5 problems' held (it is better on 5 of 5); 'the guessed hybrid is at least 1 worse on at least 4 of 5' and 'BtR ties ours within 0.5 on at least 4 of 5' were refuted (2 of 5 each)." | "Of three predictions written before these runs (each for at least 4 of 5 problems), one held (the true-trade-off hybrid ties ours within 0.5; it is better on all 5) and two were refuted (the guessed hybrid is at least 1 worse, and BtR ties ours within 0.5, each on only 2 of 5)." | space; both refutations kept |
| sections/05_experiments.tex:199–201 | "Outcome comparisons add nothing measurable (App.), so the method works without them." | "On these problems outcome comparisons add nothing measurable (App.), so the method works without them; on the trusses they hurt (§5.6)." | C4 result |
| sections/05_experiments.tex:222–245 (new §5.6) | — | "BOPE's problems and trusses: a failed high-dimensional test". It states: BOPE setting, with no gap above the registered 1-noise-scale threshold in a ceiling-limited block and PBO-TS trailing BOPE by 0.80 (p = 0.032) on one cell; BOPE losing 10.2–21.8 once the bump is added, with ours/PBO at 0.11–1.14; the primary truss test failed (D = −43.0 ± 16.1, worse in all 10 seeds; per truss +0.63/−128/−1.33; −0.35 ± 0.84 without the 72-bar); every other truss prediction failed; ours w/o outcome comparisons did not fail and beat ours 10/10; the mechanism (cliff, global GP ringing caused by cliff simulations, no design-space term when told 𝒥); worse than the box centre in 7/10 runs on both 72-bar utilities; regret up to ~1600; not told 𝒥 it fails early and is repaired later; BOPE, using the same outcome-model code, fails under ttm; pointer to App. C.8 | required failure statement |
| sections/06_related.tex:9–12 | "Preferential BO learns … \citep{gonzalez2017pbo,takeno2023skew}. Regret bounds under Bradley–Terry feedback were given by \citet{xu2024principled}, \citet{pasztor2024} and \citet{kayal2025bohf}, and for Thompson sampling by \citet{lazzaro2026ts}. Our analysis builds on…" | "…\citep{gonzalez2017pbo,takeno2023skew}, with regret bounds under Bradley–Terry feedback \citep{xu2024principled,pasztor2024,kayal2025bohf} and for Thompson sampling \citep{lazzaro2026ts}; our analysis builds on…" | space; same citations |
| sections/07_conclusion.tex:5 | "(3) High dimension comes from one lifting construction…" | "(3) Our positive high-d evidence comes from one lifting construction…" | scope |
| sections/07_conclusion.tex:11–13 | (list ended at (8)) | added "(9) The naturally high-dimensional truss test failed. Our method has its own failure mode: when the outcome model extrapolates badly, it can end far worse than preference-only BO, and told 𝒥 it does not recover (§5.6)." | limitation |
| sections/07_conclusion.tex:16–21 | "…with the hint set, lowers held-out regret at d=50 from 5.33 to 0.63; most of this is available to a plain two-phase pipeline. On our tasks, the most valuable question…" | "…with the hint set, lowers regret on lifted held-out problems at d=50 from 5.33 to 0.63, mostly also reached by a plain two-phase pipeline. On naturally high-dimensional trusses the method failed: its outcome model extrapolated badly. On the lifted tasks, the most valuable question…" | scope plus the failure |

Audit, with no change needed:
- The abstract and intro held-out claims already say "five held-out … problems embedded in d=50"; they are literal.
- The Fig. 2 caption says "on the five held-out problems", so it is scoped.
- The theory text says "the experiments test the scaling" and keeps the condition that the outcome model is accurate; this is consistent with the failure.
- The native-d claim ("roughly matches well-tuned PBO") is consistent with block B (PBO 0.25 ahead, p = 0.053; told 𝒥 a tie of −0.01).
- No main-text sentence says the method "avoids failure modes" in general. The only "avoids" (05:51) is now scoped.

## 2. Appendix

- New file `sections/app_truss.tex` (257 lines), included at `sections/app_experiments.tex:298` as App. C.8 "BOPE's problems and trusses (second pre-registered study)". It contains:
  - The design of blocks A/B/C, the arm names, the deviations from BOPE, the s_ref unit, and the truss outcome and dimension facts. The tasks are as separable as the lifted ones.
  - **Screening:** all 7 truss cells pass. The near-maximiser caveat is stated. The 0.04 s gap on TRUSS72 Chebyshev is worded per note 39 finding 7: "found by a direct evaluation of U; outside the registered check; regrets understated by ≥ 0.04; paired differences unaffected".
  - **Table 11:** every criterion with its verdict: A1 NOT MET (refuted), A2 moot, A3 NOT MET (not worse), B1 MET, B2/B3/B4 NOT MET (B3's second part met), C1 NOT MET (refuted), C2/C3/C4 NOT MET, C5 NOT MET (positive direction), screening all pass.
  - **C5 is fragile:** labelled per note 39 finding 8 as "a registered secondary prediction that failed in the positive direction; not a registered claim; no multiplicity control". The comparator numbers given are +0.68 ± 0.45 (p = 0.19) against the best preference-only arm, +0.76 (p = 0.08) against the earlier PBO, and ours w/o OC 0.79 better.
  - **Table 12** (blocks A, B) and **Table 13** (block C, with D, seed counts and p).
  - **Block A wording** per note 39 finding 9. No gap reached the registered 1 s_ref threshold (0.06–0.45 utility units). PBO-TS trails BOPE on CC pwl by +0.80 ± 0.36 (p = 0.032). On BOPE's own metric BOPE is ahead in 3/4 cells by ≤ 0.5. The block is ceiling-limited, and we do not say BOPE's gap is absent.
  - **Block C:** C1 is refuted without TRUSS72 too, and C2–C4 magnitudes lean on the 72-bar cells (note 39 finding 6). Being told 𝒥 helps only on the 25-bar cells.
  - **Task-construction disclosures** (note 39 findings 3 and 4, note 41 findings 7 and 8):
    - BOCoDe's wide area bounds (335:1);
    - the KS floor, so that "peak stress" is mostly the KS constant;
    - the actual fractions: medians 0.95/0.88, 72 %/43 % above 0.9, 9 %/2.5 % above 0.99, tail to −9.4/−37, not "flat over 99 %";
    - 6/10 of ours' TRUSS72 Chebyshev recommendations are feasible;
    - the TRUSS25 optimum violates the displacement limit (127 %), and so do all recommendations of ours, PBO and BOPE;
    - not a screening criterion, so the verdicts stand.
  - **Failure diagnosis:** note 41's replacement paragraph, nearly verbatim in our notation, then evidence bullets:
    - no harness bug;
    - global ringing caused by the cliff simulations (41 %/39 % of uniform designs above 1.1; refit without cliff simulations removes it);
    - the feedback loop (53 % impossible profiles; 11.9 %/16.6 % cliff simulations against 2.0 %/3.3 %);
    - why told 𝒥 does not recover (cliff designs never won a design comparison; worse than centre 7/10; regret up to 1612, next 1198);
    - ours not told 𝒥 *recovers rather than avoids* (6/10 above 100 at n = 20 on Chebyshev, 9/10 on ttm; removing â brings the failure back 9/10 and 10/10);
    - BOPE uses the same outcome-model code, so it is not independent; its Chebyshev failure is one seed (644), and its ttm failure is broad (6/10 above 50);
    - the true-h counterfactual, **labelled diagnostic only**: it shows ĥ is the trigger. An equal-weight sum of the true outcomes is as good or within 3 on 3/4 cells, so the preference part is not shown to be adequate, and ĝ is part of the mechanism;
    - replay fidelity is "of the same kind", not a reproduction (33 → 104).
- `sections/app_experiments.tex:329–330` (Compute): "The study of App. C.8 has 1,430 runs, not included in the node-hours below." I also added an `\authorcheck` to add its node-hours, because I could not verify them.

## 3. Page budget

Before the edits, the main text ended on page 8 with about one column free. The new material needed about 1.3 columns, and I recovered the rest by:
- removing three transition sentences and one duplicated sentence;
- compressing two passages in §5.4 and one in related work;
- shrinking Figs. 1–3 slightly (0.72 → 0.68, 1.0 → 0.93, 1.0 → 0.93 \textwidth).

No negative result was removed from the main text. The two refuted hybrid predictions, the RE35 worsening, the native-d failure and the "not yet adversarially reviewed" disclosure all remain.

## Round-3 fixes (notes/43 referee report), 2026-11-30

Writer: paper writer. Sources: notes/43, with the cited notes/36, 39, 40, 41 (and 37/38 for the named-baseline sentence).
No experiment code, results or notes 33–41/43 changed; nobody contacted. The referee's [R43] post-hoc numbers
("simulator arms without outcome comparisons beat PBO by 0.5–2") were **not** used (unverified); no recommendation to
drop outcome comparisons was added beyond "the variant without outcome comparisons did not collapse" (C4, regret 1.2–6.1).

Build: `PATH=/global/common/software/nersc9/texlive/2024/bin/x86_64-linux:$PATH latexmk -pdf -interaction=nonstopmode main.tex`
(same tree as build_truss.log). Log: `paper/icml/build_r3.log`. Exit 0, 60 pages. Main text ends on the last line of
page 8 (Conclusion); Impact Statement starts page 9. No undefined references/citations. Remaining overfull boxes are all
< 2 pt (eq. 2, Table 4, one conclusion line); previously 78, 51, 45, 20, 18 pt. Page 2–4, 7, 8 rendered to PNG and
inspected: the joint-model display, Table 2 and Algorithm 1 no longer collide; the Theorem 3.3 display stays in its column.

Line numbers are **after** the edits.

### MUST-FIX

| file:line | before | after |
| --- | --- | --- |
| main.tex:108–113 (abstract) | "…worse than preference-only BO in all 10 seeds, because its model of the simulator extrapolates badly where stresses rise steeply." | "…in all 10 seeds (pooled over three trusses), with no advantage even without the worst truss. Simulations of thin-member designs, where the response drops off a cliff, made the outcome model predict physically impossible outcomes across the design space, and outcome comparisons on these predictions drew the learned trade-off and the search toward them. Without outcome comparisons the method did not collapse." (notes/41 f.2, notes/40 §2(a), notes/39 f.6, C4) |
| sections/07_conclusion.tex:13–21 | "On naturally high-dimensional trusses the method failed: its outcome model extrapolated badly." | "On naturally high-dimensional trusses our method failed: simulations of thin-member ``cliff'' designs made its outcome model wrong across the design space, and outcome comparisons on the impossible predictions drew the trade-off and search toward them; without outcome comparisons it did not collapse." Also: "Neither end … suffices" → "In our theory and on the lifted tasks, neither end … suffices" (f.13); last sentence → "The hint was the most valuable question we measured on the lifted tasks; on the trusses it raised our regret on 5 of 7 cells." (f.5, f.13) |
| sections/app_truss.tex:197–199 | "…low-weight designs whose true stresses are far beyond the limits." | "…low-weight designs whose true normalized stress or displacement outcomes are far below the model's prediction (some infeasible, some feasible but scored badly by the registered $g$)." (agrees with disclosure (2): 6/10 feasible) |
| sections/04_method.tex:6–9 | one-line `\[ f(x)=…,\quad k_f(x,x')=… \]` (78 pt overfull, over the right column) | `align*`, $k_f$ on its own line |
| sections/03_theory.tex:102–114 (Table 2) | last column `\Omega(\epsilon^{-(2+m/\max\{\nu_y,1\})})`; tabcolsep 2.5pt; {S,O,D} row on one line (45 pt overfull, into Algorithm 1) | caption defines $\bar\nu_y=\max\{\nu_y,1\}$; entry uses $m/\bar\nu_y$; {S,O,D} human-effort cell split over two lines; tabcolsep 2pt. Font size unchanged (\small). |
| sections/03_theory.tex:51–57 (Thm 3.3 display, 51 pt overfull) | `equation*` on one line | `multline*`, outcome and simulation terms on line 2 |
| sections/02_setting.tex:7, 14, 38–41 (Table 1, eq. 2; 18/20 pt overfull) | tabcolsep default; "engineer's trade-off between outcomes"; `\Bigl(\tfrac..\Bigr),\qquad` | tabcolsep 2.5pt; "trade-off between outcomes"; `\bigl(…\bigr),\ \ ` ; "In the analysis we set s=1" removed (already in Table 1 caption); r(x̂) row drops ", in noise scales" (in the s row) |

### SHOULD-FIX applied

| file:line | before | after | finding |
| --- | --- | --- | --- |
| sections/05_experiments.tex:218–224 (§5.6 split into 3 paragraphs) | one paragraph "The truss test failed." | "BOPE's problems." / "Trusses: the test failed." / "Why." | f.12 |
| 05_experiments.tex:221–224 | "BOPE loses 10.2–21.8, and our method and matched PBO end at 0.11–1.14" | "BOPE's regret is 10.2–21.8; not told 𝒥, ours ends at 0.25–1.14 and matched PBO at 0.11–0.89 (PBO ahead in all four cells, by 0.25 ± 0.11, p = 0.053); told 𝒥, they tie (−0.01 ± 0.09)." (Table 12, notes/36 B2/B3). Dropped from main text: "BOPE's PBO baseline trails by 0.80, p = 0.032" (still in App. C.8 / Table 11) | f.10, f.12 |
| 05_experiments.tex:229–235 | "Every other truss prediction failed too (Table 11); ours without outcome comparisons did not fail and beat ours in 10 of 10 seeds." | "Every other truss prediction failed too (one, C5, in the positive direction; Table 11). Being told 𝒥, exactly right here too, raised our regret on 5 of 7 truss cells (by 3.8 on TRUSS120 and 129 on TRUSS72) and lowered it only on the two 25-bar cells. Ours without outcome comparisons did not collapse (regret 1.2–6.1 on the five primary cells) and beat ours in 10 of 10 seeds. The truss g∘h has 14–34 effective directions (99 % of E[∇∇ᵀ]), the lifted tasks 2–3." (app_truss.tex:30–32, 153–155; Table 13) | f.4 (fallback wording), f.5, f.6, f.7 |
| 05_experiments.tex:236–249 ("Why.") | mechanism text ("rings and predicts unattainable … across much of the box … no design-space term …") | same mechanism, now explicitly: cliff simulations cause the ringing (refit without them removes it); outcome comparisons on impossible profiles teach ĝ to favour them; more simulations land on the cliff (11.9 % vs 2.0 % without OC); plus one theory sentence: "In Theorem 3.3 this is the simulator-error term α w̄(N_S), the only one in which d enters: the guarantee needs an accurate ĥ, which these simulations did not give." Removed from main text: "BOPE … fails under target-then-minimize" (in App. C.8) | f.1(b,c), f.9(i) |
| 05_experiments.tex:202–203 | — | "In every pooled native-d comparison we ran, including block B of §5.6, preference-only BO is level or nominally ahead." | f.10 |
| 05_experiments.tex:209–213 | — | "Our reimplementation of Theiner et al.'s model, given the true trade-off, is ahead of ours at 20 comparisons on 5 of 8 small problems and behind at 100 on 8 of 8; our extension told 𝒥 ends 1.77 ± 0.17 behind ours at d = 50 (problem-level 95 % interval −0.40 to 3.94; run, not validated). BOAP reduces to BO on a proxy here and ends ≥ 10 behind." (app_experiments.tex:244–267) | f.11 |
| sections/01_introduction.tex:61–62 | "At native dimension (3–7) the method roughly matches well-tuned preference-only BO." | "At native dimension (3–7) preference-only BO is level or nominally ahead (by 0.01–0.25)." (0.05 breadth, 0.11 frozen, 0.25 block B, 0.01 block B told 𝒥) | f.10 |
| 01_introduction.tex:63–67 | "When its outcome model extrapolates badly, our method can fail, and design comparisons on the hint cannot repair it." | "Outcome comparisons on a badly wrong outcome model drove it to bad designs that design comparisons on the hint could not repair; without outcome comparisons it did not collapse." | f.3 |
| 07_conclusion.tex:4–6 (lim. 3) | "…one lifting construction that makes high-d cells nearly separable;" | "…one lifting construction whose measured part g∘h has 2–3 effective directions (the trusses: 14–34);" | f.6 |
| 07_conclusion.tex:10–11 (lim. 9) | "The naturally high-dimensional truss test failed. Our method has its own failure mode: when the outcome model extrapolates badly, …" | "The truss test failed, also without the 72-bar truss (−0.35 ± 0.84); told 𝒥, design comparisons do not repair a badly wrong outcome model (§5.6)." | f.3 |
| 05_experiments.tex:51–53 | "…on naturally high-dimensional trusses it did not (§5.6)." | "…it failed in a different way (§5.6)." | f.13 |
| 05_experiments.tex:100–103 | separate paragraph "Roughly flat in d on four problems (not pre-registered)" incl. "The ablation without outcome comparisons is equally flat, BtR is not flat on three problems, and the lifting makes high-d cells nearly separable" | merged into the primary-test paragraph: "Post hoc, our regret is roughly flat in d on four problems (at most 0.18 per unit of log d) and rises on RE42 (0.17 to 1.38); the lifted measured part has only 2–3 effective directions (App. C.8)." | f.12 (space), f.6 |
| 05_experiments.tex (Costs) | "This is where the theory's dependence on d lands." | removed (replaced by the theory sentence in "Why.") | f.12 |

### Space recovered (no negative result removed)

To fit the additions in 8 pages:
- Fig. 1 width 0.68 → 0.54, Figs. 2 and 3 0.93 → 0.78 \textwidth. **Check that the figure labels are still legible in print**; Fig. 1's are now small.
- Captions shortened: Fig. 1, Fig. 3, Table 3 (dropped "all except PBO use about 150 simulations", which is in §5.3 Costs), Table 4 (dropped the search-type remark for told-𝒥 arms and "the true trade-off is unknown in practice").
- Removed: "the smallest possible with 10 seeds" (p = 0.001); "A simulator without a model buys nothing: best of 152 random simulations … 5.61" (a positive point, still in the appendix); "telling this hybrid 𝒥 raises its pooled regret from 2.59 to 3.85" (in Table 4); the method's "trade-off is never frozen" sentence (repeated in the hybrid list); §3's "states the main results informally…" sentence; related work's lower-bound sentence (already in §3.1's "In words"); Kayal lemma sentence moved from §3.3 into related work.
- Compressed without content change: Protocol paragraph, 40-comparison sensitivity sentence (all numbers kept: 0.64 ± 0.14, 1.27, 0.18 ± 0.15, p = 0.14, RE35 worse), the three-predictions sentence (both refutations kept), intro "What drives the gain" bullet (dropped "regret 14 and 4"), related work.
- Kept in main text: both refuted hybrid predictions, RE35 worsening, native-d failure, "without the hint simpler hybrids beat ours", anytime caveat, "not yet adversarially reviewed" disclosure, all truss negatives.

### Not done
- f.4's [R43] table / "0.5–2" sentence (unverified; instruction). f.9(ii) recommendation to drop outcome comparisons (instruction).
- f.15 (app_experiments.tex:285–287 BOPE a ≡ 0 note) and f.16 ("not yet adversarially reviewed" → "independently recomputed, fairness not reviewed"): not in this round's brief; left for the author.
- Equation (2)'s number now sits on its own line (no overflow, one line of vertical space).

## Figure/abstract pass (2026-11-30)

**Problem.** Figs. 1–3 were built at 6.75 in with 7–8 pt text but included at 0.54 / 0.78 \textwidth, so they printed at ≈3.5–4.3 pt (Fig. 1) and ≈5–6 pt (Figs. 2–3). Abstract (≈290 words) spilled into the second column.

**Figures (data unchanged; only size, layout, label text placement).** All three are now figure* built at exactly \textwidth = 6.75 in (saved tight bbox width 6.75 in) and included at `\textwidth`, no scaling (`sections/01_introduction.tex`, `sections/05_experiments.tex`).
- Fig. 1 (`fig1_concept.py`): 6.75 × 1.89 in. Figure legend and the slice-annotation box removed; their content moved into the caption (dots = one run of an earlier version, simulated outcomes in (a) / compared designs in (b), lighter = earlier; crosses joined by a line = outcome comparison; slice with x1, x4 fixed, diamond projected; contours of g(h(x)) rising toward the diamond; outcomes normalised). Axis labels shortened ("measured outcome y1/y2"). Colour-bar ticks 6.5 → 7 pt (rc default). Kept: "achievable h(X)" and "regret of diamond = 10.0 s" labels, 7 pt. Same task, same run, same regret (10.00 s, matches logged bope_floor).
- Fig. 2 (`fig2_heldout_dimension.py`): 6.75 × 2.39 in (panels 1.75 in tall); titles 7.5 → 8 pt; g∘h annotation 6.5 → 7 pt; legend tighter (labelspacing 0.25).
- Fig. 3 (`fig4_family.py`): 6.75 × 2.27 in (panels 1.6 in); legend moved down (it touched the x labels) and tightened.
- `style.apply_icml()` now sets matplotlib's mathtext sub/superscript shrink factor 0.7 → 0.875, so subscripts in 8 pt labels print at 7.0 pt (they were 5.3–5.6 pt). This also applies to Fig. 5 when `make_all.sh` is next run (Fig. 5 was not regenerated in this pass).
- Fig. 3's figure* block moved one paragraph earlier in the source (before "How much of this needs our method?") so it floats to the top of p. 7 instead of p. 8; text unchanged.

**Measured smallest font size at print (PyMuPDF spans inside the figure areas of main.pdf):** Fig. 1 7.0 pt (largest 8.0); Fig. 2 7.0 pt (largest 8.0); Fig. 3 7.0 pt (largest 8.0). Before: Fig. 1 ≈3.0 pt (subscripts) / 3.5 pt, Figs. 2–3 ≈4.1–5.5 pt.

**Abstract** (main.tex): ≈290 → 207 words (math counted as one word). Same order: problem → both extremes fail → theorem (analysed round-batched algorithm, asymptotic, known small set; d paid in simulations) → held-out pre-registered result (0.63 vs 5.33, d = 50, synthetic unmeasured quality on three variables given as a hint) → decomposition (plain two-phase pipeline with the same information recovers 3.9 of the 4.7) → truss failure (told the hint, worse than preference-only BO in all 10 seeds; outcome comparisons on a badly wrong outcome model drew the search toward physically impossible outcomes; without them it did not collapse). No new claims or numbers. Dropped from the abstract (still in the paper): "about 150 simulations", "our method adds 0.8", "Without the hint, simpler hybrids beat ours", "(pooled over three trusses)", "no advantage even without the worst truss", the thin-member cliff mechanism detail.

**Build.** NERSC TeX Live 2024 latexmk (`build_figabs.log`): 60 pages; main text ends on p. 8 (Impact Statement starts p. 9); same 3 pre-existing overfull hboxes (≤1.8 pt), no new warnings. Rendered pages 1–9 at 150 dpi checked by eye: all figure text legible, no overflow, legends clear of axis labels. Old figures/scripts/tex backed up in the session scratchpad only.
