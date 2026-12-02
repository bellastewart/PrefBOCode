# 38 — Adversarial review of notes/37 (named baselines: Theiner AR1, BOAP) (2026-11-30)

Reviewer: independent. My aim was to refute notes/37, not to confirm it. I recomputed the numbers with my own scripts. They read
the result JSONs directly and do not use `analyse_named.py`, summarize_v2, compact_tables or cost_table. The scripts are in the
session scratchpad: `load.py`, `an.py`, `nat.py`, `ho.py`, `acc.py`, `misc.py`, `boap*.py`.

Data: the state of `suite_named` as of this review, which holds 453/480 `theiner_ar1_trueg` runs. The reruns had not landed yet.
`v5_named` has 1,840 runs. Comparison arms: suite_breadth, v5_heldout_knownS, v5_heldout_knownS_baselines and
v5_K7_residual_knownS, with 230 or 480 runs each.

I did not edit the analysis, the paper or the code.

## Findings

**1. OK — pairing and regret definition.**
- I paired runs by (`task_key`, seed) and found 650 distinct keys: 480 native + 230 held-out − 60 overlap.
- For every key, `u_opt`, `noise_scale_s` and the dimension D are identical across all arms and all code versions
  (584c…, e450…, 2def…). I found 0 inconsistent keys.
- `regret = u_opt − U_rec` and `regret_gh + regret_a = regret` hold to 9e-16 on a sample of 2,770 checkpoints from all
  directories.
- Every arm has checkpoints at n_human = 10…100. Filename method and seed match the JSON contents in every file.
- The 60 duplicated native-cell runs are identical across the two directories.
- Budgets match. At d = 50 the named arms and `residual_two_phase_trueg_knownS` all use 152 simulations and 100 human queries.
  `ours_v3_knownS` uses ≤ 152 simulations and 100 queries.

**2. OK — every headline number reproduces.** Native R100/R20 D_p per problem, the pooled values, and the N1–N3 counts all match
to two decimals. So do:
- held-out D per d-level and per problem;
- the d = 50 problem t-intervals;
- Theiner told S minus the hybrid (+2.04 ± 0.18 with the true g; −0.22 ± 0.12 with the linear guess);
- the BOAP regret range of 4.32–48.34;
- the 27 FAILED lines in `named_A.log`: 26 on RE41 (16 target_then_min, 10 priority) and 1 on RE33, all `theiner_ar1_trueg`,
  plus the Slurm oom_kill line;
- the trace-acceptance counts for `theiner_ar1_knownS_trueg` at d = 50: 30/50 fail, A3 25, A1 22.

**3. OK — the verdicts match the pre-registration wording (notes/32 §7).**
- Units (s), the D_p definition, the thresholds (0.3 / 0.5 / 3 / 5 / 1 / 2 s), the "ours" arms and the pooling sets are as
  pre-registered.
- No test was swapped. The added problem-level CIs and seed SEs are extra reporting, not replacement criteria.
- N1a NOT MET, N1b MET (5/8), N2 MET, N3a/b/c MET, H1a/H1b MET on the point estimate, H2 MET.
- Neither "would count against ours" trigger fired.
- One caveat: H1 is evaluated on an arm that notes/32 §4/§9 released "only on the manager's decision" because it failed
  acceptance. Note 37 says this.

**4. OK (with a caveat) — the missing-not-at-random problem cannot flip any verdict.**
- N1a cannot reach 5/8 even if RE41 became a tie. Without RE41 it is 0/7 problems with |D_p| < 0.3.
- N2 and N3 do not involve the killed arm.
- N1b would flip only if RE41's R20 D_p rose above −0.5. That needs the killed seeds to average D20 > +2.38 (I confirmed note
  37's +2.3). This is implausible:
  - the surviving seeds of the same tasks give −0.26 (priority) and −3.23 (target_then_min);
  - `theiner_ar1_lin`, which has the same low-fidelity phase, is ahead of ours at R20 on exactly the killed seeds
    (2.85 vs 3.75 and 4.60 vs 6.09).
- The "counts against" triggers need Theiner ahead on ≥ 4 problems. That cannot happen.
- Caveat: N1b is fragile for reasons other than the missing runs. It is exactly 5/8, and RE37 (−0.72 ± 0.43 seed SE) is only
  1.7 SE past the threshold.
- Direction: the OOM-killed runs are the slowest and largest. If they are also the worse runs, the surviving RE41 R100
  (+0.27) flatters Theiner.

**5. CONFIRMED-ERROR — the paper text counts "ahead" and "behind" with two different rules.**
- At R20 it says Theiner is "ahead on 8 of 8". That is a sign count: 3 of the 8 are noise.
  - RE61 −0.02 ± 0.28, ahead on 10/20 seeds;
  - RE21 −0.27 ± 0.33, ahead on 10/20 seeds;
  - RE33 −0.28 ± 0.20.
