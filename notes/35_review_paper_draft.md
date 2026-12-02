# 35 — Referee and editor review of the ICML 2027 first draft (2026-11-30)

Reviewer: hostile but fair referee plus editor. I read `paper/icml/main.tex`, every file in `sections/`, `references.bib`,
the figure README, scripts' CSVs and PNGs, and the compiled `main.pdf` (text extracted with ghostscript `txtwrite`). I
checked claims against notes 01, 06, 18, 19, 21, 24, 26–32 and the raw logs. I recomputed a few things myself from the
logs (read-only, no method runs): the told-S proxy arms' g∘h/a split (K7), the search setting of the K6 and K5 arms, and
the partial K6b results. Scratch script: `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/rv35/k6b.py`.

Regret is in noise scales (written "ns" below). "Main text" means pages 1–8 of the PDF. Table numbers are as compiled:
Table 1 = notation, Table 2 = learner classes, Table 3 = held-out at d = 50. The Kayal-style prior-work table
(`figures/table1_prior_work.tex`) is **not included** in the draft.

## 0. Verdict in brief

- **Numbers.** Almost every number in the abstract, intro, Table 3, the figure captions and §5 traces to notes/30, notes/31,
  `tools/decomposition_check.out` or the CSVs, and agrees to rounding. I found no arithmetic error in the tables.
- **Wrong attribution in the main mechanism claim.** The 0.8 ns step, "learning the trade-off jointly" in the abstract and intro and
  "joint learning of the trade-off and continuous search" in §5.4, is wrong in a checkable way. The K6 arm
  (BOPE-then-refine told S) already uses the same continuous v3 search (`baseline_settings.search = 'v3'` in every K6
  log). So continuous search is not part of the BtR → ours step; it entered at step (ii). The step bundles three things:
    - how g is modelled and learned (a GP over outcomes, updated by every comparison, against a BOPE ĝ frozen after 20 outcome comparisons and used as a scaled proxy mean);
    - where simulations are placed (paced, at plausible optima, against all 152 before the first design comparison);
    - the model form.

  notes/31 §4-A also lists "continuous search" here, so the error is inherited. The partial K6b logs (40 outcome
  comparisons before freezing; 49 of 50 d = 50 runs present, unreviewed) give BtR-40 ≈ 1.26 pooled. That shrinks the gap
  to ours from 0.82 to ≈ 0.64 (ours better in 8 of 9 complete seeds). So freezing after 20 explains part, not all, of
  the 0.8.
- **Overclaims.** The intro and abstract overclaim in five places:
    - "learning the trade-off jointly";
    - "given the same information" (PBO gets no simulator);
    - "only an oracle … does better" (a guessed-trade-off hybrid beats ours on three of five problems);
    - "on par with well-matched preference-only BO" (that is the earlier version; the frozen version trails by 0.11, p = 0.058);
    - "the number of comparisons grows with d" (the theorem proves an exponent, and its own remark disclaims growth at fixed ε).

  §5.4 also contains one plainly wrong sentence: "No other single change we measured is worth as much" as the 3.2 ns hint.
  Adding the simulator in the told-S setting is worth 4.70.
- **Honesty elsewhere is good.** The §5 body handles most known issues honestly:
    - the switch of the primary test;
    - the original test passing (+2.08);
    - flatness labelled not pre-registered;
    - the problem-level interval of ± 1.43;
    - "BOPE ≈ 10 is by construction";
    - the oracle proxy beating ours;
    - the 1.2–1.7 loss without S;
    - the costs.

  The problem is that the abstract and intro do not inherit these qualifications.
- **Missing disclosures.** These are required by notes/28 §7-B and notes/31 and are absent from the draft:
    - other workstreams' runs on held-out problems before the run;
    - the dropped plain-v3 ablations;
    - the unsnapshotted round-2 code;
    - the K-a/K-b/K-c prediction outcomes (present only as a LaTeX comment);
    - no embedding-kernel or additive preference-only arm, although the lift is exactly a linear embedding;
    - the bump is identical across problems.
- **Clarity.** The argument builds well up to §5.3. It then loses the reader in the decomposition route and in the version
  mixing of §5.5. Notation collides: S (simulation query) and 𝒮 (index set); A (lift matrix) and A (amplification);
  β (theory) and β (algorithm width); s (noise scale) and s (seconds). The main contribution is ambiguous: is it the theory,
  the method, or "ask for 𝒮"? The data say the information structure (simulator + design comparisons + 𝒮) carries
  3.9 of 4.7 ns, and the method adds 0.8.
- **Format.** The main text ends exactly at the bottom of page 8, so every fix must be paid for with cuts.
    - The AI statement must be titled **"AI Use Statement"** (the 2027 kit, `style_src/kit2027/example_paper.tex:599`), not
      "AI Disclosure Statement", and must be written by the author. It is still a placeholder.
    - There are no identifying paths in the PDF text or figure metadata, and the PDF Author field is "Anonymous Authors".
    - The appendix is full of provenance (`notes/…`, script names, "the referee check", red `[unverified reference]`
      and `[pending]` markers on pp. 7, 9, 11–55).

## 1. Claim-check table

Verdicts: S = supported, O = overstated, U = unsupported/untraced, W = wrong number or wrong attribution.

### 1a. Abstract

| # | Claim | Evidence | Verdict | Fix |
| --- | --- | --- | --- | --- |
| A1 | "Without comparisons of whole designs, every method has a regret floor" | Thm A.15: a worst-case floor Δ_a(h,g)/2 over a ±a* pair; zero when g∘h has a sharp peak (Cor A.16(f)) | O (mild) | "… has a regret floor in the worst case over the unmeasured part" |
| A2 | "without a simulator, the number of comparisons needed grows with d" | Thm A.30(ii) proves the exponent ε^-(2+d/ν) as ε→0. Rem A.33: "we make no claim that the right side … increases with d at a fixed ε"; void at realistic accuracies | O | "the exponent of 1/ε in the number of comparisons grows with d" |
| A3 | "the number of human comparisons in our guarantee does not depend on d" | Cor B.10 (C1) + Cor B.9 (net) for PM-MR, after burn-in, under A7 | S, but incomplete | Add "for an analysed round-batched algorithm" |
| A4 | "pre-registered test on five held-out engineering problems lifted to d = 50" | notes/26 §9, 29, 30 | O by omission | Say the primary was revised before the run to the told-𝒮 pair. Say the unmeasured part is synthetic. Explain "lifted" (or say "embedded in 50 variables") |
| A5 | "0.63 … against 5.33 for preference-only optimization given the same information" | notes/30 §2; Table 3 | **W** (wording) | PBO gets no simulator. Write "preference-only BO told the same variables", and add "and about 150 simulations" next to 0.63 (notes/31 §7, req. 4) |
| A6 | "better in all 50 problem–seed pairs" | notes/31 §0 | S | — |
| A7 | "Of the 4.7-unit gain, about 2.7 comes from the simulator, roughly 1.1 from knowing the relevant variables, and 0.8 from learning the trade-off jointly" | decomposition_check.out: 2.738 / 1.140 / 0.822 | Numbers S; **attribution W/O** | See §1d. The split is route-dependent. The "simulator" step also removes 𝒮, changes the search and adds a guessed proxy. The 0.8 is not "learning the trade-off jointly". Replace with: the 2 × 2 interaction (𝒮 worth 0.59 without a simulator, 3.20 with one); "a plain two-phase pipeline told 𝒮 recovers 3.9 of 4.7"; "the rest of our method adds 0.8". Also replace "unit" with "noise scales" |
| A8 | (missing) | notes/31 §10(iii) | — | Add one clause: "without the variable hint, simpler proxy-based hybrids beat our method" |

