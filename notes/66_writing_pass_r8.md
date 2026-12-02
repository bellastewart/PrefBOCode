# 66 — Writing pass r8: referee round 6 (notes/65) (2026-12-01)

All MUST-FIX and SHOULD-FIX items of notes/65 were applied, each checked against the note it cites. There were no new
experiments. The only new computation was a read-only recomputation from existing truss JSONs (§C). Fig. 1 and Fig. 3
were regenerated from existing logs (§D). Nobody was contacted. The only web access was reading public pages: the PMLR
proceedings page and PDF of Kayal et al. (2025), the NeurIPS proceedings PDF of Pásztor et al. (2024), and a search
result about Steinwart et al. (2006).

The two experiments being prepared elsewhere (truss simulator baselines; MOPTA08) are not mentioned anywhere.

Backup of the pre-r8 sources and PDF: `<scratchpad>/r8/pre/`. Pre-r8 Fig. 1, Fig. 3 files and scripts:
`<scratchpad>/r8/` and `<scratchpad>/r8/figpre/`.

**Build.** NERSC TeX Live 2024 `latexmk -pdf` → `paper/icml/build_r8.log`.
- 73 pages. No undefined references or citations. One pre-existing overfull box (1.4 pt).
- The main text ends on p. 8 with the Conclusion's last line. p. 9 starts with the Impact Statement.
- Abstract: 225 words.
- Pages 1–9 were rendered with PyMuPDF to `<scratchpad>/r8/p01–p09.png` and checked by eye. Appendix pp. 42 and 44
  were also rendered (`app42.png`, `app44.png`).
- The smallest text in the main text is 5–6 pt, and it comes only from text-mode primes and dagger superscripts, as
  before r8. The figures were built at print size with text ≥ 7 pt.

## A. MUST-FIX M1 (placeholders and draft wording)

**Orange `\CHECK` at app_theory_main.tex:995: resolved, not deferred.**
- Notes 05, 08–11 and 53–54 contain no write-up of it. I wrote the reduction out in the "Convention on operators"
  paragraph:
  - S is finite-dimensional, hence closed, and W = S ⊕ S^⊥.
  - T = T_S ⊕ cI, with T_S ⪰ cI, so T is bounded, self-adjoint, positive and boundedly invertible.
  - The Loewner order splits as T ⪯ T′ ⟺ T_S ⪯ T′_S and c ≤ c′ (for different vectors, take the joint span).
  - The two Woodbury identities of Eq. (29) are verified line by line.
- No `\CHECK` remains. The macro is still defined but unused.

**Kayal remark (App. B, Remark B.18): verified against the PMLR version, and the `\authorcheck` box was removed.**
- PMLR 267:29449–29468; PDF from the mlresearch v267 GitHub assets.
- Checked:
  - Theorem 4.7 is stated for a fixed pair and λ unrestricted, under the hypothesis "observation points independent
    of the observation values".
  - The Appendix C sentence "The stochastic term is a sub-Gaussian random variable … 1/2-sub-Gaussian" is verbatim.
  - The operator is G_t(θ⋆, θ_t), and eq. (41) is "G_t(θ1,θ2) ⪰ κ^{-1}V_t … also from the proof of Lemma 12".
  - κ = sup 1/μ̇(f(x) − f(x′)) (eq. 2), defined through the true f.
  - The estimator is the unconstrained regularised minimiser (eq. 7).
  - Theorem 4.1's multiplier is L(B + √((κ_r/λ) log(2R|X|/δ))).
  - The T_0 condition is eq. (27), 2β^(1)·…·√(Γ/⌈√T0⌉) ≤ 1/4.
- Pásztor et al., NeurIPS 2024 proceedings PDF: Lemma 12 is "Gradients to Parameters Conversion", stated "for all
  t ≥ 0 and norm B-bounded θ1, θ2". This replaces the old "numbering of the proceedings version was not checked".
- The remark now says that its numbers and quotes are those of the PMLR version and are the same in arXiv v1.
- "An earlier draft of this remark also questioned the union bound … our error" became a plain statement: "The union
  bound in their Theorem 4.1 is not affected: …".
- "script a supplementary script, rerun for this revision; an independent replication is a supplementary script" →
  "supplementary script, independently replicated".

**Draft-provenance wording removed:**
- app_theory_main:
  - "first-draft multiplier … whose output we read but did not rerun" → "it uses the multiplier with log(2R/δ) …".
  - "Both sources were reopened for this revision" (Fact) → deleted.
  - "taken from the earlier analysis notes and has not been re-derived here" → "only sketched; not proved in this
    paper".
  - "Numerical experiments in the project notes (an independent review, …)" → "Exploratory numerical experiments (…;
    not part of our results)".
  - "an independent numerical check observed this numerically" → "a numerical check confirms this".
  - "shared summary for the two files" / "from this file" / "Not proved in either file" → "Appendices A and B" /
    "this appendix" / "either appendix".
  - "The experiments should include the {S,D} baseline" → "PM-PBO-SD in our experiments is a practical version of
    the {S,D} learner".