- At R100 it says "behind on 7 of 8". That uses the ≥ 0.3 threshold. By sign, Theiner is behind on 8/8, since RE41 is +0.27.
- Fix: use the pre-registered thresholds in both places:
  - "ahead by ≥ 0.5 at 20 comparisons on 5 of 8 problems (level on the rest)";
  - "behind by ≥ 0.3 at 100 on 7 of 8 (and on the 8th, RE41, by +0.27 on partial seeds)".

**6. CONFIRMED-ERROR — "rank-GP correlation 0.78–0.94" misrepresents plain BOAP in high dimension.**
- 0.78–0.79 is the mean over all plain-BOAP runs, and 540 of those are native.
- Without S, the mean correlation is 0.72–0.73 at d = 10, 0.64–0.65 at d = 20 and **0.51 at d = 50** (minimum 0.06).
- So "not because it fails to learn a" is false for plain BOAP at d ≥ 20.
- The claim the data does support is cleaner: told S, BOAP's rank GP tracks a at r = 0.92–0.94 at every d (minimum 0.83), yet
  it ends 16.8–17.1 s behind at d = 50 and is no better than plain BOAP (N3c).
- Rewrite the sentence around the told-S arm.

**7. CONFIRMED-ERROR (minor, note only) — notes/37 §6 says the A3 defect is "concentrated exactly on RE41/RE42 … and RE35".**
- RE35 has 6 failing runs. Only one of them (seed 2) fails A3. The others fail A1 (far duels), and seed 8 also fails A6.
- A3 failures by problem: RE41 10, RE42 10, RE61 3, RE34 1, RE35 1.
- Correct the note to "RE41/RE42".

**8. CONCERN — the paper attributes all 30 acceptance failures to one mechanism.**
The text says "30 of its 50 runs fail the trace acceptance test … (EUBO repeats a near-tie whose uncertainty is low-fidelity
variance …)". The breakdown does not support that:
- A3 (repeated pair) accounts for only 25 of the 30.
- 4 runs fail on A1 alone. notes/32 §4 and limitation 4 already call A1 "partly mis-specified for EUBO at d = 50".
- The "low-fidelity variance" part was diagnosed on 2 development runs. It is not verified on the suite runs: the split of
  u_D into c²·v_lf and the δ-variance is not logged.
- What the suite logs do show is the near-tie part: median |μ_diff|/u_D over the last 50 rounds is 0.10.
- I also tested a stronger hypothesis and refuted it: that the repeated pairs are pairs with identical x_S, where the
  difference in δ has zero variance under known S. Only about 10 % are.

Suggested wording: "30 of its 50 runs there fail the pre-written trace test, 25 of them because EUBO keeps re-asking a near-tied
pair (on development runs, one whose uncertainty was low-fidelity variance that comparisons cannot reduce)".

**9. CONCERN — "run as published" is too strong for the d = 50 Theiner result.**
`theiner_ar1_knownS_*` is our extension: the δ kernel acts on x_S only, which the paper does not have. Several other choices are
also ours, and each could change how often EUBO repeats:
- MAP hyperparameters, with an EP latent posterior instead of NUTS. NUTS would integrate over c and the lengthscales.
- The prior on c, which scales the low-fidelity variance inside EUBO by c².
- BoTorch outcome-GP defaults for the low-fidelity GP at 152 points in 50 dimensions.
- 152 simulations against the paper's 100 low-fidelity episodes in a low-dimensional problem.

The code is otherwise faithful:
- The reparametrisation c = 1/(√2 σ_n) is exact.
- EUBO uses the full g_hf variance c²v_lf + var δ, which follows from the model.
- The two phases, IPV/EI 80/20, the recommendation rule and the probit likelihood all match the paper.
- I found no defect that would make Theiner look worse by mistake. Proxies are refit after each simulation, then frozen by
  design. Budgets are matched. The hint is used.

Still, the acceptance failure cannot be put on the published model alone. The paper should say "our reimplementation, extended
with the told-S kernel, at a setting the paper did not test". Note 37's own text ("report it as run, not as validated") is the
right register. Its §8 phrase "run as published, with that diagnosis" is not.

**10. OK (with corrections to the explanation) — BOAP told S being bit-identical to plain BOAP is legitimate, not a bug.**
I checked whole traces, not only R100.

| | identical R100 | identical query sequence | same recommendation, different trace |
| --- | --- | --- | --- |
| `_lin` | 197/230 | 175 | 22 |
| `_trueg` | 147/230 | 122 | 25 |

Note 37's explanation, "model selection picks arm f", is incomplete. There are three causes:
- **(a) By construction on one cell.** On RE61 native, D = 3 and S = {0, 1, 2}, so S is every coordinate. All 10 runs per arm
  are identical, and the same holds for Theiner told S vs plain (10/10 for both proxies). Count this cell out of any "told S
  changes nothing" statement.