### 1b. Introduction

| # | Claim | Evidence | Verdict | Fix |
| --- | --- | --- | --- | --- |
| I1 | "the number of comparisons it needs grows with d (Thm 3.2)" (l.39–40) | as A2 | O | "the exponent … grows with d" |
| I2 | Contribution 2 (round-batched algorithm, joint model, 𝒮 known, d paid in simulations) | App B | S | Good. Add "asymptotic; vacuous at our budgets" |
| I3 | Contribution 3: 0.63 vs 5.33, +4.70, 50/50, gap widens with d | notes/30 T1, T2 | S | Add "≈150 simulations vs none" and "unmeasured part synthetic" |
| I4 | Contribution 4: "about 2.7 … simulator, roughly 1.1 … variables, 0.8 from learning the trade-off jointly" | as A7 | **W/O** | As A7 |
| I5 | "Simpler hybrids excel when their assumed trade-off is right and fail when it is wrong" | Table 9. The guessed linear proxy (wrong for Chebyshev/target g) is the best arm on RE34/RE35/RE61 (0.11/0.22/0.40) and fails on RE41/RE42. The failure is in g∘h (my recomputation: 14.28 + 0.12; 4.02 + 0.10) because a residual on x_𝒮 cannot correct the proxy elsewhere | O / mis-stated | "A hybrid with a guessed linear trade-off is best on three problems and fails badly on two (14.4, 4.1 ns), because a residual on x_𝒮 cannot correct a wrong proxy in the other 47 variables" |
| I6 | "ours never fails badly, and only an oracle given the true trade-off does better" | False per problem: the guessed proxy beats ours on RE34, RE35, RE61. True only pooled. "Never fails badly" holds only told 𝒮, at d = 50, on these 5 problems; without 𝒮 ours loses to both proxies by 1.24/1.69 | **O** | "pooled over the five problems only the oracle-trade-off hybrid is better (0.36 vs 0.63); per problem, the guessed-trade-off hybrid is better on three. Without 𝒮 both proxy hybrids beat ours by 1.2–1.7" |
| I7 | "A one-sentence hint … is worth 3.2 noise scales" | ours_v3 − ours_knownS 3.20 ± 0.15, 10/10 | S as a number; O as framing | Add "on tasks where 𝒮 is exactly right by construction" (Limitation 5) |
| I8 | "On small problems the method is on par with a well-matched preference-only baseline" | Equivalence ±0.25 (TOST, not pre-registered) is for the **earlier version** (notes/24 §3). The frozen version trails PBO told 𝒮 by 0.11 (13/20, p = 0.058; notes/31 §9). The pre-registered superiority test failed | **O** | "At native d an earlier version is equivalent to matched PBO within ±0.25 (post hoc); the frozen method trails it by 0.11 (p = 0.058)" |
| I9 | "commonly used preference-only baselines are under-built" | PBO-EUBO −0.51 at 100 (notes/24 S3), but ahead at 10–20. BOPE's restricted TS PBO did **not** plateau (notes/24 E) | O (mild) | "BoTorch's PBO-EUBO stalls late (but leads early)". Drop "commonly used" |
| I10 | "Outcome comparisons … add about 0.02" | notes/31 §8 | S | — |

### 1c. Theory block (§3, Table 2)

| # | Claim | Evidence | Verdict | Fix |
| --- | --- | --- | --- | --- |
| T1 | Thm 3.1 statement, "tight within factor 2" | Thm A.15, Cor A.16(g) | S | — |
| T2 | Thm 3.2 statement, δ ≤ 1/4, Ω(ε^-(2+d/ν)), "says nothing at the accuracies of any experiment" | Thm A.30(ii), Rem A.33 | S | Good "In words" |
| T3 | Thm 3.3 informal: writes U^⋆ | Formal Thm B.5 bounds U^⋆_c (the optimum over the candidate set) | O (minor) | Write U^⋆_c, or add "+η" via the net corollary |
| T4 | Cor 3.4: human effort Õ((γ_y+γ_a)min{γ_y+γ_a, m+d_a}/ε²), "does not depend on d" | Cor B.10 + B.9 (log\|X_c\| = O((m+d_cov) log 1/ε)) | S | Add the regime restriction (Matérn ν > max{m, d_a}; "Where each theorem is non-vacuous") |
| T5 | N_S = Õ(mGd²ε⁻²) linear; Õ(mGε⁻²) SE hiding log^{2(d+1)} | Cor B.12 | S | — |
| T6 | "With our constants the bound is vacuous at 100–200 comparisons" | Prop B.6 discussion: 4-D linear toy, no-burn-in bound 3–40 logits > utility range | S | Say "on a toy problem the bound exceeds the utility range" |
| T7 | Prop 3.5: Ω for any three-query learner; PM-MR Õ(ε^-(2+d_a/ν_a)) design comparisons for ν_y > m, ν_a > d_a | Prop A.36(a), Cor B.17. App A says of the latter: "its proof was checked by a separate referee; this appendix does not rely on it" | S, with a caveat | Fine. The appendix's arm's-length wording about its own corollary reads oddly; condense |
| T8 | "Our pointwise confidence lemma plays the role of Theorem 4.7 of Kayal et al." | Rem B.18: claims two proof gaps and a numerical violation at λ ≤ 0.01, based on the arXiv v1 only | S as written, but a risk | Table 2 cites Kayal's Õ(ε^-(2+d/ν)) upper bound as established, while the appendix says the rate without a burn-in condition is "open". Make them consistent (e.g. "as stated by Kayal et al."), and recheck the camera-ready before claiming any gap |
| T9 | Table 2 title "Only the combination … is consistent with human effort free of d" | The {S,O} row also says "Depends on d? no". "Consistent" is meant statistically | O (wording) | "Only learners with a simulator and design comparisons have vanishing regret with human effort free of d" |
| T10 | "The d-dependence is paid in simulations" vs the experiments | Experiments use a fixed schedule 2(d+1)+50 = 152 at d = 50, with 102 initial Sobol points, not set by the theory | S, but not linked | One sentence in §5.3 Costs: "this is where the theory's d-dependence lands" |