- app_overview: "ported from the two reviewed theory drafts …" → deleted.
- app_theory_setting:
  - "we believe this is the case for the SE kernel …; not verified at source" → "this holds for the SE kernel, whose
    RKHS consists of restrictions of holomorphic functions on ℂ^m [Steinwart et al. 2006]". The source was confirmed
    by search, not opened.
  - "this file" → "this appendix".
  - "companion file" (×4) → "Appendix B" / "Proposition B.16".
  - "This point is from report an independent review" → deleted.
  - C_φ numerics: "confirmed by the independent computation in an independent review; an independent review lists 39.0
    … appears to be an error there" → "an independent computation agrees except at (2, 5/2), where it gives 39.0
    instead of our 36.2".
  - "the value computed in an independent review" → "computed numerically".
  - "corrects … the claim of report an independent review" → a neutral sentence.
  - "(An independent review observed this numerically …; Our revision-2 sentence … was wrong for ν_a < 1.)" → "…;
    so for ν_a < 1 the naive learner attains this exponent".
  - "Correction to an independent review, Section 5.5" → "On the exponent 2 + m/ν_y".
  - "Neither independent review found a prior statement" → "We found no prior statement in a literature search that
    was not exhaustive".
  - "It should be presented as a short adaptation" → "We regard it as a short adaptation".

**Cross-reference names fixed (found while checking).** cleveref filed every shared-counter environment as "Theorem",
so a lemma, remark or corollary was printed as "Theorem A.1" and so on. `main.tex` now adds
`\AddToHook{env/<name>/begin}{\crefalias{theorem}{<name>}}` for proposition, lemma, corollary, fact, conjecture,
definition, example and remark. Main-text references now read, for example, "Lemma A.1", "Remark A.33",
"Corollary B.14, Remark B.18".

## B. SHOULD-FIX items

- **S1 (§4).** "effort nearly flat … grows mildly" →
  - mean comparisons to regret ≤ 2 rose "40 to 44, partly by its schedule; more at regret ≤ 1" with the stage, and
    "from 28 to 44 (+56%)" without it, against "34 to 100" for PBO told 𝒥.
  - Source: notes/57 R1 (28.2 → 44.0 = +56%; PBO 33.8 → 99.8; PM ε = 1 +17.6).
- **S2 (hint on trusses).** Added in §5.6, Table 2 and the Conclusion; numbers in §C.
- **S3.**
  - Intro thesis: "A hint … can accelerate this: it helped greatly on our lifted problems, where the outcome model was
    accurate, and did not help on the trusses."
  - §5.6: the notes/57 R3 sentence, condensed: about 10× larger ĥ error on the trusses (App. C.8; a proxy, not evidence
    for the floor), "so we suggest the hint only when ĥ is accurate (untested)".
  - Conclusion: "{S,D} core …, with the hint only when ĥ is accurate: it never lowered mean regret in a confirmatory
    truss cell."
- **S4.** The intro reads "(1.25 if it is also given the true lift, a reference; no method observes it; §5.4)".
  Table 2 reads "PBO also given W: 1.25, a reference; no method observes W; §5.4".
- **S5 (abstract).** Added "(1.25 if also given the true lift, a reference no method observes)". To stay at 225
  words:
  - "(0.63 for the pre-registered variant that also asks outcome comparisons)" became "(pre-registered variant:
    0.63)";
  - "embedded in" became "lifted to";
  - "ended with lower regret" became "had lower regret";
  - "noise scales" after 0.94 was dropped (the unit is given earlier).
- **S6 (§5.2).** "an earlier version of our method beats BOPE by 10.26".
- **S7.** "every other truss prediction failed too, one (C5) favourably: not told 𝒥, PM-PBO beat PBO by 1.87 ± 0.47,
  above the predicted (0, 1)". Source: notes/36 C5.
- **S8.** Limitation (7) now reads "2(d+1)+50 simulations per run (≈150 at d = 50, ≈290 at d = 120)".
- **S9 (§5.5, Theiner).** Added "not validated: unlike our adaptation in §4 it keeps the published AR1 model and EUBO,
  and failed its pre-written trace test in 30 of 50 runs". Source: notes/37 §8, notes/38.
- **S10.** "Exploratory: both are roughly flat in d on four problems …".
- **S11 (Fig. 1).** Regenerated with PM-PBO-SD (§D). The caption now reads "one run of PM-PBO-SD told 𝒥 (seed 0 on
  the development problem; final regret 0.03): its 41 simulated outcomes … compared designs". The outcome-comparison
  crosses are gone.
