# 19 — Independent analysis of the confirming experiments E1–E5 (2026-11-30)

**What this is.** A reading of the finished confirming runs strictly by the rules written before them (notes/13 sections 0, 0.1.10, 7, 8), then again with the corrections of the code review (notes/15). I did not design the experiments. Everything below is computed from the run logs directly (one JSON per run), grouped by full task key + method + budget + initial simulations + costs; no task is pooled with another; the project's `summarize_v2.py`, `compact_tables.py` and `cost_table.py` were not used. Scripts, CSVs and the full rule printout: `analysis_E/` (`load_logs.py` → `completeness_integrity.py` → `analyze.py` → `rules.py` → `make_figures.py`, `make_tables.py`; `rules_output.txt` holds every number quoted here). No method was rerun.

**Status of the evidence.** 3,614 runs of 3,620 planned; one code version (`584c521550c7dbea`), one thread. **Not yet audit-gated:** notes/14 has no section "Confirming experiments E1–E5" at the time of writing (the harness rerun was still in progress), so none of the verdicts below has passed the audit. Units: regret in raw U units and in noise scales s (s = 0.01644 on RE37 and 0.02696 on RE33 at noise target 0.3). "2 SE" is the pre-registered threshold; p-values are paired t-tests on equal seeds, with Holm corrections where a rule gives several chances.

## Summary

- **E1 decision rule (main claim: beats BOPE, beats matched preference-only BO): FAILS, literally and corrected.** Ours beats BOPE at λ = 1 on both tasks in 20/20 seeds. Ours − PBO v2 reaches 2 SE only on RE37 at λ = 0 (−0.0039 ± 0.0018, 20 seeds), an arm that fails the task-screening rule; on RE33 it does not reach 2 SE at either λ, and the rule needs both tasks. At λ = 1: −0.0016 ± 0.0015 (RE37) and −0.0056 ± 0.0058 (RE33).
- **E2 decision rule (dimension claim): PASSES literally; after correction it survives on RE33 only.** Ours − PBO v2 ≤ −2 SE in 5 of 16 (task, d, N_S) cells and exact h is better than PBO v2 in the mean at every d. After a Holm correction over the 16 chances two cells remain, both RE33 (d = 50: −1.53 ± 0.21 s, 10/10 seeds; d = 20 with 10d initial simulations: −2.29 ± 0.34 s, 10/10); none on RE37.
- **E5 (pre-registered predictions): P1 fails, P2 fails, P3 holds as a tie; the written failure criterion is met at d = 20 and not at d = 50.** Our method's regret is not flat in d: it grows by 6–12 standard errors from d = 4 to d = 50 in every arm, with exact h as well. Ours is ahead of PBO v2 by about 1 s at d = 50 (2 of 4 pre-registered cells at d_a = 1, 1 of 4 at d_a = 2), not at d = 20 for d_a ∈ {1, 2}. The gap is not smaller at d_a = 4 or with the held-back a.
- **Outcome duels do not help** at any cost ratio (E4) or in any other experiment: 1 of 54 cells reaches 2 SE at the final budget, none after correction.
- **More simulation:** the mean difference has the favourable sign in 15 of 16 E2 cells, averages −0.35 s, and reaches 2 SE in one cell (Holm p = 0.34). Undecided, and small.
- **No sign of a bug** in the logs: no negative or missing regret, budgets and checkpoint grids exact, access rules respected. Three things a reader must know are listed under "Integrity": experiments share runs, 6 BOPE runs are missing, and identical trajectories exist where they should.

## 1. Completeness and integrity

**Completeness.** Present vs task files: 3,614 of 3,620; 290 of 292 (directory, task, method, setting) cells complete; 0 unexpected runs, 0 duplicate keys, 0 `.failed` records. Missing: 6 BOPE runs at N_S = 600, lifted d = 20 (RE37 seeds 4, 6, 7; RE33 seeds 1, 4, 7), killed for memory. **That cell is incomplete (7 of 10 seeds, chosen by memory use) and is not used for any conclusion**; where it appears in a table it is on the 7 surviving seeds and labelled. Every other cell has its full seed set (20 seeds in E1, E3, E4; 10 in E2, E5), so every paired comparison below is on the full, equal seed set; the code takes seed intersections throughout and prints n (`paired.csv`, column `seeds`).

**Integrity checks, all clean** (`integrity.txt`): negative regret 0 of 55,068 checkpoints; NaN 0; final regret equals the last checkpoint in every run; human comparisons equal the budget in every run; no preference-only run used a simulation, no BOPE run a design comparison, no sim+design run an outcome duel, no exact-h run a simulation; noise scale, optimum and reference levels constant within a task key; β = 1 for all three v2 methods.

**Things that are not bugs but change how the results may be counted:**

