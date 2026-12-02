# 53 — Theory for the no-hint {S,D} configuration (the one that passed on the trusses) (2026-12-01)

Author: theory. I did not edit the paper and contacted nobody. The deliverable is the LaTeX block
`paper/theory_nohint.tex`, a `\subsection` meant for App. B after `app_theory_main.tex`, before "Open issues". It
uses only existing macros and labels, and new labels are prefixed `NH:`. A scratch copy of the paper with the block
`\input` after `app_theory_main` compiles with 0 errors, 0 undefined references and only the 2 existing overfull
boxes (1.4 pt, 1.8 pt). Build dir: `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/nhbuild`.

This answers notes/52's "most damaging review": the truss pass is in a regime where our corollary gives no d-free
guarantee. The note below says what *can* be proved for that regime, and how strong it is.

**Status: needs an independent refutation attempt before the paper relies on it** (per the project rule). The parts
most worth attacking are listed in §6.

---

## 1. Setting

- A1–A5 as in App. A. **No A7.** k_a is a kernel on all d variables.
- Learner: PM-MR (Alg. B.1) with n^O_r = 0 in every round (the {S,D} core), written PM-MR-SD(B_a, w̄_in). It is
  Alg. B.1 with a supplied band w̄_in in place of the w̄ that line 3 computes.
- Residual: r̂ := U − g∘ĥ = a + δ_ĥ, with δ_ĥ := g∘h − g∘ĥ.
  - g here is the true trade-off, learned jointly (Route B).
  - A residual against a *fixed* ĝ would be Route A, whose g-error is amplified (Rem. B "Route A"). With N_O = 0
    there is no separate ĝ anyway.
  - So the brief's "r = U − ĝ∘ĥ" becomes "U − g∘ĥ with g learned together with r".

## 2. Statements (exact forms are in the .tex)

**Prop. NH1 (any split of the residual).**
- Hypothesis: r̂ = r_1 + r_2, with both parts functions of the simulation data. On an event of probability
  ≥ 1−δ′, ‖r_1‖_{k_a} ≤ B_a and 2 sup|r_2| ≤ w̄_in.
- Conclusion: with probability ≥ 1 − δ/2 − δ′, Thm B.5 (ii)–(iv) hold with θ* → (g, r_1) and w̄, w̄⁺ → w̄_in. In
  particular, under (BI) and (LOC),

  U*_c − U(x̂) ≤ C_R [ √(Γ^a(N_D)/N_D) + √(Γ^y(N_D)/N_D) ] + A_R·w̄_in,

  with B = √(B_g² + B_a²) and κ_R = κ(5/4 + w̄_in) < 6. The same holds for Thm B.6 (T1-U).
- Two splits matter:
  - (a) r_1 = a: this is Thm B.5 with N_O = 0.
  - (b) r_1 = r̂, w̄_in = 0 (**absorption**): no simulation term, no amplification A_R, and no requirement
    w̄√N_D ≤ 1. The price is the hypothesis ‖a + δ_ĥ‖_{k_a} ≤ B_a.

**Lemma NH2 (absorbed norm, linear g).**
- Hypotheses: g(y) = ⟨b, y⟩, ĥ = kernel-ridge mean with μ(X) ⊆ Y, and H_kx ⊆ H_ka with ‖·‖_ka ≤ c_xa‖·‖_kx.
- Conclusion: on the simulation event, ‖h_j − ĥ_j‖_kx ≤ β_h. Hence ‖δ_ĥ‖_ka ≤ c_xa‖b‖₁β_h.
- Point: absorption turns a sup-norm error that shrinks with N_S into an RKHS norm that does **not** shrink (β_h ≥ B_h).
  - Split (b) is better when ĥ is bad, as on TRUSS72.
  - Split (a) is better when simulations make w̄ small.
- For nonlinear g, δ_ĥ ∈ H_ka is an assumption. A Sobolev composition argument is expected but not done.

