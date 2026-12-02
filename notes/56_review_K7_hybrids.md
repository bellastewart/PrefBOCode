# 56 — Adversarial review of K7 (told-S proxy-plus-residual hybrids) and the paper's statements about them

Date: 2026-12-01. Reviewer: independent agent. No edits to paper, code or results; no runs other than a read-only
rescoring from a scratch copy of the frozen snapshot; no external contact.

Inputs read: `notes/21_baselines.md` R3.1–R3.8 (arm definitions, predictions K-a…K-e, validation, K7 task file),
`notes/31` (rows on the not-told-S residual arms), `notes/35` E21/E40; `paper/icml/sections/{01,04,05,07,app_experiments,app_table_family}.tex`.
Code: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines3/pmpbo/methods/{baselines.py,baselines3.py}`, `task.py`.
Own scripts (scratchpad, not in the repo): `k7.py` (loads every JSON, reconciliation, pairing, settings), `k7b.py`
(numbers), `rescore.py` (recomputes U(x_rec), U(x_opt) from a copy of the snapshot). Regret is in noise scales
(`final.regret / noise_scale_s`), pooled = mean over the five problems within seed, SE over 10 seeds.

## 1. Reconciliation and pairing — OK

- `v5_K7_residual_knownS`: 460 JSONs = 2 arms × 23 cells × seeds 0–9; none missing, none unreadable; method name, seed
  and budget (100) in each file agree with its filename. Every K7 cell is one of the 23 cells of `v5_heldout_knownS`.
- All 460 have `code_version a7c52214b133bf5b` (the frozen `v2_584c521_baselines3`, as notes/21 R3.8 states);
  `fit_failures = 0`, `acq_failures = 0` in all.
- Pairing with `ours_v3_knownS` (same cell, same seed): `task`, `task_key`, `u_opt`, `noise_scale_s`, `x_opt` and
  `refs` identical in 460/460. First simulated design identical (common Sobol seed).
- Last checkpoint is at n_human = 100 and equals `final` in every file.
- Rescoring (d = 50, all 100 K7 runs) with the snapshot's own `Task.U`: |U(x_rec) − U_rec| = 0, |u_opt − U(x_opt)| = 0,
  regret reproduced exactly.

## 2. Implementation — OK (with two descriptive caveats)

- **Hint used as claimed.** `_PProxy._sel()` returns `task.cfg.a_coords` when `ka_known_S`; the logged
  `residual_dims` is `[0, 1, 2]` in 230/230 runs of each arm. The residual GP sees only x_S; the proxy term sees ĥ(x) over all d.
- **True-g arm really gets the true g.** `ResidualEngine.__init__`: `self.p = self.task.g if proxy == "trueg"`; the
  logged `proxy_uses_true_g` is True in 230/230 and False for `_lin`. g is applied to the GP mean of the same normalised
  outcomes the task's U uses. Note: it also uses the true g to place 20 % of its simulations (qLogNEI on g(ĥ)), so it is
  oracle-guided in simulation as well as in the model — consistent with the "oracle" label.
- **Guessed g fixed in advance.** `p_linear` = equal-weight mean of the normalised outcomes, defined in round 1
  (public scalarisation), unchanged since; predictions K-a/K-c written in R3.4 before the held-out run and reinstated
  verbatim before K7; notes/21 R3.8 states nothing under the held-out/K6 directories was read.
- **Budgets.** Hybrids: N_S = 152, N_O = 0, N_D = 100 in all 50 d = 50 runs of each arm. Ours at d = 50: N_S 137–152
  (≤ 152), N_O 7–37, N_D 63–93, total human = 100. Human budgets matched; the hybrids get ≥ ours' simulations (favours them).
- Caveat (descriptive): §4 says the hybrids "differ only in where the trade-off comes from". They also differ in the
  simulation schedule (all 152 up front, 80 % Sobol + 20 % EI on the proxy), in the model (point-estimate scale c on a
  scalar proxy vs. our joint model) and, for the not-told-S arms, in the search (v2 pool, older code `86f912d7d92840dd`).
  The second sentence already says "all simulations come first"; the table caption discloses the older search.

## 3. Numbers quoted by the paper — all reproduced

| Quantity (d = 50, told S unless stated) | Paper | Recomputed |
| --- | --- | --- |
| Table 9 per-problem means ± SE (all six columns) | as printed | identical to 2 d.p. |
| Pooled: ours / true-g proxy / guessed proxy / PM-PBO-SD | 0.63 / 0.36 / 3.85 / – | 0.628 / 0.357 / 3.850 / 0.651 |
| ours − true-g, paired | 0.27 ± 0.07 | +0.271 ± 0.073 (9/10 seeds; Wilcoxon p = 0.004; problems as units 95 % CI 0.17–0.37) |
| ours − true-g per problem ("0.19–0.40") | 0.19–0.40 | RE34 0.40, RE35 0.25, RE41 0.19, RE42 0.28, RE61 0.23 |
| guessed: RE34 / RE35 / RE61; RE41; RE42 | 0.11 / 0.22 / 0.40; 14.4; 4.1 | 0.11 / 0.22 / 0.40; 14.40; 4.12 |
| RE41 guessed split g∘h / a | 14.28 / – | 14.28 / 0.12 (RE42: 4.02 / 0.10) |
| K-a (true-g within 0.5 of ours on ≥ 4/5) | held, better on 5/5 | held: |Δ| ≤ 0.40 on 5/5, all in its favour |
| K-c (guessed ≥ 1 worse on ≥ 4/5) | refuted, 2/5 | refuted: RE41 +14.10, RE42 +2.74; others −0.50, −0.19, −0.05 |
| Not told S: guessed / true-g / ours_v3 | 2.59 / 2.14 / 3.83 | 2.590 / 2.144 / 3.829 |
| ours_v3 − hybrid, not told S | 1.24 and 1.69, 10/10 | +1.240 ± 0.150 and +1.685 ± 0.194, 10/10 each; ours behind on 5/5 problems for both |

## 4. Findings

### F1 — CONFIRMED-ERROR: "the hybrid is best of all on RE34, RE35 and RE61" (05_experiments.tex §Hybrids)
With the guessed proxy it is best on RE34 only. On RE35 (0.22) and RE61 (0.40) the true-g arm is lower (0.16, 0.21).
It is the best **non-oracle** arm on all three (also against BtR-40 and the Theiner extension). On RE61 it is level with
ours (0.40 ± 0.14 vs 0.44 ± 0.07; paired +0.05 ± 0.15, 7/10, p = 0.43); on RE35 the gap to ours (0.19 ± 0.12) is not
significant (p = 0.16); only RE34 (0.50 ± 0.19, 9/10, p = 0.004) is.

Corrected sentence:
> With a \emph{guessed} linear trade-off, the hybrid is the best arm without oracle information on RE34, RE35 and RE61
> ($0.11$, $0.22$, $0.40$; clearly ahead of ours only on RE34, level on RE61) but fails badly on RE41 ($14.4$) and RE42 ($4.1$).

### F2 — CONCERN: "beat ours on all five problems" (true-g oracle)
True as means (5/5) and pooled (0.27 ± 0.07, 9/10 seeds, p = 0.004; problems as units CI 0.17–0.37). Per problem it
is nominal on three: Wilcoxon p = 0.084 (RE34), 0.19 (RE41), 0.084 (RE61); 7–9 of 10 seeds. Corrected sentence:
> With the \emph{true} trade-off, an oracle reference, they are ahead of ours on all five problems, by $0.19$--$0.40$
> ($0.36$ against $0.63$ pooled; paired $0.27\pm0.07$, 9 of 10 seeds; individually significant on two of the five);
> this is the price of having to learn the trade-off.

### F3 — CONCERN: "a residual on $x_\Ss$ cannot correct a wrong proxy" — slightly too general
The residual can correct proxy error that varies along x_S; what it cannot correct is error along the other 47
variables, which is where the RE41/RE42 deficit sits (g∘h 14.28 of 14.40; 4.02 of 4.12). Suggested:
> The failure is in the measured part ($14.28$ of $14.40$ on RE41, $4.02$ of $4.12$ on RE42): a residual on $x_\Ss$
> cannot correct a proxy whose error varies along the other variables.

### F4 — CONCERN (minor, selective reporting): pre-registered K-e for the true-g arm omitted
K7 also tested K-e for `_trueg_knownS` (d = 50 within 0.5 of native on ≥ 4/5). It **held**, 4/5: |Δ| = 0.11, 0.45, 0.00,
0.96 (RE42 fails), 0.11. Also "Of three predictions written before these runs" counts K-b, which K6 tested, not K7.
Suggested replacement:
> Of the predictions written before these runs (each for $\ge4$ of 5 problems), two held (the true-trade-off hybrid is
> within $0.5$ of ours, better on all 5; and its regret at $d=50$ is within $0.5$ of native $d$, 4 of 5, not RE42) and one
> was refuted (the guessed hybrid is $\ge1$ worse on only 2 of 5); the BtR prediction (K6) was also refuted (2 of 5).
Add the K-e row to Table (app predictions): "Proxy with true g, told S, flat in d (|d=50 − native| < 0.5 on ≥4/5) & held & 4/5 (not RE42, 0.96)".

### F5 — CONCERN (intro balance): "fail on two of five problems with a guessed one"
Accurate, but the reader is not told that on the other three the guessed hybrid is at or ahead of ours. Suggested:
> Hybrids with a fixed trade-off beat ours given the true one (an oracle, by $0.27$ pooled); with a guessed one they fail
> badly on two of five problems and are level with or ahead of ours on the other three; without the hint, they beat ours.

### F6 — CONCERN (descriptive, §4): "differ only in where the trade-off comes from" — see §2 caveat. Suggested:
> Simpler methods use the same simulator, design comparisons on $\Ss$ and (told $\Ss$) the same search, and differ
> mainly in where the trade-off comes from:

### F7 — OK: not-told-S statements
"without the hint, they beat ours" / "by 1.24 and 1.69 (10 of 10 seeds each)" reproduce; ours is behind on every
problem in both comparisons. The not-told-S hybrids use the older v2 pool search (disclosed), which, if anything, handicaps them.

### F8 — Status label
After this review the labels "not yet adversarially reviewed" (05_experiments §Hybrids last sentence; app_table_family
caption; app_experiments Disclosure (6); 05 §Baselines "Each baseline except the told-S proxy arms…") can be replaced by:
> These arms were reviewed adversarially after the run (pairing, implementation and every quoted number reproduced from
> the raw logs; notes/56); they were not reviewed for fairness before it.
(Keep Disclosure (6) for the 40-comparison BtR arm, which this review did not cover.)

## 5. PM-PBO-SD (no outcome comparisons) against the hybrids — same picture

`sim_design_composite_v3_knownS` (told S) / `sim_design_composite_v3` (not told S), d = 50, 10 seeds:

| comparison | pooled difference (SD − hybrid) | seeds SD worse | per problem |
| --- | --- | --- | --- |
| told S, true-g | +0.293 ± 0.060 (0.651 vs 0.357), p = 0.002 | 10/10 | +0.24 to +0.41, SD worse on 5/5 (p 0.010–0.084) |
| told S, guessed | −3.199 ± 0.056 | 0/10 | SD worse on RE34 (+0.38), RE35 (+0.18), RE61 (+0.23); better on RE41 (−14.02), RE42 (−2.76) |
| not told S, true-g | +2.230 ± 0.266 (4.374 vs 2.144) | 10/10 | worse on 5/5 |
| not told S, guessed | +1.784 ± 0.220 (4.374 vs 2.590) | 10/10 | worse on 5/5 |
| ours − SD, told S | −0.023 ± 0.083 | 4/10 | — |

So PM-PBO-SD compares to the hybrids exactly as ours does (behind the oracle by ~0.29, behind the guessed proxy on the
three problems where it is good, far ahead on RE41/RE42), and without the hint it loses to both hybrids by more
(1.78, 2.23) than ours does (1.24, 1.69). If the paper adds a sentence:
> \oursSD\ compares the same way: $0.29\pm0.06$ behind the true-trade-off hybrid told $\Ss$ (10 of 10 seeds), and,
> not told $\Ss$, $1.78$ and $2.23$ behind the two hybrids (10 of 10 each).

## 6. Not refuted

No pairing, budget, information-access or scoring error. The oracle arm is given exactly the true g (and uses it also to
place simulations); the guessed g was fixed before any held-out result; the residual is on x_S only. Anytime (pooled,
d = 50): at 20 comparisons true-g 1.68, guessed 5.55, ours 7.89, SD 8.05 — consistent with the paper's "behind for 10–20 comparisons".