### 1d. Experiments (§5), Table 3, figures

| # | Location | Claim | Evidence | Verdict | Fix |
| --- | --- | --- | --- | --- | --- |
| E1 | §5.1 | "Most tasks (21 of 24 …) use a synthetic … bump on 𝒮 = {1,2,3}" | notes/18 l.178 | S | Add "**the same bump, with a fixed centre, on every problem**" (notes/18 l.178). It is why the five problems are "closer to one task family" |
| E2 | §5.1 | "each row of A averages a disjoint group" | Weights U(0.5,1.5) normalized | S (loose) | "weighted average" |
| E3 | §5.1 | "Each baseline was reviewed for fairness by an agent that did not build it" | K7 told-𝒮 proxies: not adversarially reviewed (stated later in §5.4) | O | "Each baseline except the told-𝒮 proxy arms (§5.4) …" |
| E4 | §5.1 Protocol | "primary test … written down before the single held-out run" | True, but it was revised once before the run | O by omission | "(revised once before the run, §5.3)" |
| E5 | §5.2 | BOPE −10.26 [8.26, 12.27], 8/8, p = 0.0078, 24/24 ≥ 2 SE, 479/480; "set by construction; matched PBO beats BOPE by the same amount" | notes/24 l.9, 36 | S | Good. This item is handled honestly |
| E6 | §5.2 | "At d = 50, BOPE's regret is 9.8 to 36.7" | Table 8 | S | Add "above the nominal 10 because the cheapest near-maximizer of g∘h differs (App C.1)" |
| E7 | §5.2 | PBO+𝒮 0.11–0.51 native, 3.40–6.89 at d = 50; slopes 1.15–3.09 | notes/30 §5 | S | — |
| E8 | Table 3 | all cells, pooled, D, "5–18 times" | data_fig2.csv; notes/30 | S | Add a column or footnote with "PBO + 𝒮 − BtR + 𝒮 = 3.88" or a BtR column (notes/31 req. 8) |
| E9 | §5.3 | +4.70 ± 0.15, p = 0.001 (floor), 50/50, min +1.55, 4.70 ± 1.43 problem-level, best preference-only arm | notes/31 §0, §6 | S | Good |
| E10 | §5.3 | slope +2.13 ± 0.06 | notes/30 | S | — |
| E11 | §5.3 | flat on 4/5, ≤ 0.18, RE42 0.17 → 1.38, criterion post hoc, ablation equally flat, separable | notes/30 §5; notes/31 §5 | S | Add notes/31 §4-A: BtR is **not** flat on 3/5, so flatness is partly method-specific |
| E12 | §5.3 | Original primary passes: 3.83 vs 5.91, +2.08 ± 0.19 | notes/31 §1.2 | S | Put "but in this setting both proxy hybrids beat ours by 1.2–1.7" in the same paragraph (notes/31 req. 2) |
| E13 | §5.3 Costs | 150 sims, 15 O, 85 D, 549 s, PBO 62 s; 6–8 behind at 20 on RE61; leads from 20 pooled | notes/31 §7, §9 | S | "549 s" collides with s = noise scale. Write "9 min" |
| E14 | §5.4 (i) | "A simulator … no 𝒮 … 5.33 → 2.59 (+2.74 ± 0.13)" | decomposition_check | Number S; **framing O** | The start arm is told 𝒮 and the end arm is not, so this step also *removes* 𝒮 (worth 0.59 to PBO). It also adds a guessed proxy and uses the older pool search (the K5 logs have no `search` key). Say so, or use the factorial |
| E15 | §5.4 (ii) | "Knowing 𝒮 … 2.59 → 1.45 (+1.14 ± 0.21) … also replaces the guessed trade-off by a learned one" | decomposition_check | Number S; framing O | It also switches pool search → continuous v3 search and adds 20 outcome comparisons. "Telling the guessed-proxy method 𝒮 does not help it on average" understates: it **hurts** by 1.26 pooled (2.59 → 3.85), and helps a lot on 3/5 |
| E16 | §5.4 (iii) | "Our method's own machinery, joint learning of the trade-off and continuous search … +0.82 ± 0.19; 9/10; significant on three of five problems" | notes/31 §4-A; K6 logs show `search: 'v3'` | **W** (attribution) and O (significance) | Remove "continuous search". List the actual differences (g model and freezing, simulation placement, model form). The p-values 0.027, 0.027, 0.002 are two-sided and unadjusted; after Holm over five only RE42 survives. Say "unadjusted" |
| E17 | §5.4 | "best of 152 random simulations … 5.61" | notes/31 §3 | S | — |
| E18 | §5.4 | "Inside our method, 𝒮 is worth 3.20 ± 0.15 (10/10)" | decomposition_check | S | — |
| E19 | §5.4 | "**No other single change we measured is worth as much**" | Adding the simulator told 𝒮: 4.70; PBO+𝒮 → BtR+𝒮: 3.88; both > 3.20 | **W** | Delete, or "𝒮 is worth more inside our method (3.2) than the simulator is without 𝒮 (2.1)" |
| E20 | §5.4 heading / Conclusion | "The highest-value question"; "The most valuable question to ask the engineer is which variables …" | Tasks built so that 𝒮 is exact, small and separable; misspecified 𝒮 untested; learning 𝒮 failed | O | Scope it: "on our tasks, …" |
| E21 | §5.4 family | Guessed proxy 0.11/0.22/0.40 vs 0.61/0.41/0.44; fails RE41 14.4, RE42 4.12; pooled 3.85; BtR 1.36/1.22/3.37; true proxy better by 0.19–0.40, pooled 0.36 vs 0.63, paired 0.27 ± 0.07; not-told-𝒮 2.59/2.14 vs 3.83, by 1.24/1.69, 10/10 | Table 9; decomposition_check; notes/31 | S | Add the mechanism of the RE41 failure (g∘h 14.28, a 0.12). Add the pre-registered K7 predictions (K-a held; K-b, K-c refuted 2/5), which are now only in the LaTeX comment at `05_experiments.tex:195` |
| E22 | §5.4 family | "the measured part of its regret is already set at that point" | Not shown. BtR regret at 20 comparisons is 19.3 pooled and falls to 1.45 | U | "its trade-off is fixed at that point" |
| E23 | §5.4 | "Whether 40 outcome comparisons close this gap is [pending K6b]" | K6b partial (unreviewed; 49/50 d = 50 logs): BtR-40 pooled ≈ 1.26; gap to ours ≈ 0.64 ± 0.16, 8/9 seeds; per problem RE34 1.20, RE35 0.66, RE41 1.03, RE42 2.73, RE61 0.59 | pending | Fill when complete and reviewed. Provisionally: 40 questions close about a fifth of the gap |
| E24 | §5.4 O-comparisons | 0.02 ± 0.08; breadth 0.10 [−0.01, 0.20], 1/8; first experiments 1 of 54 at ratios up to 8 | notes/31 §8; notes/24 l.84; notes/19 l.12 | S | — |
| E25 | §5.5 | Frozen vs earlier: +0.035, 1/20; vs PBO+𝒮 0.11, 13/20, p = 0.058 | notes/31 §9 | S | — |
| E26 | §5.5 | "equivalent within ±0.25 (TOST) and within ±0.13 at 100" | notes/24 §3 | S as numbers; O as meaning | Main text must say "not pre-registered; the pre-registered superiority test failed". Also say that from 60 comparisons on the comparison carries no information (notes/24 l.143), so "±0.13 at 100" is in a saturated regime; at 20 comparisons only ±0.89 |
| E27 | §5.5 | "The extra machinery costs nothing on average" | Contradicts the frozen version's −0.11 two sentences earlier. notes/31 §9: "at native d the simulator and the outcome duels cost a little" | **O** | "costs little (0.11 against PBO + 𝒮)" |
| E28 | §5.5 | RE61 0.55 ± 0.08, RE33 0.45 ± 0.06, others +0.14–0.20 | Table 7 | S | — |
| E29 | §5.5 | PBO-EUBO −0.51 8/8, matched PBO −0.56 8/8, EUBO ahead at 10–20 | notes/24 l.74, 79 | S | — |
| E30 | §5.5 | "Workflows that pick from a frozen set lose only because the set misses the optimum; with refinement they reach our final regret" | notes/27 R1 (0.08–0.16 of floor), R2.5 | S | BtR is behind on AUC by 1.34. That sentence is in the appendix only; fine |
| E31 | Fig 1 | Caption | README; diamond regret 10.00 | S | The dots are one run of the **earlier** method (ours_v2, 33 sims, 2 O). Say so in the caption |
| E32 | Fig 2 | Title "regret stays low as d grows" | RE42 rises 8×; post hoc | O (mild) | "Without the simulator, regret rises with d; with it and 𝒮, regret stays below 1.4 ns up to d = 50" |
| E33 | Fig 3 | Bar labels "+ simulator (proxy+residual)", "+ our machinery (joint model, search)", −0.80 ± 0.33 (2 SE) | The text gives +0.82 ± 0.19 (1 SE, incl. the O step) | **W** (label "search") and inconsistent | Fix the label, and use one SE convention and one sign convention in figure and text. Better: replace the waterfall with the 2 × 2 + BtR (§2, rewrite 4) |
| E34 | Fig 4 | Title "Two-phase hybrids stall once their trade-off is fixed; ours keeps improving" | The oracle two-phase hybrid is best. The guessed proxy is best on RE34/RE35. Ours is flat from 60 on RE34 | O | "Hybrids with a fixed trade-off stop improving at the level their trade-off allows; ours keeps improving pooled" |
| E35 | App C.3 | Round 1 and round 2 failed at d = 50 with +0.52 ± 1.46 | notes/26 §4 (one number covering both rounds, 5 seeds) | S (loose) | — |
| E36 | App C.4 | AUC −0.05 [−0.30, 0.20], p = 0.95; power 80% ≈ 0.37; λ sweep −0.7, −3.2, −9.9, −24.4 / −0.7, −3.2, −8.1, −20.2, Holm 0.027 | notes/24 | S | Add the 95% prediction interval for a new problem, ±0.74 (notes/24 l.58) |
| E37 | App C.5 | BtR ties at 100, AUC −1.34; proxy ahead at 20 (1.59, 8/8; 1.00, 6/8); 64% vs 89–90% | notes/27 R2.5; notes/24 l.78 | S | — |
| E38 | App C.6 | "the BOPE paper reports that it makes little progress after the second stage" | notes/18 l.232 says only "reports PBO baselines far behind". It also omits that BOPE's PBO can use EUBO over the finite set | **U** | Verify against Lin et al. §5.2 and quote, or paraphrase as "reports PBO far behind" |
| E39 | App C.6 | λ = 0: BOPE ahead by 0.6–1.0 AUC, level at 100 | notes/24 l.216 | S | — |
| E40 | App C.8 | "3,870 runs plus 230 (BtR)" | Omits K7 (460) and K6b (230) | O (minor) | Update |
| E41 | App C.1 | "Of 56 candidates" | Not found in the notes I read | U | Trace (notes/18 screening output) |
| E42 | App C.8 | "baseline rounds about 11,000 runs" | Not traced | U | Trace |