**Lemma NH3 (hint floor).**
- Under A7 with set 𝒥, every admissible split has w̄_in ≥ osc_𝒥(r̂) := sup{|r̂(x) − r̂(x′)| : x_𝒥 = x′_𝒥}.
- So the bound is ≥ 2·osc_𝒥(r̂) at every N_D.
- osc_𝒥(r̂) has two sources: a's dependence outside 𝒥 (misspecified hint) and δ_ĥ's dependence outside 𝒥 (generic).
- This is a lower bound on the *bound*, not on every hinted learner's regret.

**Lemma NH4 (amplitude).** For k_a = s²k_0 (s ≤ 1):
- ‖f‖_{k_a} = ‖f‖_{k_0}/s;
- Γ^{k_a}_τ(n) = Γ^{k_0}_{τ/s²}(n) ≤ Γ^{k_0}_τ(n).

The proof is two lines.

**Prop. NH5 (without the hint the simulator changes the constant, not the exponent).**

Setup: X = [0,1]^d; Matérn k_0 (ν > 1), k_x (ν_x), k_y (ν_y); class Θ_s = {(h, g, a) ∈ Θ : ‖a‖_{k_0} ≤ s}, no A7.

- (i) **Upper bound.** Assume (IG), ν > d and ν_y > m. Then PM-MR-SD with k_a = s²k_0, B_a = 1 and a net reaches
  regret ε w.p. 1−δ on all of Θ_s with
  - N_D = Õ(s^{d/ν} ε^{−(2+d/ν)}) + Õ(ε^{−(2+m/ν_y)});
  - a burn-in and ε₀ independent of s;
  - constants free of s and B_h.
- (ii) **Lower bound with the simulator.** Every {S,O,D}-learner (even one knowing h) needs
  E N_D ≥ 4^{−d}(s/(2C_φ ε))^{d/ν}/(8ε²). This is Prop. A.ND(d) with 𝒥 = all coordinates. Every {S,D}-learner also
  needs Ω(ε^{−(2+m/max(ν_y,1))}) (Prop. A.ND(b)).
- (iii) **Lower bound without the simulator.** Every {O,D}-learner needs
  E N_D ≥ 4^{−d}(B_h/(2C_φ ε))^{d/ν_x}/(8ε²), whatever s. This is the proof of Thm A.sep(ii), whose instances have
  a = 0.

Reading:
- For fixed d and ε → 0, (i) and (ii) match in the exponent 2 + d/ν and in the factor s^{d/ν}. This holds up to
  polylogs and d-dependent constants, which differ between the two bounds.
- Without the simulator the constant is B_h^{d/ν_x}.
- So the simulator buys a factor ~(B_h/s)^{d/ν} in human comparisons, which can be large in high d, and costs an extra
  d-free term for g. It never changes the exponent. Only A7 does that.

**(IG)** is an *assumption*: γ^{k_0}_τ(n) ≤ C_0 (n/τ)^p log^q(e + n/τ), with p = d/(2ν+d), for all τ.
- The eigendecay proof (Vakili et al.) should give this. I did not re-derive the τ-dependence from the source.
- Fact B.ig states only fixed τ.
- For n ≤ τ it holds trivially, with C_0 ≥ ½.

## 3. Proofs: what is complete and what is a sketch

- **NH1: complete.**
  - The T1 proof uses A1 and Lemma B.missp only through three properties: (P1) θ* ∈ Θ_B; (P2) |U(x) − U(x′) −
    ⟨θ*, ψ̂⟩| ≤ w̄; (P3) θ* is 𝒢_r-measurable.
  - All three hold for θ_1 = (g, r_1), w̄_in. The conditional lemmas (SN, U, P) need θ* only through u_i, ‖θ*‖ and
    H = ∇²L(θ*), and all of these are 𝒢-measurable because r_1 is a function of the simulation data.
  - The simulation event is no longer needed, so the comparison events cost δ/2.
  - (b_r): |⟨θ_1, ψ̂⟩| ≤ 1 + w̄_in = s_r.
