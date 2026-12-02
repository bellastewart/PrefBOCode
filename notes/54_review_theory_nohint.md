# 54 — Adversarial review of notes/53 and paper/theory_nohint.tex (Prop. NH1–NH5) (2026-12-01)

Reviewer: theory (adversarial). I did not edit any file except this one, and I contacted nobody.

Read: notes/53; paper/theory_nohint.tex; paper/icml/sections/app_theory_main.tex (model, Alg. B.1, Thm T1 and
its proof l.1346–1435, Cor. net, Lemma net, Cor. C1, Fact ig, Cor. kernels, "where each theorem is non-vacuous",
Cor. m0); app_theory_setting.tex (Lemma S:lem:rkhs, Thm S:thm:sep, Prop. S:prop:ND and its proof).

Labels: **CONFIRMED-ERROR** (a stated claim is false, or the proof does not give it), **GAP** (a claim is unproved
or needs a hypothesis it does not state), **CONCERN** (wording or status that misleads), **OK** (checked).

---

## A. Proposition NH1 (any split) and the residual reduction

**1. OK: NH1 is correct.**
- The proof of T1 (l.1368–1435) uses θ* only through (P1) θ* ∈ Θ_B (in (b₁) and Lemma P), (P2) the band
  |U(x) − U(x′) − ⟨θ*, ψ̂⟩| ≤ w̄ (in (a_r),(c_r)⇒(d_r) and (b_r)), and (P3) 𝒢_r-measurability. I checked each.
- With N_O = 0 there are no outcome features, so (b_r) for r ≥ 2 needs only |⟨θ₁, ψ̂⟩| ≤ 1 + w̄_in. This is what
  the draft shows.
- (b₁) holds: s₁ = 2(B_g + B_a) bounds |⟨θ, ψ̂^D⟩| for every θ ∈ Θ_B.
- The joint model represents U − g∘ĥ **exactly** when r̂ ∈ H_ka. The g-slot reads g at ĥ(x) ∈ 𝒴, and the a-slot
  reads r̂(x). The g-slot picks up no Lipschitz × ĥ-error term, because that term has moved into r̂.
- The price is entirely the hypothesis ‖r̂‖_ka ≤ B_a, and B_a is an **input** the algorithm needs (see 3).
- The event bookkeeping (δ/2 + δ′) is right: 𝓔_S is used only in (i) and in Lemma missp.

**2. CONCERN (makes NH3 too strong): NH1 is stated more narrowly than its proof allows.**
- With N_O = 0, nothing in the proof needs the g-slot to be the *true* g. Any θ = (g′, r₁) with ‖g′‖_ky ≤ B_g
  satisfies (P1)–(P3), with r₂ := U − g′∘ĥ − r₁.
- Regret is measured in U, and P2 is about differences of U. Outcome comparisons, the only place that pins g′ = g
  (A4), are absent.
- Proposed restatement: "Let g′ ∈ H_ky with ‖g′‖ ≤ B_g and r₁, r₂ be measurable functions of the simulation data with
  U − g′∘ĥ = r₁ + r₂ …"
- This strengthens NH1 and **weakens NH3** (finding 8).

**3. GAP: the absorbed norm in split (b).**
- NH2 (linear g, H_kx ⊆ H_ka) is correct. I checked the step ‖V⁻¹Φᵀε‖_kx ≤ ‖V^{−1/2}‖_op ‖Φᵀε‖_{V⁻¹}
  ≤ λ_S^{−1/2}‖Φᵀε‖_{V⁻¹}. The resulting bound matches β_h of (M:eq:betah).
- **Consequence 1: absorption gives no constant advantage over having no simulator.** With k_a = s²k₀ we have
  c_xa = c_x0/s. In k₀-units the bound is ‖r̂‖_{k₀} ≤ s + c_x0‖b‖₁β_h, and β_h ≥ B_h. So under split (b) the d-dim term
  has constant ≳ (s + c_x0‖b‖₁B_h)^{d/ν}, i.e. **of order B_h^{d/ν}**. That is the no-simulator constant of NH5(iii).
  So in the regime where ĥ is poor (the only regime where (b) beats (a)), the upper bound gives the simulator no
  advantage in the constant.