1. **The experiments are not independent of one another.** E4 at c_D = 1 is bit-identical to E1 at λ = 1 (80 of 80 runs: same queries, same regrets). E3 at noise target 0.3 reproduces E1 at λ = 1 up to comparison 60 (198 of 200 runs have the identical regret at 60). So "E1, E3 and E4 agree" at λ = 1, target 0.3, c_D = 1 is one observation, not three. E5's d_a = 4, λ = 1 arm uses the E2 tasks with the same seeds and a different checkpoint grid (different trajectories, same initial designs).
2. **Identical trajectories where the design implies them.** Ours and sim+design ask identical questions and end at the identical regret whenever ours asks no outcome duel (45 seed-cells; plus 5 for the exact-h pair). BOPE's 150 questions are identical across the five E5 arms and across λ in E1 (40/40), as they must be (BOPE never sees a); BOPE's regret in those arms is therefore one set of recommendations scored under different utilities. One `ours` run (RE33, seed 16) asked the same 120 questions with the same answers at noise targets 0.2 and 0.3; I replayed the simulated human from the frozen snapshot (`check_identical_across_noise.py`): all 120 labels are reproduced at both noise levels and no random draw fell between the two answer probabilities (a-priori chance 0.008 for that sequence, one occurrence in 120 seed-pairs). Coincidence, not a bug.
3. **Self-duels** (a design compared with itself): 77 of 1,200 comparisons of PBO v2 on RE33 at λ = 0 (8 of 20 runs; ours 3, sim+design 8), and **54 of 150 comparisons in one PBO v2 run of the E5 held-back arm at d = 4** (new relative to notes/15, which had not read that arm). Both tasks fail the screening rule. Direction: wastes PBO v2's questions, so if anything it favours ours there.
4. **Iteration-limit stops in E5** (budget 150), runs with at least one stop: ours 14/50, 54/100, 84/100 at d = 10, 20, 50; PBO v2 0/50, 2/50, 31/50; share of optimiser starts 0.8 %, 1.9 %, 3.2 % for ours against 0, 0.0 %, 1.4 %. E1–E4: 1 stop in all v2-engine runs. The review found no net effect in one cell (7 seeds) but single runs move by up to ± 0.014 (0.85 s). **I did not rerun anything, so every E5 result within about 1 SE of the 2-SE line at d ≥ 10 is flagged "unchecked" below.**
5. Other counters: 16 "ABNORMAL" line-search stops (BOPE 5, PBO-EUBO 1, sim+design 7, its exact-h variant 3 — one more than in notes/15, in E5), one PBO-EUBO fit failure with retry (E3). No frozen model.
6. All methods at λ = 0 on RE33 end at regret exactly 0 in 14–19 of 20 seeds (the optimum is a cube corner): that arm cannot discriminate.

## 2. Results per experiment

Full per-cell tables (every method, checkpoints, medians, comparisons to ≤ 1 s and ≤ 3 s with censoring counts, simulation and duel counts, reference levels) are in the appendix; curves in `figures/E_1_native_regret_curves.png`.

### E1 — native d = 4, two tasks, λ ∈ {0, 1}, budget 60, 20 seeds

Final regret, mean ± SE in raw units (in s):

| task | ours | sim+design | PBO v2 | PBO-EUBO | BOPE | oracle | BOPE floor | best corner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37, λ = 1 | 0.0033 ± 0.0006 (0.20 s) | 0.0060 ± 0.0024 (0.37 s) | 0.0050 ± 0.0015 (0.30 s) | 0.0153 ± 0.0045 (0.93 s) | 0.1484 ± 0.0015 (9.03 s) | 0.0001 | 9.0 s | 8.5 s |
| RE33, λ = 1 | 0.0132 ± 0.0034 (0.49 s) | 0.0108 ± 0.0024 (0.40 s) | 0.0188 ± 0.0060 (0.70 s) | 0.0319 ± 0.0058 (1.18 s) | 0.3157 ± 0.0043 (11.71 s) | 0.0002 | 11.9 s | 11.9 s |
| RE37, λ = 0 *(fails screening: corner 1.8 s, floor 0)* | 0.0034 ± 0.0007 (0.21 s) | 0.0037 ± 0.0009 (0.23 s) | 0.0073 ± 0.0017 (0.44 s) | 0.0071 ± 0.0017 (0.43 s) | 0.0015 ± 0.0004 (0.09 s) | 0.0000 | 0 | 1.8 s |
| RE33, λ = 0 *(fails screening: corner 0.0 s, floor 0)* | 0.0028 ± 0.0012 (0.10 s) | 0.0009 ± 0.0006 (0.04 s) | 0.0011 ± 0.0007 (0.04 s) | 0.0036 ± 0.0016 (0.14 s) | 0.0011 ± 0.0011 (0.04 s) | 0.0000 | 0 | 0.0 s |

Paired differences at 60 comparisons (negative = ours better; seeds favouring ours / the other / ties):

| task | ours − PBO v2 | ours − PBO-EUBO | ours − sim+design | ours − BOPE |
| --- | --- | --- | --- | --- |
| RE37, λ = 1 | −0.0016 ± 0.0015 (−0.10 s), t = −1.1, 10/10/0 | −0.0120 ± 0.0043, t = −2.8, 15/5/0 | −0.0027 ± 0.0023, t = −1.2, 8/8/4 | −0.1451 ± 0.0015 (−8.82 s), 20/0/0 |
| RE33, λ = 1 | −0.0056 ± 0.0058 (−0.21 s), t = −1.0, 13/7/0 | −0.0187 ± 0.0070, t = −2.7, 15/5/0 | +0.0024 ± 0.0037, t = +0.7, 9/8/3 | −0.3025 ± 0.0050 (−11.22 s), 20/0/0 |
| RE37, λ = 0 *(fails screening)* | −0.0039 ± 0.0018 (−0.24 s), t = −2.1, p = 0.047, 14/6/0 | −0.0038 ± 0.0019, t = −1.9 | −0.0004 ± 0.0013 | **+0.0018 ± 0.0007 (+0.11 s), t = +2.5, 9/11/0** |
| RE33, λ = 0 *(fails screening)* | +0.0017 ± 0.0010, t = +1.7, 3/5/12 | −0.0009 ± 0.0021 | +0.0018 ± 0.0012 | +0.0017 ± 0.0014, 1/5/14 |

Earlier in the budget (exploratory; the pre-stated metric is regret at 60): on RE37 ours − PBO v2 is −0.0232 ± 0.0081 (−1.41 s, t = −2.9) at 20 comparisons and −0.0099 ± 0.0037 (t = −2.7) at 30 for λ = 1, and −0.0166 ± 0.0042 (t = −4.0) at 20 for λ = 0; on RE33 it is unresolved at every checkpoint (largest |t| = 1.6). Comparisons to reach regret ≤ 1 s, median (ours / PBO v2): RE37 λ = 1 25 / 35 (paired −7.2 ± 3.6, 9 seeds earlier / 5 later / 6 equal; 0 / 1 censored); RE33 λ = 1 32 / 35 (paired 0.0 ± 3.8; 2 / 1 censored). To ≤ 3 s: 10 / 10 and 15 / 10.

Outcome duels asked by ours: 1.9–2.2 of 60 on average (range 0–8); 12 of 80 runs asked none.