- **NH2, NH3, NH4: complete** (short).
- **NH5(ii), (iii): complete.** They are direct instantiations of the existing proved lower bounds; I checked their
  hypotheses: A7 trivially true with 𝒥 = [d]; instances in Θ_s; a = 0 for sep(ii); B_g ≥ ‖π_1‖_ky; L ≥ 1.
- **NH5(i): complete modulo (IG)**, at the Õ level of Cor. B.kernels.
  - Uniformity in s: by NH4, every budget threshold (BI+, LOC, the SO sample-size form, log|X_c| through the net
    metric s·d_{k_0} ≤ d_{k_0}, and κ_1 = κ(2(B_g + 1))) is implied by its s = 1 version.
  - Those thresholds are finite for p, p_y < 1/3, by the argument of Cors. B.kernels and B.ND.
  - The ε-solve uses Γ^a_4(N)/N ≤ γ^{k_0}_{2/s²}(2N)/N ≤ C_0 s^{2p} N^{−(1−p)} log^q, together with 2p/(1−p) = d/ν
    and 2/(1−p) = 2 + d/ν.
  - The Õ hides log(1/ε) powers: β̄² = O((m + d) log(1/ε)) from the net.
  - The proof gives the order but no explicit constants. This is the same level of rigour as Cors. B.kernels and
    B.ND.

## 4. What it says about the experiments

| experimental fact | what the theory says |
| --- | --- |
| Not told 𝒥, {S,D} beat PBO by ~1–2 s at n = 100 (notes/49 P1 +1.98 ± 0.29, P2 +0.94 ± 0.27) | **Covered regime now has a theorem:** Prop. NH1 (bound with the residual) and NH5 (constant ∝ s^{d/ν}, against B_h^{d/ν_x} without the simulator). This is not a d-free claim. The bounds are **vacuous** at these budgets and in this regime (ν = 5/2 ≪ d = 25–120 violates ν > d; the burn-in alone is 10³–10⁵ comparisons; ε_max is astronomically small). So it is a scaling statement and does not predict the 0.94. |
| Not at n = 20 (P1 +0.34 ± 0.49, P2 −0.01 ± 0.43) | **Consistent, not predicted.** The {S,D} bound has an extra d-free g-term, a longer burn-in (κ(2(B_g+1)) vs κ(2); Γ^y in G_1), and gains only in the constant of a slowly decaying d-dim term (p → 1). With p > p_y the bounds cross at some N* (c_y N*^{(p_y−p)/2} = s_U^p − s^p). Below N* the {S,D} bound is the larger one, and it never wins if s ≥ s_U. N* is not computable. |
| Told 𝒥, {S,D} not reliably better than PBO told 𝒥; 5/120 runs worse than the box centre, one at 333 | **Reading (Lemma NH3):** with the hint, the part of r̂ varying outside 𝒥 cannot be learned. On the trusses a is on 𝒥 by construction, so this part is osc_𝒥(δ_ĥ), the ĥ error. The bound keeps ≥ 2·osc_𝒥(δ_ĥ) at every N_D, and the corollary's precondition (ĥ accurate, paid in N_S) is what failed. notes/40–41: ĥ errors 4–50 sd; ĝ(ĥ) − ĝ(h) 5.6–10.3 latent units on average; overshoot global (41 % of uniform designs, one seed); told-𝒥 duels rejected cliff designs 392/593 times with no term to store it; removing the full-D â made the no-hint model catastrophic (r6). That is absorption (split (b)) observed. |
| Lifted d = 50, told 𝒥, big win | Consistent with the hinted corollary *if* ĥ's error outside 𝒥 was small. **Not measured; a testable prediction** (§5). |

**What it does NOT explain:**
- the magnitude 0.94 s;
- why {S,D} not told 𝒥 also beat PBO told 𝒥 (+1.17);
- the timing of the crossover;
- any per-run behaviour.

