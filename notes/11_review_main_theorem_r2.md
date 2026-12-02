# 11 — Second-round referee report on `paper/main_theorem.tex` (revision, 28 pages)

Date: 2026-11-30. Scope: the delta against the version reviewed in `09_review_main_theorem.md`, in the six areas the coordinator listed. Line numbers are lines of the revised `.tex`. Companion numbering is taken from the current `setting_and_identifiability.aux`. No paper file was edited.

Evidence tags as in note 09: `[RE-DERIVED]` (redone by hand), `[NUM]` (my run; scripts in Section 8), `[SRC]` (read in the arXiv source today or in round 1).

---

## 1. Bottom line

- **The headline theorem (Theorem 4.1, `thm:main`) is correct as stated.** I found no error in its four parts, in the option (A) rule, or in the probability accounting. My probability that it is correct as stated: **about 0.93** (up from 0.9; the finite-candidate restriction removed the measurability caveat, and option (A) passed an end-to-end test).
- **No fatal issue. One major issue, and it is about the text around the theorem, not the theorem:** the claim that ζ_R → 0 "as the round grows" (line 485) is false for a fixed simulation budget, and the simulation requirement that the (SO) discussion assumes (w̄√N_D ≲ 1) is stronger than the one the corollaries state, by a factor of order B² + κ_R log(|X_c|/δ).
- **Corollary 4.13 (`cor:ND`; called "Corollary 4.10" in the request, numbering per the current `.aux`) is correct**, and it does fit Proposition 5.8(b) of the companion: the lower-bound class is a subclass of the corollary's class once the kernels are chosen compatibly. The separation in design comparisons follows on this side. I did not check the companion's lower bound itself.
- **The Kayal remark is now supported sentence by sentence.** The "2β₍₁₎σ ≈ 6" figure is right (6.1 to 6.3). Two wording nits.

---

## 2. Verdict per item

| # | Item | Verdict | Severity of what remains |
| --- | --- | --- | --- |
| 1 | Headline theorem: no-burn-in bound, post-burn-in bound, (LOC)-only form | Correct | — |
| 1 | The (w̄/4)√N_D term and the simulation requirement | Theorem and C1 correct; surrounding text inconsistent | **Major** (text), easy fix |
| 2 | Option (A) branch rule | Correct; selection is label-free; union bound accounted | — |
| 3 | Net corollary (`cor:net`) | Correct; random net is legitimate; error to U* included | Minor (measurable choice of representatives) |
| 4 | Corollary 4.13 (`cor:ND`) and the separation with [Setting] Prop. 5.8(b) | Correct; classes match under stated kernel choices | Minor (three clarifications) |
| 5 | Kayal remark (`rem:kayal-gap`) | Supported; no overstatement | Minor (two wording nits) |
| 6 | Cost proposition at fixed (v, κ_R) | Correct | — |
| 6 | Matérn non-vacuity ranges | Exponents correct; one sentence too strong | Minor |
| 6 | Where d enters | Correct, with one omission that follows from item 1 | Minor |
| 6 | Cross-references to the companion | All 19 distinct references resolve to the right statements | — |

---

## 3. Item 1 — the headline theorem

### 3.1 What I checked `[RE-DERIVED]`