- **Consequence 2: B_a is unknown in split (b).** The algorithm needs B_a ≥ ‖r̂‖, and r̂ is a random function of the
  simulation data. NH2 supplies a deterministic bound only for linear g with nested RKHSs (ν_x ≥ ν for Matérn).
- **Consequence 3: nonlinear g is open.** For nonlinear g, r̂ ∈ H_ka is an assumption, and the draft says so (OK).
- **Consequence 4: the true residual norm is not "does not shrink".** It can be much smaller than the bound.
  - The bias part λ_S V⁻¹h → 0 pointwise in N_S.
  - The noise part's RKHS norm *grows* like √γ̂ at fixed λ_S.
  - So "does not shrink" is a statement about the bound and should be worded that way.
- No rate theorem is proved for split (b). NH5(i) uses split (a).

## B. Proposition NH5(i) (upper bound)

**4. OK, modulo (IG): the s-scaling and the exponent algebra.**
- Lemma NH4 is correct: the norm scales by 1/s, d_ka = s·d_k0, and Γ^{s²k₀}_τ = Γ^{k₀}_{τ/s²}.
- Under (IG), Γ^a₄(N)/N ≤ C₀ s^{2p} N^{−(1−p)} log^q. The algebra 2p/(1−p) = d/ν and 2/(1−p) = 2 + d/ν is right.
- Monotonicity in s of BI⁺, LOC and the SO sample-size form holds: Γ and G₁ decrease in s, and κ₁ = κ(2(B_g + 1)) does
  not depend on s.
- p, p_y < 1/3 ⇔ ν > d, ν_y > m, as in Cor. kernels. (IG) is plausible: it is the same projection argument as
  Vakili et al. with n/τ in place of n. It is correctly labelled an assumption. Its C₀ may grow exponentially in d.

**5. CONFIRMED-ERROR (minor): "constants … not on s or B_h" is false for B_h.**
- **First route, through the net.** log|X_c| contains m·log(1 + 8B_g L_y ϱ_𝒴/η), with ϱ_𝒴 = √m·B_h for
  𝒴 = [−B_h, B_h]^m (Cor. net). So β̄² carries log B_h.
- **Second route, through (IG) for k_y on [−B_h, B_h]^m.** A Matérn kernel with fixed ℓ_y on a domain of diameter
  ∝ B_h has information gain that grows with B_h/ℓ_y. So C₀′ in the g-term depends on B_h, polynomially in general.
- Fix: replace "not on s or B_h" with "not on s; on B_h only through log|X_c| and through C₀′ (the information gain of
  k_y on [−B_h, B_h]^m)".
- In addition, N_S depends polynomially on B_h and on 1/ε. It must satisfy w̄⁺ ≤ min{ε/12, N_D^{−1/2}} with
  N_D ≍ ε^{−(2+d/ν)}, which needs ν_x > d/2. This should be said next to any "the simulator buys a factor" sentence.

**6. GAP: (i) requires ĥ to be accurate. That is the regime the truss pass was not in.**
- (i) is proved with split (a), so it needs sup-norm accuracy of ĥ of order ε·N_D^{−1/2}·… (w̄√N_D ≤ 1).
- The s^{d/ν} constant is therefore a statement about the **accurate-simulator** regime. Combined with finding 3, the
  theory gives:
  - an accurate ĥ → constant s^{d/ν};
  - a poor ĥ → either an amplified band (a), or a constant of order ‖a + δ_ĥ‖^{d/ν} ≲ B_h^{d/ν} (b, bound only).

## C. Lower bounds NH5(ii), (iii) and the "constant, not exponent" reading

**7a. OK: the instantiations are valid.**
- (ii)-first is Prop. S:prop:ND(d) with 𝒥 = [d]. Its instances are (h°, 0, a_j) with g = 0, which is admissible
  (0 is L-Lipschitz). "Even knowing h" is therefore handled, but **trivially**: with g = 0 the simulator and h carry no
  information. The bound is the PBO lower bound on a with norm s, which is correct and worth saying.
- The bump scaling is the standard Bull-type construction: amplitude ε at width w costs Matérn-ν norm ∝ ε·w^{−ν}, so
  M ≍ (s/ε)^{d/ν} bumps at ε^{−2} each. It was already reviewed in notes/09–11.