### 1e. Required items checked explicitly

| Item | Handled in text? |
| --- | --- |
| 0.8 "learning the trade-off jointly" | **No.** Abstract and intro misattribute. §5.4 says "own machinery … joint learning and continuous search", and the search part is wrong (E16). |
| K7 plain statement; oracle label; no "ours beats all hybrids" | Mostly yes in §5.4, Fig 2/4 captions and Table 9 ("We do not claim that our method beats every hybrid"). **But** the intro says "only an oracle … does better" (I6). The mechanism of the RE41/RE42 failure is not given. "Not yet adversarially reviewed" is disclosed. |
| Without hint, ours loses to proxies by 1.2–1.7, in main text | Yes (§5.4, Limitation 5). Not in abstract or intro; not next to the +2.08 paragraph. |
| "On par" on small problems | Body: accurate (§5.5 states v2 vs frozen and 0.11, p = 0.058), but says "costs nothing" (E27). Intro: overstated (I8). TOST "not pre-registered" only in the appendix. |
| Switch of primary; flatness not pre-registered; original +2.08 | All three are stated in §5.3 and App C.3. The selection framing ("second of two variants, given more information") is in the appendix only; the main text says "a recorded selection". Acceptable. |
| Theorem covers PM-MR; vacuous; lower bound void at practical ε; d paid in ≈150 sims | All stated (§3, §4 "Relation", Limitation 6, §5.3 Costs). The abstract lacks "analysed algorithm" and "asymptotic". |
| BOPE ≈ 10 by construction | Yes (§5.2). Good. |
| Synthetic bump; lifting; separability; RE35 | Synthetic: yes. Lifting: yes. Separability: yes (§5.3, Limitation 3). Identical bump across problems: **no**. RE35: appendix only, which is fine since no main-text number depends on it. Embedding-kernel PBO not tried (notes/31 §3, notes/28 §8): **missing**. |
| Citations | All bib entries match notes/01/06 verification comments. BOAP, Theiner, Cercola, Dubey and LILO are described correctly (notes/06 C1/C2, notes/32 §1.1, §2.1). González et al. 2017 appeared at ICML 2017 (PMLR 70); citing it as arXiv only is weak. Missing citations recommended by notes/06 §5: Shao et al. (arXiv 2302.03805), Theiner et al. ECC 2025 (2503.15407), Ungredda & Branke. The named Theiner/BOAP implementations (notes/32) exist and are not mentioned; a reviewer who knows them will ask. The appendix still carries `[unverified reference]` for Keeney & Raiffa, Steinwart & Christmann, Wendland, Aronszajn, Rasmussen & Williams. |
| Anonymity | PDF and figure metadata are clean. No author names or paths in the PDF text. The appendix has `notes/NN`, `tools/*.py`, `code/review_checks_theory/kayal_cex.py`, `r09_*.py`, "the referee check", and "agent". These are not identifying, but they must go (anonymized supplement). |
| ICML format | Main text is 8 pages (ends p.8, Impact Statement starts p.9). The AI statement placeholder is present, but the **heading must be "AI Use Statement"** per kit2027, and the text is a red author-check. The Impact Statement is still a red author-check. Pending markers are on p.7 (K6b, K7 review), pp. 54–55, and in compute. |