- **Part (ii), no burn-in.** (a₁), (b₁) hold unconditionally, so Lemma A.4 gives (c₁) and (d₁): x* ∈ M₂ and every x ∈ M₂ is within 2β₁s̄₁ + 2w̄. M_{R+1} ⊆ M₂ by construction. M_{R+1} ≠ ∅ by the new Lemma A.7 (`lem:nonempty`): ⟨θ̂, ψ̂(x,x')⟩ = f̂(x) − f̂(x') for a single score f̂, so a maximiser of f̂ is never eliminated. Correct. x* may leave after round 1 without (BI); the statement does not claim otherwise.
- **Part (iii).** The induction is the round-1 one with the branch chosen per round. In a P-branch round, Lemma A.5 needs |u_{r,i}| ≤ s_r (from (BI)), κ_r = κ(s_r + ¼), and (LOC) with ρ_r ≥ ρ; all present. β_R ≤ β^U_R always, because the P branch is taken only when β^P_r ≤ β^U_r.
- **ζ_R.** √(κ/λ)·ζ_R = κ²ρ²σ^max/(20λ), the second-order term of Lemma A.5. Under (LOC), σ^max ≤ √λ/(8√κ ρ), so ζ_R ≤ κ_Rρ_R/160. The "fraction κ_R/320, below 1/53" statement at line 484 is right. ζ_R is computable from features.
- **A_R.** With the pointwise multiplier the misspecification part of 2β_R s̄_R is ½√(κ_R N_D/λ) s̄_R w̄, so A_R = 2 + ½√(κ_R N_D/λ) s̄_R ≤ 2 + √(κ_R c₈ G/(2λ)). Half the uniform-branch value. Correct.
- **Constants in C1.** (a): 320 = 16·20; 2 + √(30 G) from κ₂c₈/2 < 30; ζ₂ ≤ (3/80)ρ₂; ρ₂ bound with log(8/δ). (b): unchanged from round 1 except log(8/δ). All correct.
- **Probability.** δ/2 (simulation) + R·δ/(4R) (noise events) + R|X_c|²·δ/(4R|X_c|²) (pair events) = δ.

### 3.2 The (w̄/4)√N_D term: what it implies for simulations (major, text only)

The term enters twice: in β^P_R directly, and in ρ_R, hence in (LOC) and in ζ_R.

**(a) Line 485, "As the round grows, σ^max_R → 0 and ζ_R → 0" is false for a fixed simulation budget.** With w̄ fixed, ρ_R² ≥ w̄²N_D/16 and σ^max_R decays no faster than about √(Γ/N_D), so ζ_R grows like w̄²√(N_D Γ). β^P_R itself grows like w̄√N_D. `[NUM]` (`r11_zeta_vs_ND.py`, toy problem, round 1 fixed at 120,000):

| w̄ | N_D = 10,000 | 40,000 | 160,000 | 640,000 |
| --- | --- | --- | --- | --- |
| 0 — ζ_R | 0.074 | 0.040 | 0.022 | 0.012 |
| 0.006 — ζ_R | 0.086 | 0.052 | 0.035 | 0.027 |
| 0.018 — ζ_R | 0.111 | 0.082 | 0.071 | **0.076** |
| 0.018 — β^P_R | 7.1 | 8.1 | 10.3 | **14.6** |

**Fix:** "ζ_R → 0 provided w̄√N_D stays bounded, i.e. N_S grows in proportion to N_D."

**(b) Lines 501–503 and Corollary 4.8: the simulation requirement is understated.** The corollaries size N_S from A_R w̄⁺ ≤ ε/2, that is w̄⁺ ≤ ε/(2(2 + √(30G))). Taking C1(a) at equality, N_D = 320 M²G/ε² with M = B + √6[√(½ log(16|X_c|²/δ)) + ζ₂]. Then

w̄√N_D ≈ √320/(2√30) · M ≈ 1.63 M ≥ 1.63·√6·√(½ log(16|X_c|²/δ)),

which is at least 7 for |X_c| = 2, δ = 0.1, and grows like √(log|X_c|). So w̄√N_D ≲ 1 does **not** follow from the corollaries' N_S; it needs about (1.63 M)² ≍ B² + κ_R log(|X_c|/δ) times more simulations. With the net, that factor is (m + d_cov) log(1/ε). The sentence "of the same order as the requirement A_R w̄ ≲ ε at N_D ≍ Γ/ε²" uses the wrong N_D (the theorem's N_D is Γ·κ_R log(|X_c|/δ)/ε²).

Nothing in Theorem 4.1 or C1 is wrong: C1(a) carries (w̄/4)√N_D inside ρ₂ explicitly. What is wrong is the pairing of the sample-size form of (SO) (stated for w̄√N_D ≲ 1) with the N_S of Corollary 4.8.

**Fix, either of:**
1. Keep N_S as in Corollary 4.8 and write the sample-size form of (SO) as min{N_D, N_O} ≳ κ_R⁴ Γ̄_R (Γ̄_R + B² + log(R|X_c|/δ))². With the net, the "burn-in" then depends on ε through (m + d_cov) log(1/ε); say so.
2. Or keep (SO) as printed and multiply the N_S of Corollary 4.8 by B² + κ_R log(|X_c|/δ).