- **Missing negatives (notes/65).**
  - Limitation (9) adds "one registered g with a synthetic a" and "BOPE was the only other simulator-using method run
    on them".
  - The Fig. 3 caption adds "target 2 gives it the flattest median".

## C. Hint on trusses (computed read-only)

Data: `/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf`, `sim_design_composite_v3{,_knownS}`, seeds 10–29, 20 per
cell. Regret is `final.regret / noise_scale_s`. Mean regret per cell, told vs not told 𝒥:

| cell | told | not told | told − not | told worse (seeds) | median paired diff |
|---|---|---|---|---|---|
| TRUSS25-R | 4.58 | 4.50 | +0.07 ± 0.54 | 6/20 | −0.64 |
| TRUSS25-H | 5.10 | 4.86 | +0.24 ± 1.06 | 10/20 | 0.00 |
| TRUSS72-R | 3.76 | 3.66 | +0.10 ± 0.70 | 7/20 | −0.49 |
| TRUSS72-H | 21.60 | 4.04 | +17.56 ± 16.64 | 5/20 | −0.38 |
| TRUSS120-R | 6.28 | 5.85 | +0.42 ± 0.96 | 9/20 | −0.13 |
| TRUSS120-H | 6.05 | 5.23 | +0.82 ± 0.71 | 13/20 | +0.77 |

- The means agree with notes/49 §4 to rounding (R/H assigned by matching notes/49's per-cell means).
- Told had the higher mean in **6/6 cells**. The median paired difference favoured being told in 4/6 cells.
- Pooled per seed: +3.20 ± 2.79, told worse in 10/20 seeds, one-sided Wilcoxon p = 0.22.
- The paper reports this as descriptive: "higher mean regret than not told in all 6 cells (by 0.07–0.82; 17.6 on the
  TRUSS72 cell with the collapses; descriptive: the median paired difference favoured being told in 4)".
- The intro thesis says "did not help on the trusses", not "never helped": in the first study, being told 𝒥 helped
  PM-PBO on 2 of 7 cells (notes/36).

## D. Figures

- **Fig. 1** (`figures/scripts/fig1_concept.py`). RUN and OUT can now be overridden by environment variables. The
  default run is now
  `v5_R3_dev/RE37_chebyshev_bump_lam3.93_dnat_fa5087__sim_design_composite_v3_knownS__b100__s0.json`.
  - This is frozen code e450d3c649c72ddc, the same hash as the held-out runs.
  - The run has 41 simulations, 0 outcome and 100 design comparisons, and final regret 0.03 s.
  - The task panels are unchanged. The figure is 6.75 × 1.89 in, and `figures/README.md` has a note on the change.
- **Fig. 3** (`fig_comparisons_vs_d.py`). The height was reduced from 4.6 to 4.0 in to make space. The data and fonts
  are unchanged; the regenerated CSV is byte-identical. The appendix ε = 1/3 figures were regenerated at the same
  height.

## E. Space (main text ≤ 8 pages; no negative dropped)

Space was recovered as follows:
- **Fig. 3 caption.** Condensed; every number and disclosure is kept.
- **§5.4 oracle paragraph.**
  - Kept in the paragraph: the reference statement, the information asymmetry, "search covers all d", P2/P3 with
    "mean … 4/5", G with CI, the registered "remainder …" sentence, the RE41/RE61 concentration, the RE41-corner
    clause, and without-RE41 +0.28 (p = 0.08).
  - Moved to App. C.11 (Table 20 has them): per-problem RE34/RE35/RE42 values, the learned embedding's 4.69/p and its
    MAP/prior details, and the HeSBO median floor.
  - The learned-arm "failed its development check" disclosure and the single-subspace HeSBO scope stay in the main
    text.
- **Elsewhere in §5.4.** In "Simulator and hint interact", the duplicate SD numbers were cut (they are in Tables 2–4;
  SD 3.72 is kept in the text). The BtR-difference list was condensed. "14.28 of 14.40 … 4.02 of 4.12" became "over
  97% of it on both".
- **Related work.** The Dubey/Shao sentence became one clause, and BOAP's "preferences assist, but do not define, the
  objective" was cut.
- **Conclusion.** Rewritten shorter. "Outcome comparisons added nothing at d = 50, helped slightly at d = 20" is
  dropped here and remains in §5.4.
- **Intro truss bullet.** The S2 sentence was not added there; it is in Table 2, §5.6 and the Conclusion.
- **Table 2.** Ragged-right columns (`array` package added) with narrower Theory text ("no d-free bound").

## Left for the user (not touched)

