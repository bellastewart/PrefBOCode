# 74 — Experiment cuts (lead editor, 2026-12-01)

Working copy: /pscratch/sd/i/istewart/prefbo_runs/paper_work/icml/ ; build: `latexmk -pdf -outdir=build_exp main.tex`
(TeX Live 2024, /global/common/software/nersc9/texlive/2024/bin/x86_64-linux). Backup of pre-cut state:
/pscratch/sd/i/istewart/prefbo_runs/paper_backups/icml_before_cuts_20261201.

## Result
- Before: 77 pages; experiments appendix pp. 55–71 (~16.5 pp); main text pp. 1–8 (+Impact on 9).
- After (with the theory editor's in-progress state): 47 pages total; main text pp. 1–8 (Conclusion, Impact, AI-use and
  start of References all on p. 8); experiments appendix pp. 40–47 (~7.3 pp; starts in the lower quarter of p. 40, ends ~40% down p. 47).
- Remaining undefined refs are all `S:` theory labels (theory editor's work), none from experiment files.
- Renders: /pscratch/sd/i/istewart/prefbo_runs/paper_work/renders_exp/ (p01–p09, p40–p47, app_montage.png).

## Reframing (coordinator/user instruction received mid-task)
- Abstract, intro, §5 closing paragraph, Table 2, conclusion: framed around the three-query framework; BtR and the proxy
  hybrids are called instances of it; "no single winner" / "No method won everywhere" removed; replaced by "which schedule
  within the framework is best depends on whether a reliable hint is available". Negatives kept literally: BtR ahead on
  trusses by 1.10±0.23; true-g hybrid ahead by 0.84; told-hint truss test failed; PM-PBO truss collapse; native-d ties;
  hybrids ahead without hint on lifted problems. "Instances beat both prior extremes on every high-dimensional problem set
  we tested" = existential (best instance), checked: lifted d=50 (ours/BtR vs PBO 5.33, BOPE ≥9.8) and trusses (SD/BtR vs
  PBO, BOPE). Not "every instance" (guessed proxy 14.4 on RE41 > PBO).
- Intro: new first contribution bullet "A three-query framework".

## Main text (sections/05_experiments.tex)
| Cut / change | Where it went | Why |
|---|---|---|
| Fairness-review parenthetical on told-S proxy arms | App. C.1 Disclosures (4), once | disclosure kept once |
| Protocol paragraph: "revised once", audit wording | shortened; details App. C.1 | fewer numbers |
| Breadth floor: per-task "≥2 SE", p-value; BOPE 9.8–36.7 at d=50 | dropped (record) | off-headline detail |
| Per-unit-log-d slope of best PBO arm (1.15–3.09) | dropped | detail |
| Primary test: unchanged numbers kept; "Exploratory: flat on four problems, RE42 rises" | dropped (visible in Fig. 2) | detail |
| Not-told original primary: per-hybrid margins 1.24/1.69 | Table 3 shows values | fewer numbers |
| Costs / anytime sentence (6–8 behind at 20 on RE61) | one clause (150 sims, 9 min); anytime caveat remains in Limitations (7) | compute minutiae |
| Effort paragraph: PM-PBO +4.2 | App. Table 8 | fewer numbers |
| Fig. 3 caption: shortened; kept ε=2 cherry-pick disclosure (ε=1,3 medians rise) | — | qualifier kept |
| Interaction para: SD −0.54 not told etc. | dropped | detail |
| BtR para: Holm/RE35/40-arm change p=0.14; d=20 outcome-comparison help (+0.31, not prereg) | dropped (record) | off-headline |
| Embedding para: RE41-out sensitivity, learned embedding, HeSBO, REMBO etc. | App. C.6 (one sentence each) | user list |
| Hybrids para: per-problem RE34/35/61 values, "97% in measured part" | App. Table 7 | fewer numbers |
| Small problems: Theiner/BOPE small-problem details, PBO-EUBO, frozen-set workflows | App. C.2 (short) | user list |
| Truss first study: C5 favourable fail, 5/7 cells, cliff %, 7/10 runs worse than centre, SD 23.4 run | App. C.4 (verdict table + short paras) | "one short paragraph" |
| Confirmatory: leave-one-truss, near-maximizer cell means | App. C.5 | fewer numbers |
| Told-hint: median +1.45, 15/20, 0.07–0.82 / 17.6 per-cell | App. Table 11/13 | fewer numbers |
| Sim baselines: 27/40 runs, "on 25-bar hybrid ahead −0.84", 17/20 seeds, "102/196/292", BtR lowest mean, structure-specific failures | App. C.7 | fewer numbers |
| "One family, no single winner" | replaced by "Which schedule within the framework is best" | user reframing |
Pre-registered sentences kept verbatim in main text: confirmatory P-pass sentence (with "(20 seeds)" clarification as before),
M4 told-S sentences ("not reliably ahead…", "The told-S thesis is not supported on the trusses."), H1 SD-better sentence,
oracle clause A, H2 SD-worse, H3 SD-better, combined sentence. Embedding P1/P3/S1 sentences + mandatory disclosure verbatim in
App. C.6; registered references sentence verbatim in App. C.7. Changed H1 "s" → "noise scales" (allowed by registration).