- (ii)-second (ND(b)) and (iii) (sep(ii), instances with a = 0, g = π₁) lie in Θ_s.

**7b. CONFIRMED-ERROR: "the simulator changes the constant, never the exponent" (title of NH5, Reading, note §2,
main-text summary).**
- (ii) and (iii) have different exponents: 2 + d/ν versus 2 + d/ν_x.
- If ν_x < ν, the upper bound with the simulator, (i), has a strictly smaller ε-exponent than the lower bound without
  it, (iii). Example: d = 2, ν = 3, ν_x = 1.5 gives 2.67 versus 3.33. So the simulator **does** change the exponent.
- If ν_x ≥ ν, a no-simulator learner still faces a ∈ H_{k₀}, so both exponents are 2 + d/ν.
- The Reading's "with ν_x = ν" qualifier is in the text, but the title, the note and the main-text summary drop it.
- Correct statement: "Without the hint, no learner removes d from the exponent (ii). With ν_x = ν, the gap between
  (i) and (iii) is in the constant only."

**7c. CONCERN: "the simulator buys a factor ~(B_h/s)^{d/ν}, which can be large in high d".**
- This divides an upper bound, (i), by a lower bound, (iii). The d-dependent constants are uncontrolled: C₀(d), the
  polylog power (β̄²)^{1/(1−p)} with β̄² ∝ (m+d)log(1/ε), 4^{−d}, and C_φ(d,ν,ℓ)^{d/ν}. They are of the same
  e^{O(d)} type as the claimed gain.
- So "large in high d" is exactly the regime where the comparison is not established. It also excludes the extra
  g-term and N_S.
- s and B_h also live in different spaces and units: a's k₀-norm in U-units, versus h's k_x-norm in y-units with
  g = π₁. The comparison is meaningful only for g = π₁ (L = 1) and ν_x = ν.
- State it as "for fixed d, as ε → 0, and ν_x = ν".

## D. Lemma NH3 and the hint remark

**8. CONFIRMED-ERROR in interpretation (the lemma as stated is correct).**
- NH3 proves: every split *with the g-slot fixed to the true g* has w̄_in ≥ osc_𝒥(r̂).
- By finding 2, with N_O = 0 the g-slot can be any g′. The correct floor of the bound is

  w̄_in ≥ inf_{‖g′‖≤B_g} osc_𝒥(U − g′∘ĥ),

  which can be much smaller. Example: if ĥ = φ∘h on the relevant range with φ invertible and g∘φ⁻¹ ∈ H_ky(B_g), the
  floor is 0.
- So "the hinted model has no term in which design comparisons could store this error" (Rem. NH:rem:truss, note §4)
  is **false as stated**. The g-slot, learned on ĥ-inputs from design comparisons, can store any part of δ_ĥ that
  factors through ĥ.
- On the trusses ĥ overshoots. A monotone overshoot is partly of this kind. Whether it is fully of this kind is
  unmeasured.
- Status: even corrected, this is a **lower bound on an upper bound**, i.e. a statement that the model class cannot
  represent U. It is not a regret floor for any learner, since regret can be 0 under misspecification if the argmax is
  preserved.
- The appendix says this once (OK). The main-text summary ("leaves a term that no number of comparisons removes")
  drops it (CONCERN, overclaim).
- The diagnostics cited (notes/40–41) were on ours_v3 **with** outcome comparisons, where N_O > 0. There NH1/NH3 do
  not apply, because NH1 needs N_O = 0. With outcome comparisons, g′ is pinned towards g, so the fixed-g reading is
  closer there, but it is unproved.
- Proposed status: "Remark (heuristic reading): under A7 the bound of Prop. NH1 keeps a term
  2·inf_{g′} osc_𝒥(U − g′∘ĥ) at every N_D."

## E. Main-text summary (note §7) and "what the theory explains" (note §4, Rem. NH:rem:budget, NH:rem:truss)

**9. CONFIRMED-ERROR / overclaim in the drafted main-text summary.** Problems in order:
- **(a)** "design comparisons can learn the outcome model's errors" holds only if r̂ ∈ H_ka with a *known* bound.
  This is proved for linear g only, and then the bound is of B_h-scale (finding 3).