1. Impact Statement: template text plus `\authorcheck`.
2. AI Use Statement: `\authorcheck`. The author must write it.
3. App. C intro (`app_experiments.tex:5`): prepare the anonymized supplementary archive (`\authorcheck`).

No other `\authorcheck`, `\CHECK` or `\pending` remains in the sources.

## Derivation fixes after notes/69 (2026-12-01, r8b)

All four GAPs from notes/69 were fixed in `paper/icml/sections/app_theory_main.tex` ("Convention on operators"
paragraph, now lines 976–1009). The pre-edit file is backed up at
`<scratchpad>/app_theory_main.pre_r8b.tex`.
- **Item 4 (scope of the convention).** The first sentence now uses the notes/69 corrected LaTeX: every operator is of the form
  ϑI + Σα_iφ_i⊗φ_i, *or an inverse, square root or difference of such operators*. All of them leave 𝒮 and 𝒮^⊥
  invariant and act as scalars on 𝒮^⊥. This covers V^{-1}, H^{-1}, G^{-1}, V^{-1/2} and H − G.
- **Item 3 ("iff").** Now reads "T ⪯ T′ if T_𝒮 ⪯ T′_𝒮 and ϑ ≤ ϑ′ (and only if, when 𝒮^⊥ ≠ {0})". The
  splitting is stated explicitly for square roots, T^{-1/2} = T_𝒮^{-1/2} ⊕ ϑ^{-1/2}I, and for quadratic forms,
  ⟨ψ,T^{-1}ψ⟩ = ⟨ψ_𝒮,T_𝒮^{-1}ψ_𝒮⟩ + ϑ^{-1}‖ψ_⊥‖².
- **Item 7 (notation).**
  - k(ψ) is gone. Eq. M:eq:woodbury writes Φψ directly, and Φψ = (⟨φ_i,ψ⟩)_i is defined before the equation. This
    removes the clash with the kernel k (γ^k_τ, "k-kernel matrix"). The old trailing "with k(ψ):=Φψ" is now
    "which is the first identity".
  - The scalar in cI was renamed to ϑ (it was unused elsewhere). Φ^⊤c became Φ^⊤b for b ∈ ℝ^n, matching ‖Φ^⊤b‖ later
    in the appendix. "(Φ^⊤ is the adjoint of Φ)" was added. c now means only c := ΦH^{-1}ψ in Lemma P / Lemma E, plus
    the constants c_4, c_8, c′.
  - I_n is used throughout inside (K+τI_n).
  - A paragraph break was added before "The reduction, written out."
- **Item 8 (determinants).** Added "Determinants are taken of the restriction to 𝒮 (the span of all features
  involved)".

**SE-kernel claim (notes/69 item 11a), now checked against the source.**
- Source opened: Steinwart, Hush & Scovel, "An explicit description of the RKHSs of Gaussian RBF kernels", LANL
  preprint dated Feb 6, 2006 (the version closest to IEEE TIT 52:4635–4643).
  - Obtained from the public govdocs1 corpus (digitalcorpora.org, zip 417, file 417860.pdf).
  - sha256 d85f4ab6…3356. An earlier version dated Feb 1, 2005 (417864.pdf) has the same Corollary 3.5.
- **Corollary 3.5:** for X ⊂ ℝ^d, H_σ(X) = {f: X→ℝ | ∃g ∈ H_{σ,ℂ^d} with Re g|_X = f}, where H_{σ,ℂ^d} consists of
  entire functions. The text that follows says every f ∈ H_σ(X) "can be represented by a power series which
  converges on ℝ^d".
- **Mismatch:** our sentence said "restrictions of holomorphic functions". The source says *real parts of
  restrictions of entire functions*. These are equivalent in substance (g(z)+conj(g(z̄)) is entire and real on ℝ^d),
  but the wording did not match. Corrected in `app_theory_setting.tex` (≈ line 511) to: "every element of its RKHS on
  𝒴 is the real part of the restriction to 𝒴 of an entire function on ℂ^m, hence real-analytic on ℝ^m
  [Steinwart et al. 2006]".
- The unique-continuation argument is unchanged and valid.
- I did not put a theorem number in the paper, because the IEEE typeset numbering was not seen. It is Cor. 3.5 in
  both preprints.

**Not touched:** `paper/main_theorem.tex` is a superseded standalone draft. It still has the old
`\CHECK{routine; the reduction to $\mathcal S$ should be written out once …}` at line 1187, and the old convention
sentence at lines 1175–1179.

**Build.** NERSC TeX Live 2024 `latexmk -pdf -g` → `paper/icml/build_r8b.log`.
- 73 pages. No undefined references or citations; the only warnings are the existing OT1/ptm/scit font-shape
  warnings.
- The main text ends on p. 8 (Conclusion; the Impact Statement starts p. 9). It is unchanged, because all edits are
  in the appendix.