### E2 — lifted d ∈ {10, 20, 50}, λ = 1, budget 60, 10 seeds, simulation budgets (figure `E_3_simulation_budget_E2.png`)

Regret at 60 comparisons in s, mean ± SE (raw units in the appendix). BOPE's regret is given instead of a "floor": on lifted tasks the cached floor is one point of a set (review, issue 4; range 9.1–19.3 s on RE37).

| task | d | initial simulations | ours | sim+design | ours exact h | PBO v2 | PBO-EUBO | BOPE | best corner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37 | 10 | default (22) | 1.21 ± 0.35 | 1.02 ± 0.28 | 1.21 ± 0.29 | 1.40 ± 0.31 | 2.40 ± 0.54 | 11.39 ± 0.91 | 5.3 |
| RE37 | 10 | 100 / 300 | 0.87 ± 0.13 / 1.16 ± 0.17 | 1.03 ± 0.14 / 1.16 ± 0.12 | | | | 10.64 ± 0.28 / 10.36 ± 0.17 | |
| RE37 | 20 | default (42) | 2.27 ± 0.27 | 2.81 ± 0.44 | 2.05 ± 0.28 | 3.38 ± 0.58 | 3.79 ± 0.39 | 11.45 ± 0.35 | 5.6 |
| RE37 | 20 | 200 / 600 | 1.86 ± 0.35 / 1.86 ± 0.36 | 2.00 ± 0.34 / 2.02 ± 0.23 | | | | 12.15 ± 0.91 / *11.07 ± 0.53 (7 seeds, incomplete)* | |
| RE37 | 50 | default (102) | 4.64 ± 0.64 | 5.08 ± 0.39 | 4.42 ± 0.39 | 5.44 ± 0.33 | 5.88 ± 0.40 | 13.22 ± 1.07 | 5.9 |
| RE37 | 50 | 500 | 4.09 ± 0.44 | 4.12 ± 0.35 | | | | 12.89 ± 1.40 | |
| RE33 | 10 | default | 2.05 ± 0.37 | 2.44 ± 0.24 | 1.93 ± 0.43 | 2.50 ± 0.40 | 2.44 ± 0.47 | 18.13 ± 0.14 | 6.8 |
| RE33 | 10 | 100 / 300 | 2.03 ± 0.36 / 2.01 ± 0.41 | 2.22 ± 0.81 / 1.77 ± 0.37 | | | | 17.95 / 17.95 | |
| RE33 | 20 | default | 4.02 ± 0.53 | 4.05 ± 0.61 | 2.89 ± 0.27 | 4.92 ± 0.25 | 5.35 ± 0.38 | 19.45 ± 0.00 | 5.9 |
| RE33 | 20 | 200 / 600 | 2.63 ± 0.19 / 3.69 ± 0.54 | 3.50 ± 0.51 / 4.03 ± 0.51 | | | | 18.95 ± 0.50 / *19.45 (7 seeds, incomplete)* | |
| RE33 | 50 | default | 5.85 ± 0.26 | 6.60 ± 0.50 | 5.70 ± 0.22 | 7.38 ± 0.25 | 7.07 ± 0.32 | 20.52 ± 0.28 | 5.1 |
| RE33 | 50 | 500 | 5.65 ± 0.36 | 6.63 ± 0.21 | | | | 20.11 ± 0.59 | |

- **Every method degrades with d, including ours with the exact outcome model** (RE37: 1.2 → 2.1 → 4.4 s; RE33: 1.9 → 2.9 → 5.7 s). At d = 50 on RE33 no method beats the best cube corner (5.1 s; ours 5.85 s).
- Ours − PBO v2 at 60, default simulations: RE37 −0.20 ± 0.49, −1.11 ± 0.63, −0.79 ± 0.83 s (d = 10, 20, 50); RE33 −0.46 ± 0.48, −0.90 ± 0.53, **−1.53 ± 0.21 (t = −7.2, 10/0 seeds)**. All 16 cells including the large-N_S arms have a negative mean; 5 reach 2 SE; the full list with p-values is in `rule_E2.csv`.
- Exact h − PBO v2: RE37 −0.19 ± 0.43, −1.33 ± 0.61 (t = −2.2), −1.02 ± 0.52 (t = −2.0); RE33 −0.57 ± 0.73, **−2.03 ± 0.38 (10/0)**, **−1.69 ± 0.32 (10/0)**.
- Outcome-model error against N_S (RMSE on the spread test set; sd of h there 0.227): d = 20 on RE37 0.042 → 0.010 → 0.004 for 42 → 200 → 600 initial simulations; d = 50: 0.044 → 0.018. Regret over the same range changes by −0.41 ± 0.43 and −0.40 ± 0.53 s (d = 20) and −0.56 ± 0.66 s (d = 50). A tenfold better outcome model buys at most a few tenths of s. Against d at the default budget the error is flat (0.041, 0.042, 0.044 on RE37) while regret quadruples: the outcome model is not what degrades.
- Outcome duels asked by ours: 3.4–12.6 of 60 on average (range 0–30).
- Very early, PBO v2 is ahead: at 5 comparisons by 3–5 s in five of six lifted cells (e.g. RE37 d = 50: +4.17 ± 0.78 s, 10/10 seeds), at 10 comparisons still on RE33 d = 20, 50. Ours spends its first comparisons on outcome duels. From 20 comparisons on the sign reverses.

### E3 — noise target ∈ {0.2, 0.3, 0.4}, budget 120, native d, 20 seeds

Ours − PBO v2 in s (mean ± SE; seeds favouring ours / PBO v2):