- **(b)** "Ω(B_h^{d/ν}…) without it" should read d/ν_x.
- **(c)** "our method attains the first order up to logarithms" is wrong on four counts:
  - it holds up to *d-dependent constants* as well, not only logs;
  - "our method" is idealised PM-MR (known s and B_a, frozen ĥ, net, R = 2, N_S growing polynomially in 1/ε), not
    the GP method run in the experiments, which refits hyperparameters and ĥ;
  - it needs ν > d, while the experiments use ν = 5/2 with d = 25–120. In that regime the kernel corollaries give
    **no** upper bound at all (ν ≤ d/2);
  - it is proved via split (a), i.e. with an accurate ĥ.
- **(d)** "So without the hint the simulator shrinks the constant, not the exponent" is false for ν_x < ν (7b).
- **(e)** "leaves a term that no number of comparisons removes" should read "…of the bound" and use the inf over g′
  (finding 8).
- **(f)** "which matches the truss diagnosis" fails twice: the diagnosis was on the outcome-comparison variant, and ĥ
  was refit during the comparisons.

**10. CONCERN: note §4 row 1 says "Covered regime now has a theorem".**
- The truss configuration is not covered on four counts:
  - ν = 5/2 ≪ d;
  - ĥ is poor, so split (a) gives a large amplified band;
  - split (b)'s constant is B_h-scale and no rate is proved for it;
  - hyperparameters are fitted.
- The row's own text then says "vacuous", which is honest. The headline contradicts it.
- Replace with: "The configuration has a theorem in a different regime (ν > d, accurate ĥ). It does not cover the
  truss runs."

**11. OK: Rem. NH:rem:budget (1) and (2) are literal.**
- They say "neither predicts nor explains" and "a comparison of upper bounds with uncomputed constants".
- The crossover algebra is right: since p > p_y, c_y N^{(p_y−p)/2} decreases.
- Add to (2) that the s^p term requires the split-(a) simulation budget.
- "Not at 20 … consistent, not predicted" is acceptable as worded.

**12. OK: the lifted-d=50 "testable prediction" is correctly marked as unmeasured.** Reword it with the g′ floor
(finding 8).

## Proposed corrected statements

- **NH1:** allow any g′ with ‖g′‖ ≤ B_g in θ₁ (N_O = 0).
- **NH5 title:** "Without the hint, no learner removes d from the exponent".
- **NH5(i):** append "constants depend on B_h through log|X_c| and the information gain of k_y on [−B_h, B_h]^m; N_S
  grows polynomially in 1/ε and B_h; the s^{d/ν} constant is for split (a), i.e. an accurate ĥ".
- **NH5 Reading:** "For fixed d, ν_x = ν and ε → 0, the gap between (i) and (iii) is the factor (B_h/s)^{d/ν} up to
  d-dependent constants that are not compared. If ν_x < ν the simulator also improves the exponent."
- **NH3 → Remark:** floor 2·inf_{g′} osc_𝒥(U − g′∘ĥ), stated as a property of the bound.
- **Main text (one sentence, replacing §7):** "Without the hint, design comparisons can in principle absorb the outcome
  model's error, but no learner then removes d from the exponent of 1/ε (App. B.NH). For smooth kernels (ν > d, not
  our experimental setting) and an accurate simulator, our idealised algorithm matches that lower bound's order up to
  logarithmic and d-dependent factors."
- Drop "which matches the truss diagnosis" from the main text. Keep Rem. NH:rem:truss only as an appendix "reading",
  with the g′ correction and the N_O > 0 caveat.

## Bottom line

**(b) usable with stated corrections, but in the appendix; the main text gets one corrected sentence.**

- NH1, NH2 and NH4 are correct.
- NH5(ii) and (iii) are valid instantiations.
- NH5(i) is correct modulo (IG), apart from the B_h-independence claim.
- The "constant, not exponent" headline (7b), the NH3 interpretation (8), the drafted main-text summary (9) and the
  claim that this theory covers or explains the truss pass or the hint failure (6, 10) are **(d) not usable as
  written**.
- The truss/hint link is at most **(c)**: an appendix remark that is a consistent reading, not a test.