## Appendix
| Cut | Pointer / replacement | Why |
|---|---|---|
| Breadth-task table (24 tasks, λ) | "supplementary record" sentence at top of App. C | per-problem table |
| Screening rule list | one sentence | compress |
| Held-out per-cell λ values; RE33 screening failure | dropped | detail |
| Lifting/engineer details (independent 50-d search etc.) | one sentence | detail |
| Relation-to-analysed-algorithm para | already in §4 (Method) last para | duplicate |
| Development ledger narrative | 4 sentences incl. selection disclosure and learned-S failure (−1.27) | ledger narrative |
| Disclosures (6) + audit paragraph | merged into 5 short disclosures, once | repeated disclosures |
| "Outcome comparisons matter" prediction note | one sentence kept (prereg secondary) | honesty |
| Breadth per-problem AUC table, equivalence/power/weight sweep | cut (native-d tie kept as one sentence in §5.5) | user list |
| Full held-out per-cell table (app_table_heldout, all d) | cut; data are Fig. 2; d=50 per-problem Table 7 kept | per-problem table |
| Family table (app_table_family) | merged into Table 7 (two proxy columns) | dedupe |
| Fig. 4 (family curves) and Fig. 5 (breadth) | cut | inconsequential to headline |
| Baseline rounds 1–3 bullets | one paragraph; Theiner (1.77±0.17, CI incl. 0, 30/50 trace failures) and BOAP (~17) compact | user list |
| BOPE's own PBO-TS replication para | cut (A1/B4 rows remain in Table 9) | user list (block A) |
| a≡0 BOPE ahead; outcome-comparison ablation | one sentence each ("Other checks") | qualifiers kept |
| App. "Outcome comparisons" subsection | content covered in §5 and C.4–C.7 | duplicate |
| Effort: ε=1/3 figure | cut; table trimmed to 11 rows (ε=1,3 rows for PM/SD/PBO kept) | user list |
| Effort reading/rmse_h | 2 short paras | compress |
| Truss study 1: blocks A/B design bullets + table | A/B verdict rows kept in Table 9 + one sentence; numbers in record | user list (block A/B) |
| Truss screening caveat (+0.04 TRUSS72), task-construction disclosures (3 long items) | one paragraph "Task properties" | disclosure once, short |
| Failure diagnosis (6 bullets) | one paragraph (mechanism, true-h counterfactual, null utilities) | compress |
| Earlier-ours/earlier-PBO rows, seeds-better/p rows of block C table | dropped | detail |
| Confirmatory: hashes, file permissions, operator note, arms table, cells Δ table, descriptive bullets, exploratory bullets, compute | short registration para; arms/member sets in text; mean regrets merged into Table 13 | ledger/compute minutiae |
| Sim baselines: hashes/reproduction details, arms table, per-cell Δ and split rows, exploratory bullets, compute | compact; verdict table + registered refs + 20-comparison values + merged mean-regret table | registration "report every quantity": verdicts, refs, n=20 values, per-cell means kept; per-cell Δ/split rows in record |
| Embedding: arms list, integrity hashes, development deviations, verdict table, per-cell table, RE41 analysis, not-told oracle, learned-embedding share details, HeSBO details, scope | ~3 paragraphs; deviations one sentence; HeSBO one clause; rest "supplementary record" | user list |
| Negative/demoted: constraints, transfer | one sentence ("reported in the supplementary record") | user list |
| Learning S negative | kept, one sentence in C.1 (qualifies hint assumption; Limitations cites it) | honesty |
| Early experiments para | cut | off-headline |
| Compute | one short paragraph (run total recomputed: ≈29,000) | user list |
| Study numbering | embedding = 4th (notes/62), simulator baselines = 5th (notes/67); both had been "fourth" | fix |

## Open items
- Small float gap on p. 44 (Tables 9/10 page); harmless, could be tuned once theory pages settle.
- `\authorcheck` for supplementary archive now mentions per-cell tables (the record that the cuts point to must exist).
- 04_method.tex still says "which is best depends on the problem" (not my file; consistent in substance).