| task | noise target | @20 | @40 | @60 | @120 | regret of ours @120 | PBO v2 @120 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37 | 0.2 | −2.34 ± 0.91 (12/8) | +0.10 ± 0.19 | +0.05 ± 0.08 | +0.09 ± 0.08 (10/10) | 0.19 ± 0.07 | 0.10 ± 0.02 |
| RE37 | 0.3 | −1.41 ± 0.49 (13/7) | −0.35 ± 0.26 | −0.10 ± 0.09 | +0.03 ± 0.03 (8/12) | 0.14 ± 0.02 | 0.11 ± 0.02 |
| RE37 | 0.4 | −0.63 ± 0.20 (14/6) | −0.01 ± 0.18 | −0.01 ± 0.12 | +0.09 ± 0.07 (8/12) | 0.34 ± 0.08 | 0.25 ± 0.07 |
| RE33 | 0.2 | −3.28 ± 1.59 (14/6) | −1.30 ± 0.73 | −0.39 ± 0.22 | −0.07 ± 0.09 (12/8) | 0.23 ± 0.05 | 0.30 ± 0.06 |
| RE33 | 0.3 | −1.22 ± 0.85 (12/8) | −0.66 ± 0.47 | −0.21 ± 0.21 | −0.03 ± 0.07 (11/9) | 0.24 ± 0.05 | 0.27 ± 0.05 |
| RE33 | 0.4 *(fails screening: sd(U)/s = 1.6)* | +0.01 ± 0.43 | −0.18 ± 0.29 | −0.29 ± 0.23 | −0.32 ± 0.17 (11/9) | 0.37 ± 0.06 | 0.69 ± 0.16 |

The simulator's advantage is a head start: 0.6–3.3 s at 20 comparisons (2 SE in four of the five screened cells), gone by 40–60, and exactly nothing at 120 (three of five screened cells have a positive mean). It is largest with the quiet human. Median comparisons to ≤ 1 s, ours / PBO v2: RE37 30 / 35, 25 / 35, 10 / 15; RE33 35 / 40, 32 / 35, 25 / 22; paired difference −9.5 to +0.2 comparisons, 2 SE in one cell (RE37 target 0.2: −6.5 ± 2.5). Ours − BOPE: 20/20 seeds in every cell at 120 (−3.6 to −23.2 s). Ours − PBO-EUBO at 120: −0.22 to −0.95 s, |t| = 2.0–3.3 in all six cells.

### E4 — cost ratio c_D ∈ {1, 2, 4, 8}, ours against sim+design, 20 seeds

Outcome duels asked by ours of 60 comparisons (mean): 2.1–2.2, 7.1–7.9, 14.1–15.8, 20.1–26.1 for c_D = 1, 2, 4, 8. Regret (in s) of the last recommendation made within cost-weighted effort E = N_O + c_D·N_D; difference ours − sim+design:

| task | c_D | E = 10·c_D | E = 20·c_D | E = 40·c_D | E = 60·c_D (all 60 comparisons of sim+design) |
| --- | --- | --- | --- | --- | --- |
| RE37 | 1 *(same runs as E1)* | +0.27 ± 0.38 | −0.28 ± 0.29 | −0.16 ± 0.19 | −0.16 ± 0.14 |
| RE37 | 2 | **+1.71 ± 0.63** | +0.61 ± 0.34 | +0.64 ± 0.34 | +0.21 ± 0.19 |
| RE37 | 4 | +0.83 ± 0.68 | −0.61 ± 0.33 | −0.24 ± 0.15 | −0.03 ± 0.14 |
| RE37 | 8 | +0.11 ± 0.53 | **−0.81 ± 0.35** | −0.13 ± 0.13 | +0.19 ± 0.10 |
| RE33 | 1 *(same runs as E1)* | +0.80 ± 0.45 | −0.27 ± 0.39 | +0.29 ± 0.29 | +0.09 ± 0.14 |
| RE33 | 2 | **+1.83 ± 0.76** | −0.28 ± 0.64 | −0.01 ± 0.29 | +0.04 ± 0.14 |
| RE33 | 4 | **+1.96 ± 0.89** | +0.08 ± 0.71 | −0.22 ± 0.36 | +0.04 ± 0.23 |
| RE33 | 8 | **+2.11 ± 0.73** | +0.37 ± 0.66 | +0.05 ± 0.30 | +0.18 ± 0.17 |

Over the 56 (task, c_D, effort) cells in `e4_effort.csv` (seven effort levels): ours better by 2 SE in 2 (RE37, c_D = 4 at E = 15·c_D and c_D = 8 at E = 20·c_D, both t = −2.3), sim+design better by 2 SE in 6 (five of them at E = 10–15·c_D); the largest |t| is 2.9 (p ≈ 0.009), far from a Bonferroni threshold for 56 cells. At equal number of comparisons the outcome duels cost regret in mid-run: RE33, c_D = 8: +3.38 ± 0.69 s at 20 comparisons and +2.38 ± 0.60 s at 40 (17 of 20 seeds worse).

### E5 — lifted RE37, d ∈ {4, 10, 20, 50}, budget 150, 10 seeds (figure `E_2_dimension_E5.png`)

Regret in s at 60 and at 150 comparisons, d = 4 → 10 → 20 → 50 (a different task at each d). Cost of ignoring a in s: 27–32 (d_a = 1), 3.2–3.9 (d_a = 2), 19–22 (d_a = 4, λ = 2), 9–11 (d_a = 4, λ = 1).