Corollary 4.13 already does this correctly: its proof puts 1/√N_D in the minimum that defines the requirement on w̄⁺ (line 1691).

**(c) Consequence for "where d enters"** (lines 657–683): under fix 2, d_cov enters N_S multiplicatively through the net; under fix 1 it enters the (SO) threshold. Add one clause to item 3 of that list.

---

## 4. Item 2 — the data-dependent rule (option A)

### 4.1 Is the selection independent of the round's labels? `[RE-DERIVED]`

Yes. The branch is a function of (LOC), β^P_r and β^U_r. These depend on Γ̂_r, σ^max_r, n^D_r, κ_r, w̄, |X_c|, R, δ, B, λ: features and constants only. Features are fixed by max-variance selection before any label of the round is read. So the branch indicator is G_r-measurable, and Lemma A.5(b) is applied to G_r-measurable ψ with a G_r-measurable coefficient vector c = Φ_r H_r⁻¹ψ.

### 4.2 Is the union over the two options accounted for? `[RE-DERIVED]`

Yes, and without an extra factor. Both branches share the noise event Ω₀ (level δ/(4R)). The pair events Ω_{r,x,x'} are defined for every round r ≥ 2 whether or not the P branch is taken, because H_r ⪰ λI is always invertible. The event E is the intersection of all of them; on E whichever branch is chosen is covered. Total δ.

### 4.3 End-to-end test `[NUM]`

`r11_optionA.py`: Algorithm 1 with option (A) as written (revised constants), 4-dimensional linear toy (m = d_a = 2), δ = 0.1, 300–400 replications per instance. The branch is computed inside the design routine before any label is drawn.

| Scenario | Instances | Branch in rounds ≥ 2 | (c_r) valid on all active pairs | Worst error/(β_rσ) in a P round | x* in M_{R+1} | Regret ≤ both bounds |
| --- | --- | --- | --- | --- | --- | --- |
| A. Long rounds, design-only | 4 | P in 100% | 1.000 | 0.44 | 1600/1600 | 1600/1600 |
| B. Mixed outcome + design, larger w̄ | 3 | P in two instances, U in one ((LOC) fails, 0.44) | 1.000 | 0.11 (U round) | 1200/1200 | 1200/1200 |
| C. Three rounds, short middle round | 3 | mixed: P/U varies by replication and round | 1.000 | 0.42 | 1200/1200 | 1200/1200 |
| D. No burn-in, 80 + 100 comparisons | 5 | U always | 1.000 | — | 2000/2000 | 2000/2000 |
| E. 30 candidates | 2 | P in 100% | 1.000 | 0.44 | 600/600 | 600/600 |

- M_{R+1} was never empty and x* was in M₂ in every run, including D where (BI) fails by a factor of 8 to 190.
- The identity ζ_r ≤ κ_rρ_r/160 under (LOC) is asserted in the script and never failed.
- In P rounds the width is about 2.3 times the worst observed error (the uniform width was about 4 times). A single-pair test of Lemma A.5(b) at δ₁ = 0.1 gave zero violations: the Hoeffding step with worst-case κ is itself conservative.
- Not tested: nonlinear kernels in the full algorithm; nets; budgets where (LOC) holds only marginally with large |X_c|.

---

## 5. Item 3 — the net corollary

- **Random net inside the union bound: legitimate.** X_c is a function of ĥ, hence of simulation data, and is fixed before the first comparison. Simulation noise is independent of comparison noise (A5). Conditionally on G_r, |X_c| is a constant, δ₁ = δ/(4R|X_c|²) is a constant, and the union over X_c² costs δ/(4R). Using the deterministic bound N̄ in place of |X_c| in β^P is equally valid and avoids a data-dependent multiplier.
- **Discretisation to U\*: included.** Lemma A.8 gives U* − U*_c ≤ η + w̄ on the simulation event (uses |e| ≤ w̄ for all x, x' in X, which is why w̄ takes the supremum over X and not over X_c). The final bound 2β^P_R s̄_R + 3w̄ + η is right.
- **Cardinality.** Internal covers (centres in the set) via a maximal packing: (1 + 2ϱ/ε)^p. With ε = η/(4B_gL_y) and η/(4B_aL_a) this gives the two logarithms as printed. Lifting a cover of X_A to preimages in X is correct under A7; d_cov = d without structure.
- **Minor.** "One representative from each nonempty cell" needs a measurable choice so that X_c is a random variable. Any fixed rule (for example the first point of a fixed dense sequence that falls in the cell) does it. One sentence.
- **Minor.** Building the net requires deciding which cells of a continuum are nonempty. That is a computational assumption; say so next to (H∞).

---

## 6. Item 4 — Corollary 4.13 (`cor:ND`) and the separation

### 6.1 Derivation `[RE-DERIVED]`

- **Rates used.** Γ^y₄(n) = Õ(n^{p_y}), Γ^a₄(n) = Õ(n^{p_a}) with p = dim/(2ν + dim), from Vakili et al. (Corollary 1 and the remark after it `[SRC]`) through Lemma 2.3. The corollary assumes these rates and (N1)–(N2) rather than proving them; that is stated.
- **Budgets.** Second branch of (eq:sbar): s̄₂² ≤ 2c₈[Γ^a(N_D)/N_D + c'Γ^y(N_O)/N_O]. Solving C√(Γ^a/N_D) ≤ ε/8 gives N_D = Õ(ε^{−2/(1−p_a)}) = Õ(ε^{−(2+d_a/ν_a)}); likewise N_O = Õ(ε^{−(2+m/ν_y)}). C = O(√log(1/ε)) through the net. Correct.
- **κ.** Outcome comparisons in round 2 give κ₂ ≤ κ(1.3 + 2 min{B_g, B_a}), a constant in ε. c' ≤ 3/2 for τ ≥ 4. Correct, and disclosed as exponential in min{B_g, B_a}.
- **(LOC) and ζ₂ ≤ 1.** σ^max₂ ≲ ε/C. ρ₂² ≲ Γ̄₂ = Õ(ε^{−m/ν_y} + ε^{−2p_y/(1−p_a)} + ε^{−d_a/ν_a}). The three exponents of S(ρ⁺)² are 1 − m/ν_y, 1 − 2p_y/(1 − p_a), 1 − d_a/ν_a; all positive exactly because ν_y > m and ν_a > d_a (the middle one from 2p_y < 2/3 < 1 − p_a). So both conditions hold for small ε. Correct. This is where the hypotheses ν_y > m, ν_a > d_a are used; (LOC) alone would need only ν_y > m/2 and would give a worse exponent.
- **Burn-in.** Round 1 satisfies (BI⁺), which exists because p < ½ and does not involve ε or |X_c| (round 1 uses the uniform multiplier).
- **Simulations.** The proof requires w̄⁺ ≤ min{1/20, ε/8, 1/√N_D, ε/(8A⁺)}. Both ε-dependent terms give N_S/(γ^x)² ≳ ε^{−(2+d_a/ν_a)} up to logarithms (when N_O ≥ N_D). The statement only says N_S < ∞.
- **Arithmetic.** 3ε/8 + ε/4 + ε/8 = 3ε/4 ≤ ε.

### 6.2 Do the upper and lower bounds concern the same class? `[RE-DERIVED from the companion's statement; its proof not checked]`

Proposition 5.8(b) of [Setting]: under A1–A5 and A7, with k_y Matérn-ν_y on Y, a fixed admissible h° whose image contains a cube, every {S, D}-learner that is (ε, δ)-correct (δ ≤ ¼) on Θ°₀ = {(h°, g, 0) ∈ Θ} has E[N_D] ≥ M_y/(8ε²) = Ω(ε^{−(2+m/max{ν_y,1})}).

Fit with Corollary 4.13:

| Point | Lower bound (Prop. 5.8(b)) | Upper bound (Cor. 4.13) | Compatible? |
| --- | --- | --- | --- |
| Assumptions | A1–A5, A7 | A1–A5, A7 | Yes |
| k_y | Matérn-ν_y, any ν_y | Matérn-ν_y, ν_y > m | Yes on ν_y > m; then max{ν_y, 1} = ν_y |
| k_a | any kernel satisfying A7 | Matérn-ν_a on X_A, ν_a > d_a | Choose it so; the lower bound does not depend on k_a |
| k_x, h | h° fixed, image ⊇ cube (needs d ≥ m) | γ^x(n)²/n → 0 | Choose k_x accordingly (e.g. Matérn ν_x > d/2 or SE) with h° in its ball |
| Instance class | Θ°₀ (a = 0, h = h°) | every instance of Θ | Θ°₀ ⊂ Θ: upper bound applies |
| Learner class | all {S, D}-learners | one {S, O, D}-learner | As a separation requires |
| Criterion | (ε, δ)-correct, δ ≤ ¼ | P(U* − U(x̂) ≤ ε) ≥ 1 − δ | Same |
| Count | E[N_D], all design comparisons | n^D₂ only | See clarification 1 |

So on a class where both sets of hypotheses hold, {S, D}-learners need Ω(ε^{−(2+m/ν_y)}) design comparisons and Algorithm 1 uses n^D₁ + Õ(ε^{−(2+d_a/ν_a)}), a polynomial separation whenever m/ν_y > d_a/ν_a. The range is non-empty (for example m = 3, ν_y = 3.5, d_a = 1, ν_a = 2.5). The "stated with care" paragraph (lines 956–966) is accurate; its conditional ("if the class used there satisfies the hypotheses") can now be replaced by the explicit kernel choices in the table.

### 6.3 Clarifications to add (minor)

1. The corollary reports N_D = n^D₂. The total number of design comparisons is n^D₁ + n^D₂; n^D₁ is constant in ε but of order κ₁²G₁(Γ̄₁ + log) with global κ₁. Say "total design comparisons = O(1) + Õ(ε^{−(2+d_a/ν_a)})".
2. State the order of N_S (Section 6.1), not only N_S < ∞; a reader comparing with the lower bound will ask what the separation costs in simulations.
3. The upper bound also spends N_O = Õ(ε^{−(2+m/ν_y)}) outcome comparisons, which by Prop. 5.8(a) is unavoidable in total. The text says this; keep it adjacent to the separation claim.

---

## 7. Items 5 and 6

### 7.1 Kayal remark (`rem:kayal-gap`, lines 1008–1062)

Sentence-by-sentence against evidence I have seen:

- **(1)** The quotation is verbatim from Appendix C of arXiv v1 `[SRC]`. The diagnosis is the one in note 09. Supported.
- **(2)** The Kayal fragment and the Pásztor fragment ("for all t ≥ 0 and norm B-bounded θ₁, θ₂") are verbatim `[SRC]`. "Lemma 12" is by position in the shared counter of the current arXiv source; numbering may differ in the NeurIPS proceedings version. Supported.
- **(3)** I reran `kayal_cex.py` (2×10⁵ replications) `[NUM]`. At δ = 0.1, r = 0.2: 0.0000 (λ = 1); 0.0079 and 0.0060 (λ = 0.1, B = 0 and 0.1); 0.1202 and 0.1218 (λ = 0.01); 0.2929 and 0.2934 (λ = 0.001). Every number in the remark matches. "No failure for λ ≥ 0.1" is true on the script's grid. The remark is silent on λ = 0.03, where the script shows a marginal failure at δ = 0.01, r = 0.1 (0.0105 against 0.01, about two standard errors); silence is the right choice.
- **"2β₍₁₎σ ≈ 6."** σ² = λκ/(1 + λκ) = 0.04/1.04, σ = 0.196. β₍₁₎ = ¼√((4/0.01) log(2R|X|/δ)) with |X| = 802: 15.6 for R = 1, 16.1 for R = 2. 2β₍₁₎σ = 6.1 or 6.3. Correct.
- **"The only arXiv version."** The abstract page lists v1 only as of today.
- **Retraction of the union-bound point.** Stated correctly.
- **No overstatement found.** The remark claims two proof gaps and one numerical failure of the statement at small λ, and explicitly does not claim the regret theorem is false.

Two wording nits:

1. Line 1047–1049: "their T₀ requires 2β₍₁₎σ ≤ ¼ at the end of round 1". T₀ is defined through an upper bound on σ (their Eq. for T₀), which implies this. Also the example is a fixed design, not an MR-LPF run. Suggested wording: "their T₀ is defined by a condition that implies 2β₍₁₎σ ≤ ¼ after round 1; at λ = 0.01 that condition forces round 1 to be longer than about 25,000·Γ, far beyond the 400 duels of the example."
2. Line 1036: say "in the current arXiv source" next to "Lemma 12".

### 7.2 Cost proposition at fixed (v, κ_R)

Correct. The statement now fixes τ for both allocations and says "sufficient budgets for the same variance target". The scope paragraph (lines 889–901) states both effects I raised (Γ̄_R gains Γ^y(N_O) under the uniform multiplier; κ_R delocalises) and correctly notes that the first is absent under β^P in the (SO) regime. "Never cheaper when c_O ≥ c_D" follows from ϱ ≥ 1 ≥ √(1 + t²) − t.

### 7.3 Matérn non-vacuity ranges (lines 768–781)

- Exponents and thresholds are right: p ≥ ½ ⇔ ν ≤ D/2; p < ⅓ ⇔ ν > D; 2/(1 − p) = 2 + D/ν; 2/(1 − 2p) = 2(2ν + D)/(2ν − D).
- **One sentence is too strong (minor).** "(BI), (LOC) cannot be met for large n" when ν ≤ D/2. Both are data-dependent conditions on a finite X_c. For a fixed finite X_c the features span at most 2(|X_c| − 1) dimensions, so Γ̂_r = O(|X_c| log n) and both conditions are met for large n whatever ν is. What is vacuous is the kernel-rate bound on Γ, and therefore the corollaries and the net version (where |X_c| grows as ε → 0). **Fix:** "the kernel-rate corollaries give nothing; Theorem 4.1 still applies to a fixed finite X_c through the computed Γ̂_r".

### 7.4 Where d enters (lines 657–683)

Correct and no longer overstated: never through h in the human terms; through Γ^a and B_a (hence κ₁) if k_a is generic; through log|X_c| in Theorem 4.1; not at all beyond Γ^a, B_a in Theorem 4.4. Omission: the coupling of Section 3.2(b)–(c) above.

### 7.5 Cross-references to the companion

Checked against the current `.aux` and the statements themselves: A7; Lemma 1.2(a); Definition 1.3; Proposition 2.3 and 2.3(i); Fact 2.9; Proposition 2.10 and the determinant inequality in the proof of its part (b); Remark 2.11(4); Theorem 3.1; Corollary 3.2; Proposition 5.2(a), (b); Theorem 5.5(ii) and the table after it; Proposition 5.7; Proposition 5.8(a), (b), (d); Conjecture 5.10; Section 5.3. All resolve and say what the main file attributes to them. One imprecision: line 979 cites Corollary 3.2 for "regret Δ_a + o(1)"; the companion's own table cites part (g) of that corollary. Cite the part.

---

## 8. Scripts and outputs (this round)

All in `/global/u2/i/istewart/prefBO/code/review_checks_theory/`.

| Script | Output | What it checks |
| --- | --- | --- |
| `r11_optionA.py` | `r11_optionA.out` | Algorithm 1 with option (A) end to end: label-free branch choice, validity of (c_r) in both branches, non-emptiness, x* survival, both regret bounds, ζ ≤ κρ/160 under (LOC) |
| `r11_zeta_vs_ND.py` | `r11_zeta_vs_ND.out` | ζ_R and β^P_R as the last round grows with w̄ fixed |
| `kayal_cex.py` (author's, rerun unchanged) | not saved in the project (scratch only) | The frequencies quoted in the Kayal remark |

`r11_optionA.py` imports `greedy`, `fit` from `r09_alg_T1.py`.

---

## 9. Requested changes, in order

1. **(Major, text.)** Line 485: condition "ζ_R → 0" on w̄√N_D bounded. Lines 490–503 and Corollary 4.8: reconcile the sample-size form of (SO) with the stated N_S (Section 3.2, fix 1 or fix 2); add the consequence to the "where d enters" list.
2. (Minor.) Corollary 4.13: count n^D₁ in the total; give the order of N_S; replace the conditional in the "consequence" paragraph by the explicit compatible kernel choices.
3. (Minor.) Matérn paragraph: replace "(BI), (LOC) cannot be met" by the statement about kernel-rate bounds.
4. (Minor.) Kayal remark: the two wording nits.
5. (Minor.) Net corollary: a fixed rule for representatives; note the computational assumption.
6. (Minor.) Line 979: cite Corollary 3.2(g).