## 2. Clarity review

### How it reads in one sitting

1. **pp. 1–2 (situation → extremes → information).** Strong. The crash-structure example, eq. (1) and Fig 1 make the
   setting concrete in half a page. Two problems:
    - Contribution bullets 3–4 are dense with numbers whose meaning the reader cannot yet parse: "noise scales",
      "lifted", "BOCoDe", "told the same variables", "one route through simpler methods".
    - The main contribution is unclear. Bullet 2 sells a theorem for an algorithm that is not run. Bullet 3 sells the
      method. Bullet 4 says most of the gain is the simulator and the hint.

   A reader finishing page 1 cannot say whether this is a theory paper, a method paper, or a "what information to ask
   for" paper. My reading of the evidence: the paper's real thesis is the information structure (simulator for h,
   design comparisons for a, and the variable hint 𝒮). Theory and experiments agree on that, and the method is one
   good instance of it. Lead with that.
2. **§2.** Clean. Table 1 helps, but it omits symbols used on the next page (β, B, L, Γ, γ, A, X_c, κ). The A7
   paragraph is the paper's hinge and is well placed.
3. **§3.** The weakest stretch for an ICML reader.
    - Thm 3.3 uses β, B, X_c, L, β_h, γ_x, A and w̄ with one-line definitions after the display.
    - Cor 3.4's second half ("N_S/γ_x(N_S) ≳ … up to logarithms, times a factor of order (m+d_a) log(1/ε) in the regime of
      Theorem B.5") is unreadable.
    - "PM-MR" is introduced and then has to be distinguished from "PM-PBO" one section later.

   The "In words" lines are good, and Thm 3.1 and 3.2 read well. Table 2 tries to do too much: five columns, β² and Γ
   notation, and a title using "consistent" in its statistical sense.
4. **§4.** Short and clear. "The prior on the trade-off is learned jointly … it is never frozen" is confusing: a prior is not
   learned. Introducing the hybrid family here is the right call: it sets up the comparison the reader needs.
5. **§5.1–5.3.** Good.
    - The order "both extremes fail → held-out → drivers" works.
    - §5.2 opens with the breadth study "run with an earlier version, see §5.5". That forward reference to a different
      method version, before the reader has met the main result, is jarring. Move the BOPE breadth result after the
      held-out result, or say once in §5.1 which version each study uses.
6. **§5.4 is where the reader gets lost.**
    - The route goes from told-𝒮 PBO to a not-told-𝒮 proxy, labelled "+ simulator". It then goes to a told-𝒮
      BOPE-then-refine with a learned trade-off, labelled "+ knowing 𝒮", and then to ours.
    - Each step changes two or three things. The text admits the 𝒮 step is route-dependent, and then the abstract
      quotes the route's numbers as an attribution.
    - The family paragraph then runs through five arms and 20 numbers in one paragraph.

   The reader cannot tell what the method contributes beyond "simulator + 𝒮". The factorial (2 × 2) plus "a plain
   pipeline gets 3.9; we add 0.8" is both more honest and easier to follow.
7. **§5.5** mixes two method versions and three comparators in one paragraph. "Parity, not superiority" followed by
   "behind by 0.11" followed by "costs nothing on average" reads as self-contradictory.
8. **Figures.**
    - Fig 1 is excellent. Note that its run is the earlier method.
    - Fig 2 is self-explanatory, but with eight series in five small panels the oracle and guessed-proxy lines (purple)
      dominate RE41. Consider dropping "PBO, not told 𝒮" and "Ours w/o O" from the main figure (both are in Table 8).
    - Fig 3 is not self-explanatory: the bar labels hide that step 1 removes 𝒮, and it uses ±2 SE and negative signs
      while the text uses ±1 SE and positive gains.
    - Fig 4's caption is good, but its title overgeneralizes.
9. **Repetition.**
    - "About 150 simulations, PBO none" appears in Table 3, Fig 4 and §5.3. Fine, but trim one.
    - The decomposition numbers appear in the abstract, intro bullet 4, Fig 3 caption and §5.4 text: four times.
    - "Ours w/o O" vs "ours without outcome comparisons" vs "{S,D} variant": pick one name.
10. **Notation collisions** (the editor's top fix): sans-serif S (simulation query) vs calligraphic 𝒮 (index set, and
    "told S" in figure legends); A (lift matrix §5.1) vs A (amplification Thm 3.3); β (confidence multiplier) vs β (width 1
    in Alg 1); s (noise scale) vs "549 s"; "units" vs "noise scales" in the abstract. Rename the index set (e.g. 𝒥 or
    "the hint set R"). Write wall times in minutes.

### The five worst passages, with rewrites