| arm | budget | ours | ours exact h | PBO v2 | PBO-EUBO | BOPE |
| --- | --- | --- | --- | --- | --- | --- |
| d_a = 1, λ = 2 | 60 | 0.20 → 0.96 → 1.89 → 3.63 | 0.31 → 0.45 → 1.46 → 3.70 | 0.09 → 1.06 → 2.74 → 4.69 | 1.05 → 1.96 → 3.43 → 5.13 | 25.7 → 27.4 → 24.2 → 25.3 |
| d_a = 1, λ = 2 | 150 | 0.19 → 0.49 → 1.10 → 3.15 | 0.36 → 0.36 → 1.35 → 3.20 | 0.06 → 0.46 → 1.65 → 4.02 | 0.77 → 1.44 → 3.10 → 4.51 | 25.3 → 28.6 → 24.2 → 27.7 |
| d_a = 2, λ = 2 | 60 | 0.17 → 0.85 → 2.59 → 3.41 | 0.24 → 0.73 → 1.76 → 3.37 | 0.20 → 1.26 → 2.93 → 4.82 | 0.98 → 2.00 → 3.80 → 5.48 | 2.8 → 7.7 → 6.0 → 11.5 |
| d_a = 2, λ = 2 | 150 | 0.13 → 0.53 → 1.76 → 3.14 | 0.18 → 0.50 → 1.65 → 2.45 | 0.14 → 0.67 → 1.79 → 3.65 | 1.01 → 1.53 → 2.22 → 4.82 | 2.7 → 7.3 → 6.1 → 10.4 |
| d_a = 4, λ = 2 | 60 | 0.38 → 1.25 → 2.66 → 5.60 | 0.21 → 0.84 → 3.06 → 4.78 | 0.24 → 1.29 → 3.82 → 6.12 | 0.84 → 2.97 → 5.20 → 7.44 | 19.1 → 23.7 → 23.4 → 26.4 |
| d_a = 4, λ = 2 | 150 | 0.20 → 0.72 → 1.44 → 3.50 | 0.26 → 0.42 → 1.97 → 2.94 | 0.12 → 0.73 → 2.44 → 4.93 | 0.80 → 1.02 → 2.95 → 5.13 | 19.0 → 23.4 → 23.4 → 26.6 |
| d_a = 4, λ = 1 | 60 | 0.19 → 1.01 → 2.13 → 4.83 | 0.62 → 1.22 → 2.56 → 3.34 | 0.23 → 1.72 → 3.96 → 5.60 | 0.50 → 2.40 → 3.79 → 5.88 | 9.0 → 11.4 → 11.5 → 13.2 |
| d_a = 4, λ = 1 | 150 | 0.16 → 0.69 → 1.48 → 2.93 | 0.61 → 0.49 → 1.52 → 2.85 | 0.17 → 0.89 → 1.37 → 4.47 | 0.29 → 1.40 → 3.07 → 4.54 | 8.9 → 11.2 → 11.5 → 13.3 |
| held-back, λ = 1 *(fails screening; "outside")* | 60 | 0.07 → 0.59 → 1.50 → 6.70 | 0.10 → 1.06 → 3.12 → 6.79 | 0.23 → 1.66 → 3.48 → 7.12 | 0.80 → 2.53 → 3.54 → 8.54 | 6.0 → 11.6 → 14.5 → 13.8 |
| held-back, λ = 1 | 150 | 0.06 → 0.47 → 1.33 → 2.68 | 0.02 → 0.60 → 1.63 → 3.44 | 0.17 → 0.49 → 1.48 → 4.40 | 0.62 → 1.65 → 3.01 → 6.87 | 6.1 → 11.6 → 14.4 → 13.6 |

SEs are 0.03–0.6 s (1.1 for the held-back arm at d = 50, budget 60); see the appendix. Ours − PBO v2 and exact h − PBO v2, paired, in s (seeds favouring the first / second):

| arm | d | ours − PBO v2 @60 | @150 | exact h − PBO v2 @60 | @150 | exact h − ours @150 |
| --- | --- | --- | --- | --- | --- | --- |
| d_a = 1 | 10 | −0.10 ± 0.27 | +0.03 ± 0.12 | −0.62 ± 0.27 | −0.10 ± 0.12 | −0.13 ± 0.16 |
| d_a = 1 | 20 | −0.86 ± 0.57 (t = −1.5, 6/4) | −0.55 ± 0.32 (t = −1.7, 9/1) *unchecked* | **−1.29 ± 0.44** | −0.30 ± 0.39 | +0.25 ± 0.46 |
| d_a = 1 | 50 | **−1.06 ± 0.30 (t = −3.5, 9/1)** | **−0.86 ± 0.30 (t = −2.8, 9/1)** *unchecked* | **−0.99 ± 0.32** | −0.82 ± 0.48 | +0.05 ± 0.38 |
| d_a = 2 | 10 | −0.41 ± 0.34 | −0.14 ± 0.17 | −0.53 ± 0.37 | −0.17 ± 0.13 | −0.03 ± 0.14 |
| d_a = 2 | 20 | −0.34 ± 0.71 (4/6) | −0.02 ± 0.54 (4/6) | −1.17 ± 0.62 | −0.14 ± 0.60 | −0.11 ± 0.28 |
| d_a = 2 | 50 | **−1.41 ± 0.42 (t = −3.3, 9/1)** | −0.50 ± 0.55 (6/4) | **−1.45 ± 0.53** | **−1.20 ± 0.48** *unchecked* | −0.70 ± 0.43 |
| d_a = 4, λ = 2 | 20 | **−1.16 ± 0.26 (t = −4.4, 9/1)** | **−1.00 ± 0.39 (8/2)** *unchecked* | −0.76 ± 0.69 | −0.47 ± 0.36 | +0.53 ± 0.35 |
| d_a = 4, λ = 2 | 50 | −0.53 ± 0.59 | **−1.43 ± 0.53 (7/3)** *unchecked* | **−1.35 ± 0.55** | **−1.99 ± 0.29 (10/0)** | −0.56 ± 0.62 |
| d_a = 4, λ = 1 | 20 | **−1.82 ± 0.54 (9/1)** | +0.11 ± 0.39 (5/5) | **−1.39 ± 0.48** | +0.16 ± 0.47 | +0.05 ± 0.51 |
| d_a = 4, λ = 1 | 50 | −0.77 ± 0.47 | **−1.54 ± 0.47 (9/1)** | **−2.26 ± 0.48 (10/0)** | **−1.62 ± 0.52** | −0.08 ± 0.60 |
| held-back | 20 | **−1.98 ± 0.69 (8/2)** | −0.15 ± 0.56 | −0.35 ± 1.30 | +0.15 ± 0.73 | +0.30 ± 0.52 |
| held-back | 50 | −0.43 ± 1.42 | −1.72 ± 0.78 (t = −2.2, 8/2) *unchecked* | −0.33 ± 1.28 | −0.96 ± 1.10 | +0.76 ± 1.04 |