- **(b) Arm h is often chosen, but the proposal is the same.** In 90 identical-trace runs per proxy, arm h was chosen in some
  iterations. When it is chosen, α sits at its upper bound of 2 (median). The ω feature is then nearly ignored, and the shared
  Thompson draw has the same argmax.
- **(c) The same final pick.** The best observed design is reached before the traces diverge, or is the same anyway.

All three follow from BOAP's structure here. The measured objective (the proxy) does not contain a, so the a-feature cannot
help predict it, and BOAP's model selection correctly ignores it.

The consequence is that **in this adaptation BOAP reduces to Thompson-sampling BO on the proxy**, and BOAP's own mechanism never
engages. The "faithful reimplementation" wording should reflect this (see finding 11).

**11. CONCERN — "Faithful reimplementations" overstates the BOAP arm.**
- The measured objective is replaced by a proxy. The abstract property is, by construction, uninformative about that proxy.
  The method then reduces to plain BO on the proxy (finding 10).
- It is a faithful implementation of BOAP's algorithm on an adapted problem where BOAP's premise does not hold.
- Use "reimplementations (BOAP adapted: …)", or keep the parenthetical but drop "Faithful" for BOAP.

**12. CONCERN — the proposed text drops the problem-level interval that note 37 §8 says must accompany H1.**
- "1.77 ± 0.17 … (10 of 10 seeds; 4 of 5 problems)" is a seed SE with the 5 problems held fixed.
- With problems as units, the 95 % CI is [−0.40, +3.94]. Note 37 §8 itself says to state this.
- Add: "(with problems as units the 95 % interval, −0.40 to 3.94, includes zero)".

**13. CONCERN (minor) — "at least 10.6 behind ours pooled at every d" is ambiguous.**
- The same sentence also covers the 24 small-problem tasks. There, `boap_trueg` is +10.12 ± 0.54 pooled over the 8 problems.
- 10.59 is the minimum over the held-out d-levels only.
- Write "at least 10.1 behind ours pooled over the small problems and at least 10.6 at every d of the held-out cells".
- Also, on the held-out cells "ours" is `ours_v3_knownS`, which is told S, while plain BOAP is not told S. This is harmless,
  because told-S BOAP is no better, but cite the told-S arms for the held-out claim.

**14. OK — the remaining claims in the proposed text.**
These are literally supported at d = 50:
- 2.04 ± 0.18 behind the hybrid with the same information: the same 152 simulations, 100 comparisons, S and true g.
- With the linear guess: RE41 11.35 = 11.09 + 0.27, and RE42 4.28, the same failure mode as the hybrid with that proxy (14.40,
  4.12).
- The BOAP range 4.3–48.3.
- The 27/480 OOM count, with 26 on RE41.

Prefix the linear-guess sentence with "At d = 50" so that it is not read as a small-problem result. Update the OOM count when the
reruns land.

**15. OK — things the paper should NOT say. I agree with note 37 §8 and add four.**
- Do not say Theiner fails *because* of low-fidelity variance on the suite runs. That is a development diagnosis (finding 8).
- Do not say BOAP "learns a well but cannot use it" without "told S" (finding 6).
- Do not say "telling S changes nothing" for BOAP as if it were evidence about S. It is structural, and on RE61 native it holds
  by construction (finding 10).
- Do not call the d = 50 Theiner failure a property of the published method alone (finding 9).

Note 37's other prohibitions also stand:
- not "beaten in every setting";
- not "direct elicitation fails";
- not H1 without the acceptance caveat;
- not that the named baselines are the strongest competitors, since the oracle hybrid is −0.27 ± 0.07, ahead of ours.

## Bottom line

**Note 37's conclusions stand.** Every number reproduced, the pairing is correct, and every verdict matches the pre-registered
wording. The missing-not-at-random runs cannot flip any verdict. I found no implementation defect that would make Theiner or
BOAP look worse by mistake.

**The proposed paper text should not be used as is.** It is usable with these corrections:
- consistent counting rules for "ahead" and "behind" (finding 5);
- rewrite the BOAP rank-GP clause around the told-S arm (finding 6);
- give the acceptance failure counts by criterion, and mark the low-fidelity variance explanation as a development diagnosis
  (finding 8);
- "our reimplementation extended with a told-S kernel", not "as published" (finding 9);
- "adapted" rather than "faithful" for BOAP, and state that BOAP reduces to BO on the proxy (findings 10 and 11);
- add the problem-level CI for the 1.77 (finding 12);
- fix the "10.6 at every d" scope (finding 13);
- "At d = 50" on the linear-guess sentence (finding 14).

Separately, correct note 37 §6 on RE35 (finding 7). Once the 27 reruns land, refresh the native Theiner numbers and the OOM
clause.