**1. Abstract, last two sentences** (overclaims and misattributes; the reader's first and most-quoted numbers).

> "In a pre-registered test on five held-out engineering problems lifted to d=50, our method reaches a regret of 0.63
> noise scales against 5.33 for preference-only optimization given the same information, and it is better in all 50
> problem--seed pairs. Of the 4.7-unit gain, about 2.7 comes from the simulator, roughly 1.1 from knowing the relevant
> variables, and 0.8 from learning the trade-off jointly."

Proposed:

> "We test this on five held-out engineering problems embedded in d = 50 design variables, with a synthetic unmeasured
> quality on three variables that the method is told. After 100 comparisons and about 150 simulations, our method
> reaches a regret of 0.63 noise scales. Preference-only BO told the same variables reaches 5.33. Ours is better in all
> 50 problem–seed pairs, in a test whose primary comparison was fixed before the run. Most of the gap comes from the
> information, not the algorithm: a plain two-phase pipeline with the same simulator and variable hint recovers 3.9 of
> the 4.7 noise scales, and our method adds 0.8. Without the variable hint, simpler proxy-based hybrids beat our method."

**2. Intro, contribution 4** (eight claims in one bullet; two are overstated).

> "Along one route through simpler methods, about 2.7 of the gain comes from the simulator, roughly 1.1 from knowing
> which variables a depends on, and 0.8 from learning the trade-off jointly; outcome comparisons add about 0.02. Simpler
> hybrids excel when their assumed trade-off is right and fail when it is wrong; ours never fails badly, and only an
> oracle given the true trade-off does better. A one-sentence hint from the engineer about those variables is worth 3.2
> noise scales. On small problems the method is on par with a well-matched preference-only baseline, and commonly used
> preference-only baselines are under-built."

Proposed:

> "**What drives the gain** (§5.4–5.5). The simulator and the variable hint work together: the hint is worth 0.6 noise
> scales without a simulator and 3.2 with one. A two-phase pipeline told the hint reaches 1.45. Our method improves on it
> by 0.8; outcome comparisons contribute nothing measurable. Hybrids that fix a trade-off in advance are best when the
> fixed trade-off happens to suit the problem: given the true trade-off (an oracle) they beat ours on all five problems.
> With a guessed one they fail on two (regret 14 and 4). Without the hint, they beat ours. At native dimension (3–7) the
> method roughly matches well-tuned preference-only BO."

**3. §3, Corollary 3.4, second half** (unreadable).

> "The cost of d is paid in simulations: N_S must make A w̄ ≤ ε/2, i.e. N_S/γ_x(N_S) ≳ L²m(Γ_a+Γ_y)/ε² up to logarithms,
> times a factor of order (m+d_a)log(1/ε) in the regime of Theorem B.5. For example, with G=Γ_a+Γ_y,
> N_S=Õ(mGd²ε⁻²) for a linear kernel on h and Õ(mGε⁻²) for a squared-exponential kernel, hiding log^{2(d+1)}."

Proposed:

> "The design dimension enters only through the simulations: the outcome model must be accurate enough that its error,
> amplified by √(Γ_a+Γ_y), stays below ε/2. For a squared-exponential kernel on h this takes N_S = Õ(m(Γ_a+Γ_y)/ε²)
> simulations, with d hidden in a log^{2(d+1)} factor. For a linear kernel it takes Õ(m(Γ_a+Γ_y)d²/ε²). (Exact
> conditions: Corollaries B.10 and B.12.)"

Move the regime factor to the appendix.

**4. §5.4, "A sequential decomposition"** (each step changes several things; the attribution of step iii is wrong).

> "(i) A simulator with no hidden information, a guessed linear trade-off and no 𝒮, lowers regret from 5.33 to 2.59
> (+2.74±0.13). (ii) Knowing 𝒮, in the two-phase pipeline that learns the trade-off first, lowers it to 1.45 … (iii) Our
> method's own machinery, joint learning of the trade-off and continuous search, lowers regret to 0.63 (+0.82±0.19; 9 of
> 10 seeds; significant on three of five problems …)"

Proposed (and redraw Fig 3 as a 2 × 2 panel plus one bar):

> "**The simulator and the hint interact.** At d = 50, adding the simulator lowers regret from 5.91 to 3.83 when neither
> method is told 𝒮 (2.08), and from 5.33 to 0.63 when both are (4.70). 𝒮 is worth 0.59 to preference-only BO and 3.20 to
> our method, so the two effects do not add up. **How much of this needs our method?** A plain two-phase pipeline told
> 𝒮 (BOPE for 20 outcome comparisons, then 80 design comparisons on x_𝒮 with that trade-off frozen) reaches 1.45. It
> recovers 3.88 of the 4.70. Our method improves on it by 0.82 ± 0.19 (9 of 10 seeds). The gain is largest on RE42 (1.99),
> and is significant before correction on three of five problems. Both arms search continuously. They differ in how the
> trade-off is learned (updated by every comparison, against frozen after 20 outcome comparisons), in where simulations
> are placed (at plausible optima during the run, against all before the first design comparison), and in the model
> form. We do not attribute the 0.82 to any one of these. Freezing after 40 instead of 20 outcome comparisons narrows it
> to [K6b]. Outcome comparisons are not the source: dropping them changes regret by 0.02 ± 0.08."

**5. §5.5, "Parity, not superiority"** (mixes versions; contradicts itself).

> "The breadth study was run with an earlier version … The frozen version does not regress against it … but against PBO
> told 𝒮 it is behind by 0.11 on average (13 of 20 tasks, p=0.058). At native d (3–7), the earlier version and matched
> PBO are equivalent within ±0.25 … The extra machinery costs nothing on average."

Proposed:

> "**At native dimension the simulator buys little.** On 24 tasks at d = 3–7, the pre-registered test of an advantage
> over matched preference-only BO failed (−0.05, 95% CI [−0.30, 0.20]). This used an earlier version of our method, without
> continuous search or staged outcome comparisons. Post hoc, the two are equivalent within ±0.25 noise scales on the
> whole curve. The frozen method, run on 20 of these tasks, matches the earlier version (+0.035). It trails preference-only
> BO told 𝒮 by 0.11 (worse on 13 of 20 tasks, p = 0.058). Per problem, the earlier version is ahead on RE61 (d = 3, five
> outcomes; 0.55) and RE33 (0.45), and nominally behind by 0.14–0.20 on the four problems with d ≥ 5."

Other passages worth a line edit:
- §4: "The prior on the trade-off is learned jointly from both comparison types; it is never frozen." → "The trade-off
  component is updated by both comparison types throughout the run; it is never frozen."
- §5.4: "No other single change we measured is worth as much." → delete.
- Conclusion: "The most valuable question to ask the engineer …" → "On our tasks, the most valuable question …".

### Space

Every fix above adds words, and the main text is exactly 8 pages. Cuts that cost little:
- Table 2's "Limitation (proved)" column (the text has it), or the whole table, replaced by a 3-line list;
- the second half of Cor 3.4 (rewrite 3);
- the decomposition numbers in the intro (keep them in the abstract and §5.4 only);
- the outcome-comparison paragraph's breadth and first-experiment numbers (to the appendix);
- reduce Fig 1 to 0.6 textwidth.

## 3. Prioritized must-fix list (before the author reads it)

1. **Fix the 0.8 attribution everywhere** (abstract, intro bullet 4, §5.4 (iii), Fig 3 label "joint model, search"). Both
   BtR and ours use continuous v3 search, so "continuous search" is wrong. "Learning the trade-off jointly" is one of
   at least three differences. Use "the rest of our method (joint model, simulations at plausible optima, trade-off never
   frozen)". Fill in K6b when it is complete and reviewed. Provisionally, 40 outcome comparisons close ≈ 0.2 of the 0.8.