At d = 4 no arm separates ours from PBO v2 at 60 or 150 (−0.16 to +0.13 s; on d_a = 1 PBO v2 has the lower mean, 0.06 against 0.19 s at 150, t = +1.4).

Other E5 facts: with 10 d initial simulations (d = 20, 50) ours changes by −1.08 to +0.56 s at 150 against the default arm, 2 SE in one of ten cells (d_a = 2, d = 50: −1.08 ± 0.48); outcome-model RMSE (spread set) falls from 0.037 to 0.010 at d = 20 and from 0.043 to 0.018 at d = 50. Outcome duels asked by ours: 1.5–13.9 of 150 on average (one run asked 80). Median comparisons to ≤ 1 s, ours / PBO v2, with censored runs of 10: d_a = 1: 25 / 20 (d = 4), 50 / 40 (d = 10), censored / censored (5 / 7 censored at d = 20; 9 / 10 at d = 50); d_a = 2: 20 / 25, 50 / 65, censored (5 / 7), censored (10 / 10); d_a = 4, λ = 2: 30 / 40, 60 / 65, 100 / censored (3 / 8 censored; paired −45 ± 13 comparisons), censored (10 / 10). At d = 50 neither method reaches 1 s within 150 comparisons in any screened arm (one run of ours excepted).

## 3. Decision rules: literal, then corrected

### E1 — "the main claim survives if, on both E1 tasks, ours − PBO v2 < 0 with |mean| ≥ 2 SE at λ = 0 or λ = 1, and ours − BOPE < 0 at λ = 1"

| reading | RE37 | RE33 | verdict |
| --- | --- | --- | --- |
| literal | pass: λ = 0 gives −0.0039 ± 0.0018 (t = −2.13, p = 0.047); BOPE condition met (−0.1451, 20/20) | **fail**: λ = 0 +0.0017 ± 0.0010 (wrong sign), λ = 1 −0.0056 ± 0.0058 (t = −0.96); BOPE condition met (−0.3025, 20/20) | **FAIL** (needs both tasks) |
| two chances per task corrected (Bonferroni) | fail: p = 0.094 | fail | FAIL |
| screening-failing λ = 0 arms excluded | fail: λ = 1 gives −0.0016 ± 0.0015 (t = −1.08, p = 0.29) | fail (t = −0.96, p = 0.35) | **FAIL** |

The verdict does not change with the corrections; what changes is that RE37 no longer passes on its own. The half of the claim that concerns BOPE holds without qualification. Against the BoTorch reference PBO-EUBO, which the protocol's "better of the two PBOs" clause makes irrelevant here (PBO v2 is the better one in three of four cells), ours is ahead by 2.7–2.8 SE at λ = 1 on both tasks.

### E2 — "the dimension claim survives only if ours − PBO v2 becomes negative by ≥ 2 SE at some (d, N_S) and the exact-h ablation is better than PBO v2; if exact h is not better, no simulation budget can help"

| reading | RE37 | RE33 | verdict |
| --- | --- | --- | --- |
| literal | 2 of 8 cells ≤ −2 SE (d = 20 with 200 simulations: −1.52 ± 0.60 s, t = −2.5; d = 50 with 500: −1.35 ± 0.50, t = −2.7); exact h better in the mean at all three d, by 2 SE at d = 20 (−1.33 ± 0.61) | 3 of 8 cells (d = 20 with 200: −2.29 ± 0.34; d = 50: −1.53 ± 0.21 and, with 500, −1.74 ± 0.46); exact h better by 2 SE at d = 20, 50 (−2.03 ± 0.38, −1.69 ± 0.32, 10/10 seeds each) | **PASS** |
| Holm over the 16 chances (and over the 6 exact-h cells) | 0 cells (smallest adjusted p = 0.31); exact h 0 of 3 (p = 0.23) | 2 cells (adjusted p = 0.0008 and 0.0012); exact h 2 of 3 (p = 0.003 each) | **PASS on RE33 only** |

So the rule is met, and on one of the two tasks it is met beyond what sixteen chances explain. Two things the rule does not ask, and which decide how the result may be worded: (i) the separation is 1.5–2.3 s at a regret level of 2.6–5.9 s, i.e. ours is 20–47 % lower, not flat — ours rises from 2.05 to 5.85 s between d = 10 and d = 50 on RE33 and ends above the best cube corner there; (ii) at d = 10 there is no separation on either task at any simulation budget (−0.20 to −0.53 s, |t| ≤ 1.6). The rule's safeguard clause is not triggered: exact h does beat PBO v2 (in E2 on RE33, and in E5 in 11 of 30 lifted cells at 2 SE with none in the other direction).

### E5 — pre-registered predictions (notes/13, 0.1.10)

**P1** — "for d_a ∈ {1, 2} the regret of PBO v2 and PBO-EUBO at 60 and at 150 comparisons grows with d while that of ours stays roughly flat (within 2 SE of its d = 4 value), so that ours − PBO v2 ≤ −2 SE at d = 20 and d = 50".
- PBO's regret grows with d: **yes** (PBO v2 0.09 → 4.69 s and 0.20 → 4.82 s at 60; 0.06 → 4.02 and 0.14 → 3.65 at 150).
- Ours stays within 2 SE of its d = 4 value: **no, in every arm at every lifted d except one cell.** d_a = 1 at 150: 0.19 ± 0.10 → 0.49 → 1.10 → 3.15 ± 0.31 (z = +1.9, +3.5, +9.1 against the d = 4 value); d_a = 2 at 150: 0.13 → 0.53 → 1.76 → 3.14 (z = +5.6, +5.0, +8.0). The exact-h ablation grows the same way (0.36 → 3.20 and 0.18 → 2.45).
- Ours − PBO v2 ≤ −2 SE at d = 20 and d = 50: **3 of the 8 cells** (d_a = 1, d = 50 at both budgets; d_a = 2, d = 50 at 60 only); **0 of 4 at d = 20**. After Holm over the 8 cells none is below 0.05 (smallest adjusted p = 0.052).
- **P1 does not match the data.**

