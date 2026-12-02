# 09 — Adversarial referee report on `paper/main_theorem.tex` (T1, T1', corollaries, Lemma A.5)

Date: 2026-11-30. Scope: every lemma and proof in `main_theorem.tex` (line numbers below are lines of that `.tex` file), the borrowed results at their sources, the special cases, and referee judgment. Nothing in `paper/` was edited.

**How to read the evidence tags.**

- `[RE-DERIVED]` — I redid the step by hand; the algebra is in this note or is a one-line check.
- `[NUM]` — a numerical run of mine; scripts and outputs are in `code/review_checks_theory/r09_*` (Section 8).
- `[SRC]` — read today in the arXiv e-print LaTeX source of the paper named.
- `[MEMORY]` — not reopened today.

**Disclosure.** An earlier note (`08_adversarial_theory.md`) and script (`kayal_cex.py`) by another reviewer exist in the same folders. I saw the header of 08 (its verdict table) and the first lines of that script. My Kayal analysis, quotes and counterexample run (`r09_lemmaP_sim_kayal.py`, part 3) were redone from the source; the construction is the same family as theirs, so it is a replication rather than a second independent construction.

---

## 1. Bottom line

- **T1 is correct as a mathematical statement**, with one hypothesis that must be moved into the theorem (attained maxima and measurable selections for infinite candidate sets). I found no error in its proof, constants or probability accounting. My probability that T1 as stated is correct: **about 0.9** (0.95 for finite candidate sets).
- **T1' and the new Lemma A.5 (`lem:P`) are correct.** I checked the lemma line by line and on random instances. Probability correct: about 0.9.
- **One claim against Kayal et al. is wrong and must be removed** (Remark 4.5, item (3), the union-bound allegation). The other two alleged flaws are real, and their Theorem 4.7 is in fact false as stated for small λ.
- **The theorem is asymptotic.** The burn-in is 3×10³ to more than 10⁵ comparisons on a 4-dimensional linear toy problem, and 4×10⁵ to 10¹⁰ by the stated sufficient condition. At 100–200 comparisons the bound itself exceeds the range of the utility.
- **The "no rate benefit from outcome comparisons" reading is correctly derived.** The "mixing beats design-only iff" condition is correct algebra only at a fixed target variance; it is not the right condition at a fixed accuracy ε under T1.

---

## 2. Verdict table