2. **Rewrite the abstract.** Fix "given the same information" (PBO has no simulator). Add ≈150 simulations, the synthetic
   unmeasured part, and "the analysed algorithm / asymptotic". Replace the 2.7/1.1/0.8 split with "a two-phase pipeline told
   𝒮 recovers 3.9 of 4.7; ours adds 0.8". Add "without the hint, simpler hybrids beat ours".
3. **Intro bullet 4.** Remove "only an oracle … does better" (false per problem), "excel when their assumed trade-off is
   right" (the guessed proxy is not right and still excels on 3/5), and "on par" for the frozen method.
4. **Delete "No other single change we measured is worth as much"** (wrong: the simulator told 𝒮 is worth 4.70). Scope
   "highest-value question" and the conclusion's last sentence to "on our tasks".
5. **Present the decomposition as the 2 × 2 factorial plus BtR** (rewrite 4). Say plainly: "a plain two-phase pipeline
   told 𝒮 recovers 3.88 of 4.70" (notes/31 req. 8). State that step (i) of the old route removes 𝒮. State that "telling the
   guessed proxy 𝒮" hurts it pooled (2.59 → 3.85). Label the 0.82's per-problem significance "unadjusted"; only RE42
   survives Holm.
6. **Lower-bound wording.** "Number of comparisons grows with d" → "the exponent grows with d" (abstract, intro l.39).
7. **§5.5.** Remove "costs nothing on average". Put "equivalence not pre-registered; superiority test failed" in the main
   text. Use rewrite 5.
8. **Add the missing disclosures** (App C.3; one line in §5.1):
    - other workstreams' runs on held-out problems before the run (notes/28 §1a, notes/29 item 4);
    - the dropped plain-v3 ablations;
    - the unsnapshotted round-2 code;
    - the K-a/K-b/K-c outcomes (move them from the LaTeX comment into Table 6);
    - the same bump on every problem;
    - no embedding or additive-kernel preference-only arm, although the lift is a linear embedding (notes/31 §3).
9. **Explain the guessed-proxy failure** on RE41/RE42 in one clause: it is all in g∘h (14.28 + 0.12 ns), because a residual
   on x_𝒮 cannot correct a wrong proxy in the other variables.
10. **Fix the notation collisions** (S/𝒮, A, β, s/seconds) and the "units"/"noise scales" mismatch. Use one SE and sign
    convention in Fig 3 and the text.
11. **Make Table 2 consistent with the appendix on Kayal et al.** ("as stated by"), and resolve "consistent" in its title.
12. **Formatting.** Rename to "AI Use Statement" and have the author write it. Write the Impact Statement. Remove all
    `[pending]`, `[Author check]`, `[unverified reference]` markers. Remove `notes/…`, script names, "referee check" and
    "agent" provenance from the appendix (anonymized supplement). Verify the "BOPE … little progress after the second stage"
    paraphrase against Lin et al. §5.2. Trace "56 candidates" and "11,000 runs". Update the run counts for K7 and K6b. Cite
    González et al. at ICML 2017. Add Shao et al. (2302.03805) and Theiner et al. ECC 2025, or say why not. Mention the named
    Theiner/BOAP baselines of notes/32 (or why they are not reported).
13. **Fig 1 caption:** the plotted run is the earlier method version. **Fig 2/4 titles:** de-generalize (E32, E34).

## 4. Does the argument hold as written?

The logical chain (extremes fail → combine sources → method → held-out evidence → drivers) holds, with one
qualification that the paper does not yet face squarely.

The theory's d-free human effort and the experiment's flat-in-d regret both rest on A7, the told 𝒮. The tasks are built
so that, once 𝒮 is told, the problem separates into a simulator-solvable outcome trade-off and a 3-variable bump. On such
tasks the 4.70 headline is mostly the information setting: 3.9 of it is available to a plain pipeline. The method's own
contribution is 0.8 ± 0.2 ns, concentrated on RE42, with no single attributable cause. The paper's distinctive query
type contributes 0.02. Without 𝒮, simpler hybrids win.

Stated that way, the paper is still a defensible ICML submission:
- the setting is new;
- the separation theorems are clean;
- the held-out protocol is unusually honest;
- "simulator + design comparisons + a variable hint" is a useful, evidenced prescription.