**Failure criterion** — "at d_a ∈ {1, 2} and d ∈ {20, 50}, ours − PBO v2 is within 2 SE of zero (or positive) at both 60 and 150 comparisons — and in particular if this is also true of the exact-h ablation".
- d = 20: **met for both d_a** (d_a = 1: −0.86 ± 0.57 and −0.55 ± 0.32; d_a = 2: −0.34 ± 0.71 and −0.02 ± 0.54). For exact h it is met at d_a = 2 (t = −1.9, −0.2) and not at d_a = 1 at 60 (−1.29 ± 0.44, t = −2.9).
- d = 50: **not met** (d_a = 1 separates at both budgets; d_a = 2 at 60 but not at 150).
- Read as written (all four cells), the criterion is not fully met, so E5 does not by its own rule kill the claim; read cell by cell, the claim fails at d = 20 and survives at d = 50 in the weak form "about 1 s lower regret than PBO v2", at d_a = 1. The pre-registered fallback wording "a separation at 150 but not at 60 → for budgets above about N" does not apply: where budgets differ (d_a = 2, d = 50) the separation is at 60 and gone at 150.

**P2** — "the gap is smaller or absent at d_a = 4 at the same λ". **Not matched.** At λ = 2 the d_a = 4 arm separates at least as often and as much as the d_a ∈ {1, 2} arms: d = 20, −1.16 ± 0.26 and −1.00 ± 0.39 (against −0.86, −0.55 for d_a = 1 and −0.34, −0.02 for d_a = 2); d = 50, −0.53 ± 0.59 and −1.43 ± 0.53 (against −1.06, −0.86 and −1.41, −0.50). Differences between arms (Welch, 10 seeds each): −0.89 to +0.97 s, largest |t| = 1.5; six of eight have the sign opposite to the prediction. The held-back arm ("outside the condition", fails screening) also separates in two cells (−1.98 ± 0.69 at d = 20, budget 60; −1.72 ± 0.78 at d = 50, budget 150). With the review's correction for the confound (d_a = 2 has an eight times smaller cost of ignoring a, so compare d_a = 1 with d_a = 4 only): differences +0.30, +0.44, −0.54, +0.56 s, |t| ≤ 0.9. **No dependence of the gap on d_a in either reading; the verdict does not change.** With 10 seeds a d_a effect below about 1.3 s is not excluded.

**P3** — "the exact-h ablation is at least as good as ours". **Matched as a tie.** Over the 40 E5 cells exact h − ours averages −0.01 s (lifted cells −0.05 s), has a non-positive mean in 18, and reaches 2 SE in 2 (favouring exact h) and 1 (favouring ours). So no simulation budget can be expected to move ours by more than its SE on these tasks, which the 10 d arms confirm (2 SE in 1 of 10 cells).

**"Does exact h beat preference-only BO anywhere?"** Yes: 11 of the 30 lifted E5 cells at 2 SE, 27 of 30 in the mean, 0 in the other direction; strongest at d = 50 (d_a = 4, λ = 2, at 150: −1.99 ± 0.29 s, 10/10 seeds). At d = 4 it does not (−0.15 to +0.44 s; on d_a = 4, λ = 2 PBO v2 is ahead by 2.4 SE at 150: +0.15 ± 0.06 s).

## 4. Direct answers

**(a) Does ours beat BOPE?** Yes wherever a matters, by almost the whole cost of ignoring it. In all 34 cells with a floor of at least 3 s ours has the lower regret in every seed, except 2 of 420 seed-cells (9/10 seeds in two lifted d = 20 cells of E5; the 34 cells are not all independent, see section 1). Native d: 91–99 % of BOPE's regret is removed (E1 λ = 1: −8.82 ± 0.09 s of 9.03 on RE37, −11.22 ± 0.18 s of 11.71 on RE33, 20 seeds each). Lifted: 65–97 % (worst: RE37 d = 50, budget 60, −8.58 ± 1.36 s of 13.22). PBO v2 does the same (RE37 λ = 1: −8.72 s; RE33: −11.01 s), so this is evidence for comparing designs at all, not for the simulator. **Where a is absent BOPE is better:** λ = 0, RE37: +0.0018 ± 0.0007 (+0.11 s, t = +2.5, 20 seeds; fails screening), RE33 +0.06 ± 0.05 s.

**(b) Does ours beat matched preference-only BO?** Confirmatory: not at the pre-stated metric on native tasks (E1, λ = 1: −0.10 ± 0.09 s and −0.21 ± 0.21 s, 20 seeds; E3 at 120 comparisons: −0.07 to +0.09 s). On lifted tasks yes on RE33 at d = 20–50 (−1.5 to −2.3 s of 5–7 s, 10/10 seeds, surviving correction) and in three of eight pre-registered E5 cells at d = 50 (about −1 s of 4–5 s, 9/10 seeds; adjusted p = 0.05–0.12). Exploratory: a head start at 20–30 comparisons on five of the six native E3 cells (−0.6 to −3.3 s at 20), and in comparisons saved to reach ≤ 3 s: ours earlier by 2 SE in 13 of 36 cells and never later (mean of the paired means −11.6 comparisons; largest −29 ± 6 on RE37 lifted d = 20); to ≤ 1 s: 6 of 36 cells earlier by 2 SE (typically 6–16 comparisons at d = 4; −45 ± 13 at d_a = 4, λ = 2, d = 20), 1 later. **Cells where PBO v2 beats ours:** at the final budget, none at 2 SE in any of the 36 cells; before that, the first 5–10 comparisons on lifted tasks (+2.8 to +5.4 s at 5 comparisons, up to 10/10 seeds), RE33 at λ = 0 in comparisons to ≤ 1 s (+3.8 ± 1.5; fails screening), and isolated checkpoints (13 of 564 cell-checkpoints at ≥ 2 SE against 136 for ours; e.g. held-back d = 20 at 30 comparisons, +2.10 ± 0.95 s, 9/10 seeds). Reminder from the review: β = 1 is PBO v2's best setting, so this comparison is the one least favourable to ours.

