# 60 — Writing pass r6: referee round 5 (notes/55), K7 review (notes/56), r5 analyses (notes/57 rev. + 59), references (2026-12-01)

Paper-text edits only. No experiments, analyses or figures were changed. Nobody was contacted; the only web access was
reading public pages for the reference check (§D). Backup of the pre-r6 sources:
`<scratchpad>/r6/sections_pre_r6/`, `<scratchpad>/r6/main.tex`, `<scratchpad>/r6/references.bib`.

Build: NERSC TeX Live 2024 (`module load texlive/2024`), `latexmk -pdf` → `paper/icml/build_r3.log`. 70 pages. No
undefined references or citations. Two overfull boxes ≤ 1.8 pt (pre-existing equation (2) line and Table 4). Main text
ends on p. 8 (the Conclusion's last line); p. 9 starts with the Impact Statement. Abstract: 225 words. Pages 1–9
rendered with PyMuPDF to `<scratchpad>/r6/p01–p09.png` and checked by eye.

## A. K7 hybrids (notes/56)
- §5.4 "Hybrids that fix the trade-off": applied F1 (guessed proxy is the best arm *without oracle information* on
  RE34/35/61, clearly ahead of ours only on RE34, level on RE61), F2 (true-g ahead on all five *by mean*, 9 of 10 seeds,
  individually significant on two), F3 (the residual cannot correct proxy error along the other variables; 4.02 of 4.12
  on RE42 added), F4 (reported the omitted K-e prediction: held 4/5, not RE42; K-b counted as BtR/K6). K-e row added to
  the appendix predictions table.
- F5: intro now says the guessed proxy fails badly on two of five problems and matches or beats ours on the other three.
- F6: §4 "differ only in" → "differ mainly in where the trade-off comes from, but also in the simulation schedule and
  the model".
- F8: "not yet adversarially reviewed" removed from §5.4, §5.1 Baselines, the family-table caption and Disclosure (6);
  replaced by "reviewed adversarially after the run …; not reviewed for fairness before it". Disclosure (6) keeps the
  not-reviewed status of the 40-comparison BtR arm.
- §5 added: PM-PBO-SD 0.29 ± 0.06 behind the true-g proxy told 𝒥; not told 𝒥, 1.78 and 2.23 behind (10/10 seeds each).

## B. Effort-vs-d (notes/57 "Revision after review" + notes/59)
- Main text: new Fig. 3 = `figures/fig_comparisons_vs_d.pdf` at `\columnwidth`, with the notes/57 R2 final caption
  (lightly condensed; all content kept). New §5.3 paragraph "Human effort against d (exploratory)": SD +15.8 ± 1.9,
  PM-PBO +4.2 ± 2.3 (median flat by schedule), PBO told 𝒥 +60 to +67 at every ε; "consistent with Cor. 3.4 … does not
  show that effort is independent of d"; exploratory, lifted only, checkpoints every 10, 20/40/60 regrets seen before
  targets fixed. "Flat"/"d-free" is never used for PM-PBO-SD.
- Appendix: new `sections/app_effort.tex` (§C.8): pre-specification disclosure (R0), definitions, the full R1 table
  (ε = 1/2/3), the corrected reading, simulations sentence, the ε = 1 and ε = 3 figures (each at 3.25 in, so text ≥ 7 pt),
  and the task-3 paragraph with −0.57 (SD) / −0.45 (PM-PBO) within-level, reported literally as exploratory proxies,
  not evidence for the floor. Task 3 appears in the appendix only.
- Table 3: SD and D_SD columns added (`@{}lcccccc@{}` after dropping BOPE for width; BOPE per problem stays in §5.2's
  range and in the appendix held-out table). Table 4: SD rows (4.37 / 0.65 / 3.72 ± 0.28; 1.54 ± 0.28 / 4.68 ± 0.16) and the R5 wording
  "Not told 𝒥, PM-PBO-SD is 0.54 ± 0.32 behind PM-PBO (6 of 10 seeds); told 𝒥, they are level".

## C. Referee top-3 #1 and SHOULD-FIX items (notes/55)
- PM-PBO-SD headlined: abstract (0.65; registered PM-PBO 0.63 alongside), intro, §4 ("which we recommend"), Tables 3–4,
  §5.3, Conclusion. Fig. 2 caption names the SD line. Fig. 1 still shows an earlier version (not regenerated).
- Trade-off stated in §4: with outcome comparisons, effort nearly flat in d on lifted problems (partly schedule) but a
  truss collapse; without them, effort grows mildly with d and truss cell means did not collapse (the 5/120 told-𝒥 runs
  worse than the cube centre remain stated in §5.6).
- New Table 2 "Where the theory applies and what the evidence shows" (4 rows: lifted told/not told, trusses not
  told/told), cited from intro, §5.6 and Conclusion.
- S1: no-hint theory sentence now "matches … in order, up to logarithmic and d-dependent factors, only in an idealised
  regime". S2: Conclusion now "added nothing at d = 50, helped slightly at d = 20 and drove the truss collapse; we
  recommend the {S,D} core". S4: "about 196 simulations per run, which PBO does not use" in §5.6. S5: composite-BO
  pointer at the caveat (Astudillo & Frazier 2019 already in references.bib, cited in §6) plus SD cell means 3.7–5.9
  below the 10-s cost of argmax g∘h (notes/50 f.7). S6: "seeds 0–9 are not pooled" in §5.6. S7: §5.2 BOPE sentence
  rewritten. S8: "+0.035" → "regret higher by 0.035 on average" (frozen − earlier; notes/30 §6).
- §5.6–5.7 merged into one §5.6 "Natural trusses" (first study + why; confirmatory design; passed; failed). The
  registered P-pass and M4 sentences are kept verbatim. Verdict-level detail remains in App. C.9–C.10.
- Space: notation table moved to the appendix overview (Table 5); hybrid anytime figure (Fig. 4) moved to App. C.4;
  small-problems, related-work, limitations, theory "in words", Fig. 1 caption condensed. No negative result dropped
  (per-problem native numbers remain in Fig. 5 and the appendix breadth table; BOPE-problem ties in App. C.9). `\topfraction` set to 0.9
  and `\textfraction` to 0.07 so the tall Fig. 3 can sit at the top of a column.
- Not mentioned anywhere: the embedding baseline (notes/58*).

## D. References (the five `\unverifiedref`s)
| Reference | Check (public pages read) | Outcome |
|---|---|---|
| Rasmussen & Williams 2006, Eq. (4.15) | Official chapter PDF gaussianprocess.org/gpml/chapters/RW4.pdf | Eq. (4.15) is the Matérn spectral density, identical to our Fact (c). Bib entry `rasmussen2006gpml` added. |
| Wendland, §10.2 | CUP table of contents (assets.cambridge.org …9780521843355_toc.pdf): §10.2 "Native spaces for positive definite kernels", p. 136; Bull (2011, arXiv 1101.3501) cites "Wendland (2005, §10.2)" for Lemma 1 | Verified. Year corrected 2004 → 2005 (as in Bull's bibliography). Entry `wendland2005`. |
| Aronszajn 1950, §1.5 | Bull (2011) PDF: "Lemma 2 (Aronszajn, 1950, §1.5)"; bibliography "Trans. Amer. Math. Soc., 68(3):337–404, 1950". AMS page refused automated fetch (403). | Attribution as stated in Bull verified; Aronszajn itself not opened. Entry `aronszajn1950`. |
| Steinwart & Christmann 2008, Thm 4.21 | Several arXiv papers citing Thm 4.21 for the RKHS of a feature map with norm = inf over preimages (search results) | Content consistent with our Fact; book not opened. "numbering unverified" removed. Entry `steinwart2008svm`. |
| Keeney & Raiffa 1976 | Cambridge Core (Ch. 3 "Tradeoffs under certainty", pp. 66–130) and a 1976 Psychometrika review (Wiley, New York, 1976) | Bibliographic data verified. Text now cites it as "see also Keeney & Raiffa, Ch. 3, on trade-offs under certainty". "Difference independence" is attributed to Dyer & Sarin (1979), which a Springer chapter (search) confirms; "we believe" and "neither reference has been opened" removed. |
Bib comments record the level of each check. `\unverifiedref` is no longer used; the macro remains defined but unused.

## Author checks
Resolved from the notes: App. overview (unverified references; draft-remark wording removed), "Open issues" (now a
6-item list drawn from the appendices' own open statements: cost-aware query choice; overlap for SE kernels;
Conjecture ND; burn-in / Kayal rate; no-hint regime; no result for PM-PBO(-SD)).

Remaining (for the user):
1. Impact Statement (template text + check) — left for the user as instructed.
2. AI Use Statement — left for the user as instructed.
3. App. C intro: prepare the anonymized supplementary archive.
4. App. B Remark on Kayal et al. Theorem 4.7 (whole remark in an author-check box): we read only arXiv v1; the claims
   about another paper's proof should be checked against the PMLR version by the author before submission.
Also for the user: the theory appendices still contain some draft-style remarks to condense (the old overview check
said so); Fig. 1 still shows an earlier method version.

## Embedding baseline integration (r7, 2026-12-01)

Source: frozen pre-registration notes/62 (sha256 82776b1a…225239c, frozen 15 s before job 62350410), notes/58a,
`results_v7_embed/DEV_LEDGER.md` (entry 12 deviations), review notes/61, analysis notes/63, adversarial review notes/64
(all of §3–§7 applied). Paper-text edits only; no runs, analyses or figures changed; nobody contacted. Public pages
read only for bibliographic checks (arXiv export API, Crossref, PMLR page). Backup of pre-r7 sources:
`<scratchpad>/r7/pre/`.

**Main text.**
- §5.4 new paragraph "Is knowing the lift subspace enough?": reference statement (condensed; verbatim in App. C.11),
  "search still covers all d variables" (notes/64 §4 clause), registered P1 sentence with "mean difference positive in
  4/5 problems" and the test named, P2 (0.60 ± 0.15, p = 0.002), P3 (5.33 → 1.25; G = 0.87 [0.80, 0.93]) with the
  registered "remainder reflects …" sentence, the notes/64 §3 fragility disclosure (RE41 +1.98 and RE61 +0.86 the only
  Holm-significant; against PM-PBO-SD only RE41; RE34/RE35 ≤ 0.22; RE42 −0.05; without RE41 +0.28, p = 0.08,
  exploratory), and the RE41 corner-of-subspace clause. Never "consistently"/"uniformly"; "4/5" always with "mean".
- Same paragraph, *Embedding methods*: learned rank-10 embedding (MAP, Gaussian projection prior) worse than ARD-PBO by
  4.69 (p = 0.001), "a documented fitting failure (it failed its development check), not a tuned embedding baseline";
  HeSBO floor in the notes/64 §6 single-subspace wording (50/50 cell-seeds, median floor 5.81; "PBO confined to one such
  subspace cannot match ours, whatever its model"); REMBO/ALEBO/BAxUS stated untested, with citations.
- Table 2 row "Lifted, told 𝒥": "oracle PBO given W: 1.25". Intro bullet: "(1.25 if it is also given the true lift,
  an oracle)". Limitations (3): "no preference-only baseline with an embedding kernel was run" replaced by "PBO given the
  true lift matrix is 0.62 behind PM-PBO (mostly on two problems); embedded search is untested beyond one HeSBO
  subspace". Abstract unchanged (225 words; no natural short clause without exceeding the limit).
- No row added to Table 4 (a row was tried; removed for space, as allowed). The learned arm appears only as an appendix
  row (notes/62 §5).
- Space recovered (no negative dropped; every cut item remains in the appendix or elsewhere in the main text):
  Table 4 "value of simulator" rows → numbers with SEs in the §5.4 text; Fig. 3 caption condensed (BtR/proxy
  70 %/60 % remains in App. C.8 "35 of 50"; panel (c) shows it); human-effort paragraph condensed (all numbers and the
  disclosure kept); hybrid predictions → "two of four refuted (guessed hybrid, BtR; Table 8)"; duplicate "reviewed
  adversarially after the run" removed (stated in §5.1 Baselines); "smallest +1.55/+1.49" removed; "the hint is the most
  valuable single question we measured" removed; "effective directions" clause in §5.3 removed (in Limitations and
  Fig. 3 caption); baseline-construction paragraph condensed (details in App. C.5–C.6); confirmatory-study preamble
  shortened (primary/secondary definitions in App. C.10; "first seen post hoc" kept in the registered sentence);
  truss scope sentence, §4 trade-off sentence, BOPE d = 50 sentence (→ Table 10), conclusion and related work
  (LILO merged; Theiner 2025 merged) tightened; native-d paragraph drops "(no continuous search or outcome stage)".

**Appendix.** New `sections/app_embed.tex` = App. C.11 "Embedding references for preference-only BO (fourth
pre-registered study)": question; arms (oracle told/not told 𝒥, learned embedding with N(0, 24/(10d)) prior, Garnett
et al.); reference statement and information asymmetry verbatim (W for A); registration (full SHA-256, 15 s, frozen
hash b71bd8bc, independent recomputation); development and the three protocol deviations (three changes in round 2
where one was allowed; post-hoc not-told oracle seen before freezing; 83 vs 88 runs); Table 19 = every registered
criterion with PASS/FAIL (incl. the learned-embedding dev sanity check FAIL); concentration paragraph (leave-one-out,
median, 34/50, S3 slope); Table 20 = per-cell oracle/learned regrets in all 17 lifted cells with D₁ (Holm p), G and
HeSBO floor per problem; RE41 explanation (notes/64 §4); S2 not-told results (the unequal-information comparison
oracleA_knownS − sim_design_composite_v3 is not reported, notes/64 §7) and the exploratory value of 𝒥 given W; learned
embedding paragraph with the corrected share chance level d0/d = 0.06–0.14 (median ratio 0.83) and the footnote on the
pre-registered 0.2; fit-status counts; HeSBO floor method, heavier-search recheck, d_e = 5/20 sensitivity and the
single-subspace scope; scope qualifier and SAAS argument; compute. Disclosure (5) of App. C.3 and the Compute section
updated.

**References.** Added wang2016rembo (Crossref), nayebi2019hesbo (PMLR page), papenmeier2022baxus and hvarfner2024vanilla
(arXiv journal-ref), letham2020alebo and garnett2014embeddings (arXiv only; venue not verified, so cited as arXiv
preprints — author may upgrade to NeurIPS 2020 / UAI 2014 after checking).

**Build.** NERSC TeX Live 2024, `latexmk -pdf` → `paper/icml/build_r3.log`. 73 pages. No undefined references or
citations; one pre-existing overfull box (1.4 pt). Main text ends on p. 8 (Conclusion's last line); p. 9 starts with the
Impact Statement. Pages 1–9 rendered with PyMuPDF to `<scratchpad>/r7/p01–p09.png` (appendix C.11 pages 69–72 as
`app69–72.png`) and checked by eye; figures unchanged.