As currently written, the abstract and intro claim a method-level result (and a mechanism, "joint learning of the
trade-off") that the evidence does not isolate. A hostile referee will find this from Table 9 and Fig 3 alone, and it
will sink the paper on credibility rather than on substance. Fix items 1–5 first. They are wording and framing, not new
experiments, except K6b, which is nearly done.

---

# Second pass (2026-11-30, after the writer's revision; main.pdf built 20:28)

Read again: `main.tex`, every main-text section, `app_experiments.tex`, `app_table_family.tex` and `app_overview.tex`,
plus the PDF text (ghostscript). I recomputed K6b and every cell of the new factorial table from the raw logs with
`/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/rv35/fact.py`. That
was read-only; no method was run.

## 1. Must-fix items 1–8 and the five rewrites

| Item | Status |
| --- | --- |
| 1. 0.8 attribution | **Applied correctly.** "Both arms search continuously", the three differences are listed, and "we do not attribute the 0.82". The intro and abstract say "our method adds 0.8". Fig 3 is removed. |
| 2. Abstract | **Applied.** The abstract now has: told the same variables; about 150 simulations; synthetic unmeasured quality; analysed round-batched algorithm, asymptotically; 3.9 of 4.7 to a plain pipeline; without the hint, simpler hybrids win. "Pre-registered test" does not mention that the primary was revised once before the run. That is acceptable in an abstract because §5.1/§5.3 say it. |
| 3. Intro bullet 4 | **Applied** (rewrite 2, lightly edited). "Roughly matches well-tuned preference-only BO" is acceptable given §5.5. |
| 4. "No other single change" / scoping | **Applied.** The sentence is deleted, and the conclusion is scoped "on our tasks". The new §5.4 sentence "the hint is the most useful thing to ask the engineer besides the simulations" is awkward: simulations are not asked of the engineer. Use "the most valuable single question to the engineer that we measured". |
| 5. Factorial + BtR; step (i); Holm | **Applied** (Table 4, `tab:factorial`). Holm is stated. "Exceeds 2 SE on RE34" is exactly 2.0 SE (0.74/0.37); write "at least 2 SE". |
| 6. Lower-bound wording | **Applied** (abstract, intro ×2). |
| 7. §5.5 | **Applied** (rewrite 5). |
| 8. Disclosures | **Applied** (App C.3 "Disclosures" (1)–(6); limitations (2), (3)). The K-a/K-b/K-c outcomes are in Table 6 and in §5.4. |
| Rewrites 1–5 | All applied. Rewrite 3 is now the "In words" of Cor 3.4. Rewrite 4 is Table 4 plus "How much of this needs our method?". |
| Other first-pass items | All done: AI Use Statement heading; Table 2 "as stated by Kayal et al." and its new title; U⋆_c; seconds → minutes; Fig 1 caption names the earlier version; Fig 2/4 titles; the 𝒥/W/ω/α renames in the main text; González → ICML 2017; Shao et al. and Theiner 2025 cited; "56 candidates" and run counts updated. I verified the BOPE quotes ("does not achieve the same level of performance"; "make little progress in the optimization goal after the second stage") against the arXiv text of Lin et al. (2203.11382, l.1039 and SM D.4 l.1926). The main text still ends on p.8. |

## 2. Recomputed numbers

**K6b (BtR with 40 outcome comparisons), d = 50.** 230/230 logs; 50/50 at d = 50; seeds 0–9.

| | BtR-40 | BtR-20 | ours | BtR-40 − ours (± SE, ours better) |
| --- | --- | --- | --- | --- |
| RE34 | 1.20 | 1.36 | 0.61 | +0.59 ± 0.41 (6/10) |
| RE35 | 0.66 | 0.54 | 0.41 | +0.25 ± 0.34 (7/10) |
| RE41 | 1.03 | 1.22 | 0.30 | +0.73 ± 0.29 (9/10) |
| RE42 | 2.73 | 3.37 | 1.38 | +1.35 ± 0.32 (10/10) |
| RE61 | 0.74 | 0.76 | 0.44 | +0.30 ± 0.25 (5/10) |
| pooled | **1.273** | 1.450 | 0.628 | **+0.645 ± 0.139, 9/10, one-sided exact p = 0.003** |

The writer's 1.27 and 0.64 ± 0.14 (9/10) are **correct**. One addition is needed. The improvement from 20 to 40 outcome
comparisons is itself **0.18 ± 0.15 (8/10 seeds, p = 0.14), not significant**, and BtR-40 is worse than BtR-20 on RE35.
"Freezing explains part of the gap, not all of it" therefore overstates slightly. Write: "narrows it nominally, to
0.64 ± 0.14 (the change, 0.18 ± 0.15, is not significant)". Also add to disclosure (6) that the BtR-40 arm was not put
through the six-criteria acceptance test that BtR-20 passed (notes/21 R3.9: one smoke run only).

**Factorial table (Table 4).** Every cell reproduces from the raw logs:

| Cell | Value |
| --- | --- |
| PBO, not told 𝒥 | 5.914 |
| PBO, told 𝒥 | 5.328 |
| PBO, value of 𝒥 | 0.586 ± 0.165 (9/10) |
| Ours, not told 𝒥 | 3.829 |
| Ours, told 𝒥 | 0.628 |
| Ours, value of 𝒥 | 3.202 ± 0.152 (10/10) |
| Value of the simulator, not told 𝒥 | 2.084 ± 0.194 |
| Value of the simulator, told 𝒥 | 4.700 ± 0.148 |
| BtR-20 | 1.450 |
| BtR-40 | 1.273 |
| Proxy, guessed g | 2.590 / 3.850 |
| Proxy, true g | 2.144 / 0.357 |

The §5.4 text numbers also reproduce:
- 3.88 ± 0.27;
- 0.82 ± 0.19 (9/10);
- 0.27 ± 0.07;
- 1.24 ± 0.15 and 1.69 ± 0.19 (10/10);
- 2.59 → 3.85 (+1.26 ± 0.14);
- 0.02 ± 0.08.

**One presentational flaw:** the two proxy rows put a pool-search arm (not told 𝒥, K5) and a continuous-search arm (told 𝒥,
K7) side by side, as if the column change were "told 𝒥" alone. The text says so ("the two arms also differ in search");
the table caption must say it too.

## 3. New problems introduced by the revision

1. **A new `[pending]` in the main text** (p.7, §5.4): "Faithful reimplementations of Theiner et al. and BOAP will be
   reported in App C.5 [pending]". Report them or delete the sentence. A promise in a submission is a liability.
2. **The legend mapping is incomplete.** Fig 2's caption maps "told S" to 𝒥; Fig 4's caption does not, and its legend says
   "told S" and "refine on S". In the main text, sans-serif S is the simulation query type, so a reader can misread these
   legends. Best: regenerate both legends with 𝒥 (one-line change in `scripts/style.py` labels). At minimum, add the
   mapping sentence to Fig 4.
3. **Notation is not consistent outside the main text, although Table 1 says "throughout".**
    - App C.1 (Lifting) still writes A ∈ R^{d0×d}; the main text uses W.
    - The theory appendices use 𝖠 for the hint set and β for several things.

   Change C.1 to W, and either add a one-line notation map to the Appendix Overview or drop "throughout" from Table 1.
4. **Draft provenance remains in the theory appendix.** The PDF text has "An independent referee's script in an independent
   review …" (p.27) and "checked by an independent referee". It also has **"we have not verified the lower bounds of
   Appendix A ourselves"** (l.2226): in a submission this reads as the authors disowning their own appendix. Remove
   these, or rephrase as normal proof cross-references. App C.8 still has a `[pending: total core-hours]`.
5. **Minor items.**
    - Table 3 drops the "Ours w/o O" column. Fine, because Table 9 has it.
    - The Theiner 2025 bib entry (title and authors) is not in the verified sources: notes/06 read the abstract only.
      Check it against arXiv 2503.15407.
    - Shao et al. (2302.03805) appeared at NeurIPS 2023 (from memory; please check); it is cited as arXiv.

## 4. Does the argument build now?

Yes. The abstract, intro and §5 now tell one consistent story:
1. Both extremes fail.
2. The information structure (simulator + design comparisons + hint) carries the result in theory and in practice.
3. A plain two-phase pipeline gets 3.9 of 4.7.
4. The method adds 0.8 (0.64 against the 40-question pipeline) with no single attributed cause.
5. Outcome comparisons add nothing.
6. Without the hint, simpler hybrids win.

Every headline number traces to the logs. The abstract is accurate and readable. §3 is lighter. Table 4 is the clearest
exhibit in the paper. No new overclaim apart from the K6b phrasing above.

**Remaining must-fix (short):**
- (a) Remove or fill the main-text `[pending]` on the Theiner/BOAP reimplementations.
- (b) Fix the Fig 4 (and ideally Fig 2) legends "told S" → 𝒥, or at least add the caption mapping.
- (c) K6b sentence: the 20 → 40 change is 0.18 ± 0.15, not significant; disclose that the arm was not acceptance-tested.
- (d) Table 4 caption: the not-told and told proxy arms also differ in search.
- (e) Remove "we have not verified the lower bounds … ourselves" and the "independent referee" provenance from the theory appendix, plus the core-hours `[pending]`.
- (f) App C.1 A → W; reconcile "throughout" in Table 1 with the appendix notation.
- (g) Author-only items: the AI Use Statement text, the Impact Statement, and the anonymized supplementary archive.