| Result | Lines | Verdict | Severity of issues |
| --- | --- | --- | --- |
| Lemma 2.1 (`lem:aug`), joint dueling model | 187–198, 838–849 | Correct | (b) rests on Steinwart–Christmann Thm 4.21 `[MEMORY]`; nothing downstream uses (b) |
| Lemma 2.2 (`lem:missp`), h-error as logit misspecification | 200–208, 851–857 | Correct | — |
| Lemma 2.3 (`lem:dueling-ig`), Γ_τ(n) ≤ γ_{τ/2}(2n) | 223–225, 859–868 | Correct | — |
| Lemma 2.4 (`lem:mixed-ig`) | 227–235, 870–880 | Correct | — |
| Lemma A.1 (`lem:SN`), fixed-design self-normalised bound | 884–909 | Correct | — |
| Lemma A.2 (`lem:ell`), elliptical potential / max variance | 911–933 | Correct | — |
| Lemma A.3 (`lem:sim`), simulation band | 937–970 | Correct | — |
| Lemma A.4 (`lem:U`), uniform confidence, constrained MLE | 1005–1031 | Correct | — |
| Lemma A.5 (`lem:P`), pointwise confidence (new) | 1033–1112 | Correct | Minor: say that LOC alone already bounds the second-order term (Sec. 4.3) |
| Lemma A.6 (`lem:V`), end-of-round variance | 1121–1163 | Correct | — |
| **Theorem T1** | 361–406, 1167–1228 | **Correct with fixes** | Minor: missing hypothesis for infinite candidate sets. Major (framing, not correctness): burn-in size |
| Proposition 4.2 (`prop:BI`) | 422–436, 1230–1237 | Correct | Major (framing): numerical size, Sec. 6.1 |
| Remark 4.3 (κ global vs local) | 438–462 | Correct | — |
| **Theorem T1'** | 476–489, 1241–1268 | Correct | Minor: reading (SO) ⇒ (LOC) only holds in the "≳ with large constant" form |
| **Remark 4.5 (`rem:kayal-gap`)** | 509–525 | **Items (1), (2) correct; item (3) wrong** | **Major** — an incorrect allegation against a published paper |
| Corollary C1 | 529–556, 1302–1318 | Correct (constants 320, 120, 30 recomputed) | Cosmetic |
| "How d enters" | 558–588 | Correct as qualified in item 1; overstated in the Summary and in the subsection title | Minor |
| Fact 4.7 (IG rates) | 592–600 | Rates verified at Vakili et al.; Srinivas et al. not verified | Minor (citation) |
| Corollary 4.8 (kernel table) | 602–633, 1320–1332 | Correct, exponents consistent with C1 | Minor: the Matérn restrictions deserve prominence |
| Corollary T3(a), a ≡ 0 | 640–654, 1334–1341 | Correct | — |
| Corollary T3(b), m = 0, and the Kayal comparison | 656–698, 1343–1351 | Correct | — |
| Proposition 4.11 (`prop:conv`) | 702–714 | Correct | — |
| **Proposition 4.12 (`prop:cost`)** | 718–741, 1359–1370 | **Correct algebra; "iff" conclusion has a gap** | Minor to major (it carries the paper's message on outcome comparisons) |
| Lemma A.7 (`lem:net`) | 1276–1300 | Correct | — |

No fatal issue found.

---

## 3. T1: line-by-line audit

### 3.1 Concentration step `[RE-DERIVED]`

- **What is used.** Lemma A.1 is a fixed-design method-of-mixtures bound; no martingale version is needed. The mixture computation (lines 896–906) is right: det V_S = τ^p det(I + K/τ), and Markov gives ‖S‖²_{V⁻¹} ≤ ς²(2 log(1/δ) + log det(I + K/τ)).
- **Is the data fresh?** Yes. Within a round, both stages select by σ_{r,i−1}, which depends on features only. Features depend on ĥ (frozen), on M_r and on w̄ (through τ_r = κ_r λ), all measurable with respect to simulation data and earlier rounds. No round-r label is used before the fit. Under A5(b) the labels are then independent Bernoulli given G_r.
- **Is any label-dependent quantity treated as fixed?** No. Θ_r (line 274) depends on the round's features, not its labels. The burn-in event (BI) depends on simulation data only (β₁, s̄₁, w̄ are functions of round-1 features). (LOC) in T1' is G_r-measurable. The vectors c = Φ H⁻¹ψ in T1' use the Hessian at θ*, which is G_r-measurable.
- **Sub-Gaussian constant.** Centred Bernoulli is ½-sub-Gaussian; the bias b_i = μ(u_i+e_i) − μ(u_i) is separated out correctly with |b_i| ≤ |e_i|/4.
- **Union bound.** δ/2 for the simulation band (m coordinates at δ/(2m) each) plus R rounds at δ/(2R). Total δ. Correct.

### 3.2 Curvature `[RE-DERIVED]`

- κ(s) = 2 + eˢ + e⁻ˢ; κ(1) = 5.086, κ(1.25) = 5.777, κ(1.3) = 5.942, sup|μ̈| = 1/(6√3) = 0.09623 `[NUM]`.
- Lemma A.4: the fitted logits are bounded where the proof needs them because the estimator is constrained to Θ', on which |⟨θ, φ_i⟩| ≤ s by construction. The Taylor step along [θ*, θ̂] ⊆ Θ' gives ‖Δ‖_V ≤ 2κ‖ξ‖_{V⁻¹}. The displayed multiplier 2B + √(κ/λ)[√(2 log(1/δ₀) + 2Γ̂) + ½‖w‖₂] equals 2√(κ/λ)ρ. Correct.
- Round 1 uses global κ₁ = κ(2(B_g + B_a)); the logit bound 2B_g + 2B_a over Θ_B is right for both feature types.
- Rounds r ≥ 2: θ* ∈ Θ_r needs |Û(x) − Û(x')| ≤ 1 + w̄ on M_r, which follows from (BI) through step (d₁). For outcome features the bound min{2B_g, 1 + w̄ + 2B_a} ≤ 1 + w̄ + 2 min{B_g, B_a} checks in both cases.
- Using κ(s_r + ¼) rather than κ(s_r) in option (U) is conservative, not wrong.

### 3.3 Errors-in-variables `[RE-DERIVED]`

- **In the logit.** ⟨θ*, ψ̂(x,x')⟩ = Û(x) − Û(x') exactly, and e(x,x') = [g(h(x)) − g(ĥ(x))] − [g(h(x')) − g(ĥ(x'))], so |e| ≤ 2L sup‖ĥ − h‖. Needs ĥ(x) ∈ Y (projection) because A2 is Lipschitz on Y only. Correct.
- **In the feature map.** The proof never needs ‖ψ̂ − ψ*‖; the learner's feature is treated as the regressor and the whole discrepancy sits in the logit. This is legitimate and is the reason no kernel-matrix perturbation theory is needed.
- **Through the regularised estimator.** ‖Φᵀb‖_{V⁻¹} ≤ ‖b‖₂ ≤ (w̄/4)√n_D by ΦV⁻¹Φᵀ ⪯ I. This matches Bogunovic–Krause Lemma 2 `[SRC]` (their bound: |μ_t − μ*_t| ≤ ε√t σ_t/√λ).
- **A_R.** 2β_R s̄_R + 2w̄ = 2β°_R s̄_R + (2 + √(κ_R n_D/λ) s̄_R) w̄. Correct. Outcome duels carry no misspecification (the human is shown ĥ(x) itself), so only n_D enters.
- **Cosmetic.** Line 122 says A ≈ 2 + κ_R√(2(Γ^y + Γ^a)). The proved bound is 2 + √(2κ_R c₈(τ)G/λ), which at λ = 1, κ_R = 6 is √(120 G), a factor 1.29 above κ_R√(2G) = √(72 G).
- **Numerical tightness `[NUM]`.** In the misspecified Lemma A.5 run, the worst observed |⟨Δ, ψ⟩|/σ was 4.71 against a multiplier of 6.22, so the misspecification term is not grossly loose on random instances.

### 3.4 Elimination `[RE-DERIVED]`

- x* survives: ⟨θ̂, ψ̂(x*,x')⟩ + βσ + w̄ ≥ ⟨θ*, ψ̂(x*,x')⟩ + w̄ ≥ U(x*) − U(x') ≥ 0.
- Survivors are good: the rule at x' = x* gives U(x) − U(x*) ≥ −2βσ(ψ̂(x,x*)) − 2w̄.
- Width at surviving arms: σ_{r,n_r}(ψ̂(x,x*)) ≤ s̄_r by definition; s̄_r is controlled by Lemma A.6(b), where Lemma A.2(c) is applied over the design stage only (n₀ = n_O), with Ψ = {ψ̂(x,x') : x,x' ∈ M_r}. The block-diagonal form of V after the outcome stage and the two branches (Loewner bound, trace bound) are right. Substituting (a) into (b) reproduces (eq:sbar) exactly.

### 3.5 Hypotheses used but not stated in T1 (minor; fix)

- **Line 363–364, "for any Xc ⊆ X".** The proof needs the argmax in lines 305 and 309 to be attained, the selections measurable, s̄_r to be the true supremum, and x* ∈ argmax_{Xc} U to exist. These are assumed in comment (iv) (lines 336–340) and in "Throughout" (line 347), not in the theorem. **Fix:** add "Xc finite, or Xc compact with the maxima in Algorithm 1 attained and measurably selected" to the statement; or state T1 for finite Xc and get continuous X from Lemma A.7 (for T1 the net size costs nothing statistically).
- With approximate maximisers (factor c ≥ 1 on the selected variance), Lemma A.2(c) picks up c² in s̄²; say so if that route is taken.

### 3.6 Numerical evidence for T1 `[NUM]`

`r09_alg_T1.py`: Algorithm 1, option (U), R = 2, linear k_y (m = 2) and k_a (d_a = 2), 10 candidates, ĥ = Π_Y(h + η) with ‖η‖ ≤ ε_h, δ = 0.1, 300 replications per instance, constrained MLE solved exactly (SLSQP when the unconstrained optimum is infeasible).

| Scenario | Instances | (BI) | P(Ω₀) per round | Uniform width valid on all pairs | Worst error/(βσ) | x* survived | Regret ≤ bound |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A. Design-only, n = 120,000 + 60,000 | 4 | holds (0.27) | 1.000 | 1.000 | 0.25 | 1200/1200 | 1200/1200 |
| B. Mixed rounds, larger ε_h | 3 | holds (0.37) | 1.000 | 1.000 | 0.18 | 900/900 | 900/900 |
| C. No burn-in, n = 80 + 100 | 3 | fails (8) | ≥ 0.997 | 1.000 | 0.27 | 900/900 | 900/900 |
| D. No burn-in, B_g = B_a = 1.5 | 2 | fails (160–200) | 1.000 | 1.000 | 0.26 | 600/600 | 600/600 |

- The stated widths were never violated; they are conservative by a factor of about 4 or more.
- The deterministic inequalities of Lemma A.2 and A.6 are asserted inside the script on every design and never failed.
- Scenarios C and D are outside the theorem (θ* ∈ Θ_r is not guaranteed in round 2); they held anyway.
- Lemma A.3: uniform band on a 301-point grid held in 100% of 2000 runs in each of 4 configurations (required 95%); worst ratio 0.86.

---

## 4. T1' and Lemma A.5

### 4.1 Line-by-line `[RE-DERIVED]`

- **Step 1 (localisation).** On N = {‖θ − θ*‖_V ≤ 2κρ}, |⟨θ − θ*, φ_i⟩| ≤ 2√(κ/λ) ρ σ(φ_i) ≤ ¼, so the Hessian is ⪰ V/κ with κ ≥ κ(s + ¼). The boundary contradiction (−2κρ‖ξ‖ + 2κρ² ≥ 0 against strict convexity) is right.
- **Step 2.** ξ = GΔ exactly, G ⪰ V/κ on the segment, hence ‖Δ‖_V ≤ κρ and |Δ_i| ≤ √(κ/λ) ρ σ^max.
- **Step 3.** G⁻¹ = H⁻¹ + G⁻¹(H − G)H⁻¹ is an identity. H is the Hessian at θ* in the learner's features, hence deterministic given G_r: this is exactly what repairs the dependence problem in Kayal's proof. (eq:coef) holds because ΦᵀΦ ⪯ κ(M − λI). First-order term: ‖c‖₂ ≤ √(κ/λ)σ(ψ), Hoeffding with ranges |c_i|, bias ≤ ‖c‖‖b‖, ridge term ≤ Bσ(ψ). Second-order term: |μ̇(u_i) − α_i| ≤ ½ sup|μ̈| |Δ_i| = |Δ_i|/(12√3) ≤ |Δ_i|/20, then Cauchy–Schwarz. Product of the three factors is κ²ρ²σ^max σ(ψ)/(20λ). All correct.
- **Monotonicity in ρ** (the author's CHECK 5): ρ enters only as an upper bound on ‖ξ‖_{V⁻¹}; replacing it by ρ_r ≥ ρ is fine provided (LOC) is stated with ρ_r, which it is.
- **Union bound in T1'.** δ/2 + R·δ/(4R) + R|Xc|²·δ/(4R|Xc|²) = δ. Correct. If Xc is a net built from ĥ, it is fixed before the comparisons, so the union is still valid.

### 4.2 Numerical check `[NUM]`

`r09_lemmaP_sim_kayal.py`, part 1: six random instances (d = 3–6, N = 3,600 to 1.2×10⁶, with and without misspecification, 400 replications, 40 test directions each).

- Part (a): ‖Δ‖_V ≤ κρ and the max |Δ_i| bound held in 400/400 runs on Ω₀ in every instance.
- The second-order inequality |⟨ψ, Δ⟩ − ⟨ψ, H⁻¹ξ⟩| ≤ κ²ρ²σ^max σ(ψ)/(20λ) held in every run; the worst ratio was 0.10.
- Part (b): coverage 1.00000 (required 0.999).
- Two of the six instances violate (LOC) and are outside the hypothesis; the conclusions held there too.

### 4.3 Minor points

- **Lines 498–501, "(SO) … also implies (LOC)".** True only for (SO) in its sample-size form with a large constant. The exact form used in the proof of C1(b) (line 1311: second-order term ≤ √(κ/λ)) does **not** imply (LOC): that implication needs κ_Rρ_R ≥ 160. C1(b) assumes both, so nothing breaks. **Fix:** reword.
- **Free improvement.** Under (LOC) alone, σ^max ≤ √λ/(8√κ ρ), so the second-order term is at most (κ_Rρ_R/160)·√(κ_R/λ). T1' therefore holds under (LOC) only with multiplier B + √(κ/λ)[√(½ log(8R|Xc|²/δ)) + (w̄/4)√n_D + κ_Rρ_R/160]. With κ_R < 6 the √Γ part carries a constant below 1/26 and decays as σ^max shrinks. This interpolates between T1 and the Kayal rate without a separate (SO) regime.
- **Line 494, "w̄√N_D ≲ 1".** This couples N_S to N_D (roughly N_S ≳ L²m β_h² γ^x N_D). It is the same order as the A_R w̄ ≤ ε/2 requirement, but it should be said next to (SO).
- **Burn-in order.** Li–Lu–Zhou's SupCB-GLM needs T₀ = Ω(σ²κ⁻⁴ max{d³, …}) `[SRC]`, which matches the Γ³ scaling of (SO). The sentence "a burn-in polynomial in Γ seems needed by this proof technique" is supported by that precedent.

---

## 5. Kayal et al. 2025 (arXiv 2505.23673 v1): independent finding

Source read: `main.tex` of the e-print, Sections 2–4, Appendix B, Appendix C in full. Numbering confirmed: Theorem 4.1 (regret), Corollary 4.4 (simple regret), Corollary 4.5 (kernels), Theorem 4.7 (confidence bounds).

### 5.1 Alleged flaw (1): estimator-dependent coefficients treated as fixed — **REAL**

Appendix C writes the error as φ(z)ᵀ G_t(θ*, θ_t)⁻¹(Σ ε_i φ(z_i) − λθ*) and then says:

> "**The stochastic term** is a sub-Gaussian random variable and can be bounded with high probability using standard concentration results. In particular, the sub-Gaussian parameter is determined by the norm of the coefficients applied to the independent noise terms ε_i, which are 1/2-sub-Gaussian."

The coefficient vector is φ(z)ᵀG_t(θ*, θ_t)⁻¹Φ_tᵀ. G_t(θ*, θ_t) is built from α(z_i; θ*, θ_t), which depends on the estimator θ_t and therefore on ε. The coefficients are not fixed, so a scalar sub-Gaussian tail bound does not apply. Independence of the query points from the labels (the hypothesis of Theorem 4.7) does not help.

### 5.2 Alleged flaw (2): fitted logits unbounded — **REAL**

The proof invokes

> "G_t(θ₁, θ₂) ⪰ κ⁻¹V_t, … also from the proof of Lemma 12"

of Pásztor et al. In Pásztor et al. `[SRC]` that lemma ("Gradients to Parameters Conversion") is stated "for all … norm B-bounded θ₁, θ₂", with κ = sup_{a ≤ B} 1/μ̇(a), and is applied to a projected estimator. Kayal's κ (their Eq. (2)) is sup over x, x' of 1/μ̇(f(x) − f(x')), defined from the true f only, and h_t is the unconstrained minimiser (their Eq. for h_t). Nothing bounds θ_tᵀφ(z_i), so the inequality is not available.

### 5.3 Alleged flaw (3): union bound over pairs — **NOT A FLAW**

Remark 4.5, lines 517–518: "The multiplier in their Theorem 4.1 uses log(2R|X|/δ) although the union is over pairs." This is wrong.

- Theorem 4.7's multiplier is L(B + ½√((2κ/λ) log(2/δ'))) = L(B + √((κ/λ)·½ log(2/δ'))).
- A union over all R|X|² ordered pairs takes δ' = δ/(R|X|²), giving ½ log(2R|X|²/δ) under the root.
- Theorem 4.1 has log(2R|X|/δ) under the root. ½ log(2R|X|²/δ) ≤ log(2R|X|/δ) ⇔ 2R|X|²/δ ≤ 4R²|X|²/δ² ⇔ δ ≤ 2R, which always holds.

Kayal's Theorem 4.1 multiplier dropped the ½ and kept a single |X|; it is large enough. Checked on a grid `[NUM]` (0 violations of 27). The draft itself uses the same inequality at line 680. **Fix: delete item (3).** Severity major, because the paper would be alleging an error that is not there.

### 5.4 Stronger than alleged: Theorem 4.7 is false as stated for small λ `[NUM]`

Theorem 4.7 is stated for any λ > 0 and a fixed design. Take f ≡ 0 (so κ = 4, L = ¼, any B ≥ 0), a linear kernel, arms ±e_j/2 for j ≤ m = 400, each duel (e_j/2, −e_j/2) asked once (dueling feature e_j, norm 1). The unconstrained MLE is ±M(λ) per coordinate, where λM = 1 − μ(M). Test duel (x, −x) with x = (r/2)·1/√m, r = 0.2. Then σ_t(z)² = r²·4λ/(1 + 4λ), and βσ stays bounded as λ → 0 while M(λ) grows like log(1/λ). Exact simulation, 4×10⁵ replications:

| λ | M(λ) | δ | P(violation), B = 0 | P(violation), B = 0.5 |
| --- | --- | --- | --- | --- |
| 1 | 0.40 | 0.1 | 0.0000 | 0.0000 |
| 0.1 | 1.63 | 0.1 | 0.0078 | 0.0043 |
| 0.03 | 2.51 | 0.1 | 0.051 | 0.041 |
| 0.01 | 3.36 | 0.1 | **0.122** | **0.121** |
| 0.01 | 3.36 | 0.01 | **0.025** | **0.024** |
| 0.001 | 5.25 | 0.1 | **0.293** | **0.294** |
| 0.001 | 5.25 | 0.01 | **0.147** | **0.148** |

The stated confidence level fails for λ ≤ 0.01. For λ ≥ 0.03 this family gives no violation.

### 5.5 What the paper may and may not say

- **May say:** the proof of Theorem 4.7 has the two gaps above, with the quotes; Theorem 4.7 as stated fails for small λ, with this explicit example.
- **May not say:** that Theorem 4.1 (the regret bound) is false. I have no counterexample to it, and none to Theorem 4.7 at λ ≍ 1.
- **Should not say:** anything about the union bound.
- Only arXiv v1 was read. The PMLR camera-ready should be checked before submission, and the authors contacted.

---

## 6. Referee judgment

### 6.1 Burn-in: checkable, but far above the experimental budget

- **Checkable?** Yes. (BI) is 2β₁s̄₁ + 2w̄ ≤ 1 and every quantity is computed by the learner from simulation data and round-1 features (no labels). For continuous Xc, s̄₁ needs a global maximisation. Its validity as a certificate still requires the event E and correct B_g, B_a, B_h, L, σ_S.
- **Size, data-dependent (BI) `[NUM]`** (`r09_bi_threshold.py`, 4-dimensional linear toy, 10 candidates, λ = 1, δ = 0.1, w̄ = 0):

| B_g = B_a | κ₁ | Smallest tested n_D,1 with (BI) | (BI) left side at n_D,1 = 200 |
| --- | --- | --- | --- |
| 0.05 | 4.04 | 3,000 | 3.2 |
| 0.3 | 5.62 | 10,000 | 4.7 |
| 1.0 | 56.6 | not reached at 100,000 (2.6) | 37 |

- **Size, sufficient condition of Proposition 4.2 `[NUM]`** (linear kernels, Γ bounded through Lemma 2.3): 4.2×10⁵ comparisons at B_g = B_a = 0.05 with m = d_a = 1; 2.6×10⁶ at B = 0.25 with m = d_a = 2; 2×10⁹ at B_g = B_a = 1.25 with m = d_a = 2.
- **Corollary C1(a) `[NUM]`:** N_D ≥ 3.9×10⁶ for ε = 1 and 6.9×10⁸ for ε = 0.1 (m = d_a = 2, B = 0.35).
- **Consequence.** At 100–200 comparisons the bound 2β₁s̄₁ is 3 to 40 logit units while the utility range is at most 2(B_g + B_a). The theorem says nothing about the planned experiments, with or without burn-in. The experiments will have to use a heuristic multiplier; my runs suggest the stated β is conservative by a factor of 4 or more.
- **Acceptable for ICML?** As an asymptotic theory result, yes: Kayal et al. have an unquantified T₀ with the same κ-dependence, and Li–Lu–Zhou have a d³ burn-in. It is not acceptable to leave the reader thinking the theorem covers the experiments. Line 1390 ("far below this unless utilities are scaled so that B_g + B_a ≲ 1") is too optimistic: even B_g + B_a = 0.1 needs thousands.

### 6.2 Rate Γ/√N

- T1 alone would be read as a step back from Kayal et al. (ICML 2025), and equal to Pásztor et al. (Theorem 6 there: O(γ_T^D √T) `[SRC]`).
- For Matérn kernels T1 needs p < ½, that is ν > max{m, d_a}/2, and is vacuous otherwise. T1' needs ν > max{m, d_a}. Kayal et al. claim every ν > ½. If k_a is a generic Matérn kernel on all d coordinates this is ν_a > d/2 for T1.
- With T1', Lemma A.5 and the documented gap in Kayal's proof, the package is defensible: the paper would have the first complete proof of the √(Γ log|X|/N) rate for this estimator, at the price of an explicit burn-in.

### 6.3 Most valuable strengthening in about two weeks (ranked)

1. **Fix Remark 4.5 and make the Kayal claim unassailable.** Delete item (3); add the two quotes and the small-λ counterexample; check the PMLR version; write to the authors. Two days.
2. **Make T1' the headline for finite Xc and add the (LOC)-only form** (Sec. 4.3): one theorem whose multiplier is √(log|Xc|) + κρ·σ^max-type correction, which recovers T1's rate early and Kayal's rate late. Then state the continuous-X corollary through Lemma A.7 with rate √(Γ(m + d_cov) log(1/ε)/N). This removes the "why are you weaker than Kayal" objection in one statement. Three to four days, no new mathematics.
3. **State the no-burn-in bound (Remark 4.3(d)) inside the theorem**, and report the numerical burn-in honestly with a table like Sec. 6.1. One day.
4. **Repair Proposition 4.12** (Sec. 7.4). One day.
5. **Empirical calibration study**: coverage of the widths with β scaled down, at 100–200 comparisons, to justify the multiplier used in experiments. Two to three days.
6. Not achievable in two weeks: removing the Γ³ burn-in; localising κ for outcome comparisons; replacing κ₁² in the burn-in by a self-concordance argument.

---

## 7. Special cases, d-dependence, outcome comparisons

### 7.1 m = 0 versus Kayal's Corollary 4.4 `[SRC]` `[RE-DERIVED]`

- Kayal's statement as quoted at lines 674–677 matches the source: bound 2β_(R) C √(RΓ_{4λ}(T)/T), β_(R) = L(B + √((6/λ) log(2R|X|/δ))), C = 2√(2/log(1 + 4/(6λ))), T ≥ T₀.
- C² = 8/log(1 + 4/(6λ)) = 2c₄(6λ) = 15.66 at λ = 1 `[NUM]`. c₄ is increasing in τ, so c₄(κ_Rλ) ≤ c₄(6λ).
- Units: p ≤ Δ/4 (Proposition 4.11) absorbs L = ¼. (κ_R/2) log(8R|X|²/δ) ≤ 6 log(2R|X|/δ) holds for κ_R < 6 and R ≥ 2 (0 violations on a grid `[NUM]`). Γ_{κ_Rλ}(N_R) ≤ Γ_{4λ}(T).
- So T1' at m = 0 does reproduce Corollary 4.4 with L = ¼, up to the second-order term, and under extra conditions the text lists: (LOC)/(SO), and a round-1 burn-in with a uniform multiplier and κ₁ = κ(2B_a) instead of Kayal's κ at the true f. Correctly stated.
- T1 at m = 0 does not recover Kayal's rate. Correctly stated.

### 7.2 a ≡ 0 `[RE-DERIVED]`

Correct. With n_D = 0 every sampled feature is an outcome feature without misspecification, s_r = 1 + w̄, the elimination still needs the additive 2w̄, and Lemma A.6(a),(e) give the c₄ variance bound. The remark that T1's requirement n_D ≥ 1 is used only in part (iii) is right.

### 7.3 Does human effort depend on d?

Places d could enter T1's human terms, checked one by one:

- **Uniform bound.** Lemma A.4 controls ‖θ̂ − θ*‖_V, so it is uniform over all ψ with no covering. No d.
- **Width at survivors.** Lemma A.2(c), no covering. No d.
- **Γ^a.** Depends on the domain of k_a: d_a if k_a acts on d_a known coordinates, d otherwise. For SE the hidden constants grow quickly with dimension; for Matérn the exponent does.
- **B_a and κ₁.** B_a is the RKHS norm of a over a d-dimensional domain; κ₁ = κ(2(B_g + B_a)) is exponential in it and multiplies the burn-in as κ₁².
- **Simulation side.** γ^x, β_h, and the requirement w̄⁺ ≲ 1/(κ₁√G₁): simulations only.
- **Computation.** Exact max-variance search and elimination over a continuum.

Verdict: the qualified statement at lines 560–565 ("not at all, beyond γ^a itself") is true if "and B_a" is added. The Summary (lines 138–139, "d enters only the simulation term") and the subsection title (line 359) overstate it. **Fix:** "no |X|, no covering number; d enters the human terms only through γ^a and B_a".

### 7.4 Outcome comparisons and Proposition 4.12

- **No rate benefit: correctly derived.** With N_O = 0, (eq:sbar) and Γ̄_R give the same form with Γ^y(N_D) + Γ^a(N_D). Outcome comparisons only swap Γ^y(N_D)/N_D for c'Γ^y(N_O)/N_O.
- **Allocation algebra: correct.** Cauchy–Schwarz minimum, the two allocations, c' ∈ [1, 1 + 2/τ], and the equivalence ϱ² + 2ϱt < 1 ⇔ ϱ < √(1 + t²) − t all check.
- **Gap in the "iff" (lines 732–737).** The comparison is at a fixed v = s̄². At a fixed accuracy ε, v ≍ ε²/β_R², and β_R differs between the two allocations:
  - Under T1 the mixed allocation has Γ̄_R = Γ^y(N_O) + Γ^y(N_D) + Γ^a(N_D) against Γ^y(N_D) + Γ^a(N_D); the required v shrinks by up to (Γ_a + 2Γ_y)/(Γ_a + Γ_y).
  - Outcome comparisons in the last round change κ_R to κ(5/4 + w̄ + 2 min{B_g, B_a}), which changes τ, c₈, c' and β_R. The text admits this in item 4 (lines 759–763) but the proposition's conclusion ignores it.
  - Both effects make mixing less favourable than the stated condition.
- **"Never when c_O ≥ c_D"** is a property of the min{·,·} bound, not of the problem. The text says "bound-implied"; keep that qualifier everywhere.
- **Fix:** state the proposition as a comparison at fixed (v, κ_R); or state it under T1' with min{B_g, B_a} small, where β does not depend on Γ; or carry Γ̄_R and κ_R through and give the corrected threshold.

---

## 8. Borrowed results: verification status

| Citation in the draft | Status | What the source says |
| --- | --- | --- |
| Kayal et al. 2025, Thm 4.1, Cor 4.4, Cor 4.5, Thm 4.7, App. B–C | `[SRC]` verified (arXiv v1) | As quoted in the draft; see Sec. 5 |
| Bogunovic & Krause 2021, Lemma 1 | `[SRC]` verified | β_t = σλ^{−1/2}(2 ln(1/δ) + Σ ln(1 + λ⁻¹σ_{t'−1}(x_{t'})))^{1/2} + B, uniform in x and t (the source prints σ without a square inside the sum) |
| Bogunovic & Krause 2021, Lemma 2 | `[SRC]` verified | \|μ_t(x) − μ*_t(x)\| ≤ ε√t σ_t(x)/√λ |
| Chowdhury & Gopalan 2017, Theorem 2 | `[SRC]` verified | \|μ_{t−1}(x) − f(x)\| ≤ (B + R√(2(γ_{t−1} + 1 + ln(1/δ)))) σ_{t−1}(x), with λ = 1 + η. Different form from β_h; the draft does not rely on it |
| Pásztor et al. 2024, Thm 2, Cor 5, Lemmas 12–14 | `[SRC]` verified by statement and by position in a shared counter | Lemma 12 is for norm-B-bounded θ with κ = sup_{a ≤ B} 1/μ̇(a); Lemma 14: Σσ² ≤ 8γ^D/log(1 + 4/(λκ)); regret theorem (Theorem 6) is O(γ^D_T√T) |
| Li, Lu & Zhou 2017 | `[SRC]` verified: **Theorem 1** | Needs λ_min(V_n) ≥ 512 M_μ²σ²κ⁻⁴(d² + log(1/δ)); then \|x'(θ̂ − θ*)\| ≤ (3σ/κ)√(log(1/δ))‖x‖_{V⁻¹} w.p. 1 − 3δ. SupCB-GLM (Theorem 3 in the arXiv source order) needs T₀ = Ω(σ²κ⁻⁴ max{d³, log(TK/δ)/d}) |
| Vakili, Khezeli & Picheny 2021 | `[SRC]` verified: **Corollary 1 and the remark after it** | Matérn-ν (ν > ½): γ_T = O(T^{d/(2ν+d)} log^{2ν/(2ν+d)} T); SE: γ_T = O(log^{d+1} T). Stated under their eigenfunction assumptions |
| Srinivas et al. 2010 (SE rate) | **Could not verify** (arXiv returned no source) | `[MEMORY]`: Theorem 5 gives O((log T)^{d+1}) for SE and O(d log T) for linear. Suggest citing Vakili et al. for the SE rate as well |
| Abbasi-Yadkori, Pál & Szepesvári 2011 | **Could not verify** (not reopened) | `[MEMORY]`: Theorem 1 is the self-normalised bound for vector-valued martingales. The draft does not rely on it |
| Steinwart & Christmann 2008, Thm 4.21 | **Could not verify** | `[MEMORY]`: feature-map characterisation of an RKHS. Used only for Lemma 2.1(b) |

---

## 9. Smaller items

- **Line 1390, "this is > 10⁴ squared".** κ(5) = 150.4, so κ₁² ≈ 2.3×10⁴. Reword to "κ₁² > 10⁴".
- **Lemma 2.3 is tight** for antipodal duels under a linear kernel `[NUM]` (dueling gain equals the bound to three decimals for p = 2, 5 and n = 50 to 5000). The factor-2 change of (τ, n) cannot be improved in general.
- **Lemmas 2.3 and 2.4 `[NUM]`:** 3000 random instances (linear, SE, Matérn-5/2; near-ties; repeated points; τ from e⁻⁴ to e³): no violation.
- **Intermediate rounds.** The final bound uses round 1 (burn-in) and round R only. For the bound, R = 2 is optimal; say so, since Kayal's schedule suggests otherwise.
- **Known constants.** κ_r, Θ_r and the elimination rule all use w̄, hence L, B_h, σ_S. A wrong L silently invalidates θ* ∈ Θ_r. Already listed as open issue 8; worth a sentence in the theorem.
- **Constants in C1** (the author's open issue 11): 320 = 16·20, √(120 G) = √(2·6·10·G), √(30 G) = ½√(120 G), and κ₂ ≤ κ(1.3) < 6, c₈ < 10 all recomputed and correct.

---

## 10. Scripts and outputs

All in `/global/u2/i/istewart/prefBO/code/review_checks_theory/`; each ran in under two minutes on two threads.

| Script | Output | What it checks |
| --- | --- | --- |
| `r09_ig_and_constants.py` | `r09_ig_and_constants.out` | Lemmas 2.3, 2.4; κ, sup\|μ̈\|, c_a constants; the T3(b) and Kayal multiplier inequalities; size of Proposition 4.2 and C1(a) |
| `r09_alg_T1.py` | `r09_alg_T1.out` | Algorithm 1 (option U) end to end: Ω₀, uniform widths, survival of x*, regret bound, Lemma A.2/A.6 assertions |
| `r09_bi_threshold.py` | `r09_bi_threshold.out` | Round-1 length at which the data-dependent (BI) holds |
| `r09_lemmaP_sim_kayal.py` | `r09_lemmaP_sim_kayal.out` | Lemma A.5 parts (a), (b) and the second-order inequality; Lemma A.3 band; Kayal Theorem 4.7 at small λ |

Not tested numerically: option (P) end to end (Lemma A.5 was tested in isolation); kernels other than linear inside the full algorithm; nonconvex Y; continuous candidate sets.