**(c) Do outcome duels help?** No. Ours − sim+design at the final budget: 1 of 54 cells at 2 SE (RE33 lifted d = 50 with 500 simulations, −0.99 ± 0.36 s; Holm p = 1.0), mean negative in 29 of 54. Over all checkpoints sim+design is ahead by 2 SE more often than ours (55 against 33 of 780). At no cost ratio up to 8 does ours do better at equal cost-weighted effort beyond what 56 looks produce (2 cells for, 6 against). The rule asks 2 outcome duels of 60 at equal cost; forcing more by price costs up to 3.4 s in mid-run.

**(d) Does more simulation help on lifted problems?** Not resolvably. E2, ours with 10 d or 30 d initial simulations against the default: −0.02 to −1.39 s at 60 comparisons, negative in 10 of 10 cells, 2 SE in one (RE33 d = 20 with 200: −1.39 ± 0.50, and not with 600: −0.33 ± 0.92); exact h against ours −1.13 to 0.00 s, 2 SE in none. Together: favourable sign in 15 of 16, mean −0.35 s, Holm p = 0.34. E5 at 150: 1 of 10 cells. The outcome model gets 2.5–10 times more accurate over that range and BOPE does not improve at all (−1.03 to +0.70 s). Consistent with a real effect of a few tenths of s; the data cannot establish it.

**(e) The working hypothesis** "the simulator removes the cost of learning the measured part; the number of design comparisons is then set by the unmeasured part".
- *For the first half (confirmatory, E2/E5):* exact h and the learned outcome model give the same regret (−0.01 s over 40 cells), and a tenfold change in outcome-model error moves regret by less than its SE — the measured part is not what limits the method. *Exploratory:* the head start over PBO v2 at 20–30 comparisons.
- *Against the second half (confirmatory, E5):* with the measured part known exactly and the unmeasured part depending on one coordinate, regret at 150 comparisons still rises from 0.36 to 3.20 s between d = 4 and d = 50, and no run reaches 1 s at d = 50; the prediction that followed from the hypothesis (P2: the advantage shrinks when a depends on more coordinates or is not low-dimensional) is not matched. In these runs the comparisons needed track d, not d_a. The logged correlation between the estimated and the true a at 150 comparisons falls only mildly (d_a = 1: 0.81 → 0.64 from d = 4 to 50), so what degrades may be locating the optimum rather than fitting a; the logs do not separate the two.
- *Caveats:* each d is a different task (the optimum and the cost of ignoring a change with the lift); one problem (RE37) in E5; 10 seeds; d_a arms confounded as described. The hypothesis is contradicted in its strong form (comparisons set by d_a alone); the weak form (the simulator is worth about 1–2 s, or 10–30 comparisons, at d ≥ 20) is supported on RE33 and suggested on RE37.

## 5. Claims

**Supported at conventional strength**
1. Ours beats BOPE whenever ignoring a costs ≥ 3 s: −8.82 ± 0.09 s on RE37, 20/20 seeds (418 of 420 seed-cells over the 34 cells).
2. Ours beats the BoTorch reference PBO-EUBO at 60–150 comparisons on native tasks: −0.73 ± 0.26 s (RE37) and −0.69 ± 0.26 s (RE33), 15/5 seeds each; |t| ≥ 2 in all six E3 cells at 120.
3. On lifted RE33 at d = 20–50 ours beats matched PBO v2: −1.53 ± 0.21 s at d = 50, 10/10 seeds, Holm p = 0.0008 over 16 cells.
4. The exact outcome model is no better than the learned one: −0.01 s averaged over 40 E5 cells.
5. Ours reaches moderate accuracy (≤ 3 s) sooner than PBO v2 or equally soon, never later: 13 of 36 cells at 2 SE, 0 against (exploratory).

**Contradicted**
1. "Our regret stays flat in d while PBO's grows" (P1): 0.19 → 3.15 s from d = 4 to 50 at d_a = 1, z = +9.1.
2. "The advantage is tied to a low-dimensional unmeasured part" (P2): gap at d_a = 4 −1.00 ± 0.39 s against −0.55 ± 0.32 (d_a = 1) and −0.02 ± 0.54 (d_a = 2) at d = 20, budget 150.
3. "Outcome comparisons make the method efficient": 1 of 54 cells at 2 SE; +3.38 ± 0.69 s at 20 comparisons when c_D = 8 forces them (RE33).
4. "Ours beats matched preference-only BO on the screened native tasks at 60 comparisons" (E1 rule): −0.0016 ± 0.0015 and −0.0056 ± 0.0058, 20 seeds.
5. "Ours wins or ties everywhere": BOPE is better at λ = 0 on RE37, +0.11 ± 0.05 s (20 seeds; arm fails screening).

**Cannot be decided by these data**
1. Whether ours beats PBO v2 on lifted RE37: E2 −1.11 ± 0.63 s at d = 20 (unadjusted p = 0.02–0.03 in the two best cells, adjusted 0.31); E5 d = 50, d_a = 1 −1.06 ± 0.30 s (adjusted p = 0.052) — and these are the cells with unequal iteration-limit exposure that I could not recheck.
2. Whether more simulations help: −0.35 s on average, Holm p = 0.34.
3. Whether the advantage over PBO v2 depends on d_a at all: differences between arms within ± 1 s, |t| ≤ 1.5.
4. Whether the early head start on native tasks is general: 2 SE at 20 comparisons on RE37 (−1.41 ± 0.49 s), not on RE33 (−1.22 ± 0.85 s).
5. Anything about BOPE with 600 initial simulations (7 of 10 seeds).

**Flags** — not bugs: shared runs between E1, E3 and E4; identical ours / sim+design trajectories when no outcome duel is asked; one coincidental identical run across noise levels. Worth fixing before further runs: self-duels (54 of 150 comparisons in one PBO v2 run); `maxiter`; the lifted "floor" should be reported as BOPE's observed regret (on the d_a = 2 lifted tasks BOPE ends at 6–11.5 s against a cached "floor" of 3.7–3.9 s). Not done here: any rerun; the audit gate.

## Appendix — every cell