**Coverage caveats:**
- The truss diagnosis was run on the variant *with* outcome comparisons (ours_v3/_knownS), not on sdc/sdc_knownS.
- The method refits ĥ during the comparisons, which is not covered (Rem. B.sbc(d)).
- The method fits GP hyperparameters (amplitude, lengthscales) by marginal likelihood. The theory takes s and the
  kernel as known.
- The 5/120 told-𝒥 collapses of sdc_knownS were not diagnosed.
- PM-MR needs w̄_in as an input. A too-small band can eliminate x*. That mechanism is suggestive for "collapse", but
  not analysed and not claimed.

## 5. Checks that experiments could run (none run here)

1. **s vs s_U (falsification check of the "constant" story).**
   - In the frozen truss logs (hyperparameters are logged per notes/40), compare the fitted outputscale of â in `sdc`
     (not told 𝒥) with the outputscale of PBO's U-kernel in `pbo_v3`, on the same standardised scale.
   - NH5 explains the pass only if â's scale is smaller.
   - If it is not, the advantage comes from something the bound does not see. Candidates: the inductive bias of the
     m-dim g∘ĥ feature (notes/52 f.11: near-maximisers of g∘h are nearly optimal on 5/6 cells).
   - Caveat: notes/40 saw â(x_rec) of 2–14 latent units for ours_v3 (with OC), which argues *against* a small s there.
2. **Hint condition.** On the lifted d = 50 problems and on the trusses, measure sup over designs sharing x_𝒥 of
   |ĝ(ĥ(x)) − ĝ(h(x))| (a proxy for osc_𝒥(δ_ĥ)) at the end of the simulation phase. The prediction: small on lifted,
   large on TRUSS72.

## 6. Where an adversarial reviewer should push

- (P3) and conditioning in NH1. Is r_1 really 𝒢_r-measurable for *every* round, and are the conditional
  Hoeffding/SN steps unaffected when θ depends on the simulation data? I believe yes, because the simulation noise is
  independent of the labels and all lemmas are stated conditional on 𝒢.
- NH5(i) uniformity in s: is any threshold increasing as s ↓ 0? I found none: Γ, log|X_c| and G_1 all decrease.
- The (IG) assumption's τ-dependence.
- Lemma NH2's step ‖V^{−1}Φᵀε‖_kx ≤ λ_S^{−1/2}‖Φᵀε‖_{V^{−1}}.
- Whether the PBO comparison in Rem. NH:budget (Cor. B.m0 with kernel s_U²k_0) is fair. It assumes U ∈ H_{k_0}.

## 7. Main-text summary (2–3 sentences, for §3 after Cor. 3.4)

> Without the hint, the same algorithm with design comparisons only satisfies the bound of Theorem 3.3 with the
> residual U − g∘ĥ in place of a, so design comparisons can learn the outcome model's errors instead of carrying them
> as an amplified band (App. B.NH). The exponent of 1/ε then contains d for every learner. On a Matérn class, any
> learner with a simulator needs Ω(s^{d/ν}ε^{−(2+d/ν)}) design comparisons, where s bounds the part the simulator
> leaves unexplained, against Ω(B_h^{d/ν}ε^{−(2+d/ν)}) without it, and for smooth kernels (ν > d) our method attains
> the first order up to logarithms. So without
> the hint the simulator shrinks the constant, not the exponent. With the hint, an error of ĥ that varies outside the
> hinted variables cannot be learned and leaves a term that no number of comparisons removes, which matches the truss
> diagnosis (§5.7).

Suggested replacement for the Conclusion clause flagged in notes/52 f.1: "…removes d from human effort with the hint;
without it, the simulator reduces the constant but not the exponent (App. B.NH), which is the regime in which the
truss test passed."

---

## Revision after review (notes/54), 2026-12-01

**Status.** §§2, 4 and 7 above are **superseded** where they conflict with this section. The authoritative text is
`paper/theory_nohint.tex`, which is identical to `paper/icml/sections/app_theory_nohint.tex`.

Changes, by finding of note 54:

