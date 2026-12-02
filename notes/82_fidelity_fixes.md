# 82 — Fidelity fixes applied from notes/81 (2026-12-01)

Backup before edits: paper_work/paper_backups/icml_before_fidelity_20261201/ (main.tex, sections/).
Build: TeX Live 2024 latexmk -pdf -outdir=build_final; 0 undefined refs/cites, 0 overfull boxes (one pre-existing
hyperref "empty anchor" warning, line 106 \printAffiliationsAndNotice). 28 pages; main text ends p. 8 right column
(y=478 of 717). Renders p1–9 in paper_work/renders_final/. Abstract 225 words.

| # | Verdict | Fix applied (file) |
|---|---|---|
| 1 | OK + caption | Table 2 caption adds "Truss values are means over the six confirmatory cells and 20 seeds, with BtR and PBO from the fifth and third studies (descriptive)." (05) |
| 2 | OK | none |
| 3 | optional | Limitations: "about 150 at d=50 and 290 at d=120" (07) |
| 4–6 | OK | none |
| 7 | ERROR | Abstract: "With them, it was not reliably better than preference-only BO with them." (main.tex) |
| 8 | ERROR | §5.5: "…but not at 20, where its advantages over the matched and the earlier PBO variant are +0.34±0.49 and −0.01±0.43"; "At 20 comparisons, PM-PBO-SD had lower regret than the hybrid by 7.27 and than BtR, which had not yet made a design comparison, by 8.19±3.84." (05) |
| 9 | OVERCLAIM | §5.5: "The pattern was first seen post hoc on seeds 0–9 of the same trusses." (05) |
| 10 | ERROR | §5.5: "In a further study, registered when the results of PM-PBO-SD on these cells were known, …" — App. C.7 disclosure (i) "(stated in the main text)" is now true (05) |
| 11 | ERROR | App. C.6: restored verbatim MAP-failure disclosure, mechanism clause (median share 0.10 vs chance d0/d=0.06–0.14; registered 0.2; ≤0.4 condition holds either way), and Scope paragraph (REMBO/HeSBO/ALEBO/BAxUS, fully Bayesian, nonlinear, other problems; SAAS not run) (app_embed) |
| 12 | OVERCLAIM | §5.4: "…one-sided p=0.002, mostly on two problems. This oracle is a reference and not a competing method, because it is given W at no cost, while PM-PBO runs about 150 simulations. The gap reflects what the simulations give beyond the subspace, such as h0 and a model of g, together with every other difference between the methods (App. C.6)." (05) |
| 13 | OK + nit | "Among simple simulator baselines, PM-PBO-SD has lower regret" → "had lower regret" within the #10 sentence (05) |
| 14 | OVERCLAIM | Abstract, intro bullet 4, conclusion: "On both high-dimensional problem families (we tested), the best instance … has/had lower regret than both prior extremes / existing approaches." Table 2: title "…lowest regret in three of the four high-dimensional settings"; new row "Trusses, J known & × & none & SD 7.89 vs 5.86" (main, 01, 05, 07) |
| 15 | OVERCLAIM | Abstract: "Which schedule was best differed between settings." §5.5: "On the trusses without them, the two-phase schedule was strongest, while PM-PBO-SD still outperformed preference-only BO. On the lifted problems without them, the proxy hybrids had the lowest regret, and BtR was not run there." Conclusion: "Without them, on problems like the trusses, we recommend a two-phase schedule…" (main, 05, 07) |
| 16 | OK | none |
| 17 | OVERCLAIM | Abstract now quotes the pre-registered PM-PBO value: "In a pre-registered test given the relevant variables, our joint method reaches a regret of 0.63 noise scales … against 5.33" (0.65 post hoc value removed from abstract) (main) |
| 18 | OVERCLAIM | §5.1: "pre-registered every test reported below, except those marked post hoc, before running it…"; §5.4 "0.80±0.16 (post hoc)"; Table 3 caption "Proxy arms given the relevant variables are post hoc" (05) |
| 19 | OVERCLAIM | §5.5 "which may make ĥ harder to learn"; "…about 10 times larger than on the lifted problems, a contrast between problem families that we have not shown to be the cause, and the guarantee…"; intro causal clause "where the outcome model was accurate" removed; Limitations clause "where the outcome model was less accurate" removed (01, 05, 07) |
| 20 | OVERCLAIM | §5.3: "rises by 16±2 for PM-PBO-SD at target 2, 13 to 26 across the targets 1, 2 and 3, and by 60 to 67 for PBO at each target." (05) |
| 21 | OK | none |
| 22 | OVERCLAIM | §5.5: "Given the relevant variables, the result does not carry over to the trusses. In the first truss study, PM-PBO given them had higher regret than PBO given them in all 10 seeds (D=−43.0±16.1), mostly from a collapse on the 72-bar truss. In the confirmatory study, PM-PBO-SD given them was not reliably better (Holm p=0.088). The result for known relevant variables is therefore not supported on the trusses." (−0.35±0.84 without TRUSS72 stays in App. C.4.) (05) |
| 23 | OK | none |
| 24 | OVERCLAIM | Limitations: "\Cref{app:exp-protocol} lists further limitations" replaced by "The truss results cover three trusses, one load case and one registered g with a synthetic a. At 10 to 20 comparisons other methods can have lower regret, and we tested embedded search only in a single HeSBO subspace." (07) |
| 25 | ERROR | app_truss_simb: "Fourth pre-registered study" → "Fifth"; "(third and fourth studies)" → "(third and fifth studies)" |
| 26 | ERROR | app_truss_conf: "The effects are about 65–75%" |
| 27 | OK | none (login-node qualifier not restored) |

Numbers added to the main text (all from notes/81 or appendix tables, none changed): 0.63/5.33 (abstract), +0.34±0.49,
−0.01±0.43, 7.27, 8.19±3.84, D=−43.0±16.1, Holm p=0.088, 7.89/5.86 (Table 2), 290, 13–26, ~150 simulations.

Style metrics, main text (78_measure.py), before → after: words 4548 → 4748; colons/1k 0.0 → 0.0; semicolons/1k
0.2 → 0.2; asides/1k 0.2 → 0.4; em-dashes 0; we/1k 13.9 → 13.7; xref/1k 9.2 → 9.3 (above the 8 target before and
after); median sentence 18.5; >35 words 4% → 6%. Banned-phrase grep (§5): no hits except the two quoted engineer
questions in §2 (pre-existing, quoted speech). "a reference and not a competing method" is the registered mandatory
wording (notes/62), kept.