1. **f.2 (NH1 too narrow).** NH1 now allows any g′ with ‖g′‖_ky ≤ B_g in θ₁ = (g′, r₁), with
   U − g′∘ĥ = r₁ + r₂. With N_O = 0 nothing pins g′ = g. The proof notes this explicitly.
2. **f.3 (absorption).**
   - The NH2 wording now says the *bound* does not shrink with N_S; the true norm may be smaller, and we have no
     bound showing that.
   - New paragraph "What absorption buys": with k_a = s²k₀ and k_x = k₀, the absorbed k₀-norm is up to
     s + ‖b‖₁β_h ≥ ‖b‖₁B_h, which is of the order of the measured part. So **with a poor ĥ (split (b)) the bound
     shows no simulator advantage in the constant**.
   - Also stated: B_a is a required input, although r̂ is random. No rate is proved for split (b).
3. **f.5 (B_h).** Removed "constants free of B_h". NH5(i) now says the constants depend on B_h through log|X_c|
   (m·log(1 + 8B_g L_y √m B_h/η)) and through C₀′, the information gain of k_y on [−B_h, B_h]^m. N_S grows polynomially
   in 1/ε and B_h.
4. **f.6.** NH5(i) is titled and stated as "accurate ĥ (split (a))". The intro lists "(4) poor ĥ → no advantage in the
   constant". The intro also says plainly that nothing in the section covers the truss experiments: ν = 5/2 ≪ d, poor
   ĥ, ĥ refitted during comparisons, fitted hyperparameters.
5. **f.7b/7c ("constant, not exponent").**
   - Dropped throughout. NH5 is retitled "Without the hint, no learner removes d from the exponent".
   - The Reading now states the actual comparison. If ν_x < ν, the simulator *improves* the exponent
     (2 + d/ν < 2 + d/ν_x). If ν_x = ν, the gap is (B_h/s)^{d/ν} in the constant, for fixed d and ε → 0, up to
     uncompared d-dependent constants, with comparable units only for g = π₁.
   - "Large in high d" is removed.
6. **f.7b (d/ν vs d/ν_x).** NH5(iii) displays C_φ(d, ν_x, ℓ_x) and the exponent d/ν_x. It also notes that the
   (s, ν) bound follows from (ii).
7. **f.7a.** NH5(ii) states that the hard instances have g = 0, so the simulator carries no information on them.
8. **f.8 (NH3).**
   - The lemma is demoted to Remark NH:rem:hintfloor: w̄_in ≥ inf_{‖g′‖≤B_g} osc_𝒥(U − g′∘ĥ). It is stated as a
     floor of the *bound* (the model class cannot represent U), not a regret floor.
   - Added the example where the floor is 0 (ĥ = φ∘h).
   - Dropped "no term to store the error".
   - It states that the part of ĥ's error that varies outside 𝒥 and does not factor through ĥ was not measured, and
     that the diagnosis used the N_O > 0 variant, to which NH1 does not apply. Hence it is **not used to explain the
     truss results**.
9. **f.9/10.**
   - Removed "matches the truss diagnosis" and the whole truss-reading remark (former NH:rem:truss).
   - Removed "our method attains the first order", which was about the experimental method.
   - Row 1 of §4 should read: "The configuration has a theorem in a different regime (ν > d, accurate ĥ); it does
     not cover the truss runs."
10. **f.11.** Rem. NH:rem:budget (2) now says that the s^p term requires the split-(a) simulation budget.
11. **f.12.** The lifted-problem prediction was dropped with the truss remark. If revived, it must use the
    inf-over-g′ floor.
12. **(IG)** is labelled "Assumption (IG) (not proved here)", with C₀′ depending on diam(𝒴)/ℓ_y and C₀ possibly
    exponential in d.

**Main-text sentence (replaces the §7 summary; inserted in 03_theory.tex):**

> Without A7, a design-comparison-only version has a bound matching a lower bound for every learner only in an
> idealised regime ($\nu>d$, accurate outcome model), no $d$-free guarantee, and no coverage of our truss
> experiments (\cref{NH:sec}).
