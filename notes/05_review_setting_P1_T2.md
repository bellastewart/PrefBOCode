# 05 — Adversarial review of `paper/setting_and_identifiability.tex` (setting, P1, T2a, T2b)

Reviewed 2026-11-30, in the role of a sceptical ICML theory referee. The tex file was not edited.
Line numbers refer to `paper/setting_and_identifiability.tex`.

## 0. Bottom line

- **No fatal error found.** Every statement labelled Lemma / Proposition / Theorem / Corollary is true as
  stated and its proof goes through line by line. I tried to break each one analytically and, where
  it made sense, numerically (Section 7); nothing broke.
- **The problems are in scope and framing, not in the proofs.** Five major issues, all fixable:
  1. T2b's "three-action" upper bound is really a `{S,O}` (BOPE-type) learner on a class with `a = 0`.
     No class in the file shows the three-query method beating both extremes at once (M1).
  2. T2b(c) (`{S,D}` needs `Ω(ε⁻²)`) is true only because the hard instances have `osc(h) = 3ε`;
     it does not survive in any class with `a ≠ 0` (M2).
  3. The closing sentence of Theorem T2b claims a bound "without the simulator", but (a) is proved only
     for `{D}`-learners, not `{O,D}`-learners. One-line fix (M3).
  4. Remark `rem:T2a-interp`(1), "ties are the rule, not the exception", is false in the standard
     monotone-`g` case (M4).
  5. T2b(a) is attributed to the wrong construction; the bump lemma is Bull 2011 / Cai–Scarlett 2021,
     not Scarlett–Bogunovic–Cevher 2017 (M5).
- **Novelty of T2b(a):** I found no prior lower bound for kernelized dueling / preferential bandits
  under Bradley–Terry feedback. Kayal et al. explicitly call their comparison with the scalar-feedback
  lower bound informal. T2b(a) can be claimed, modestly (Section 5).

## 1. Verdict table

| Result | Lines | Verdict | Severity of worst issue |
|---|---|---|---|
| Lemma `lem:cp` (ceteris paribus iff additive) | 192–206 | correct | cosmetic (citation) |
| Lemma `lem:rkhs` (basic RKHS facts) | 247–271 | correct | — |
| Definition `def:learner`, noise model, `Θ` | 213–304 | sufficient for everything proved | cosmetic |
| Prop. `prop:P1` (i)(a),(b),(c) | 362–401, 440–473 | correct with fixes | minor |
| Prop. `prop:P1` (ii)(a)–(d) | 402–436, 475–504 | correct with fixes | cosmetic |
| Examples `ex:overlap1`, `ex:overlap2`, `ex:nooverlap` | 509–539 | correct with fixes | minor |
| Remark `rem:coverage` | 550–569 | correct; one cited fact not verified | minor |
| Fact `fact:feature` | 594–598 | correct; theorem number confirmed by secondary sources only | minor |
| Prop. `prop:composite` | 600–629 | correct | — |
| Theorem `thm:T2a` | 686–747 | correct | — |
| Corollary `cor:T2a` (a)–(e) | 749–782 | correct | — |
| Remark `rem:T2a-interp` | 784–807 | (1) overstated / wrong in the standard case; (4) understated | **major** (narrative) |
| Lemma `lem:div` | 837–863 | correct | cosmetic |
| Lemma `lem:kl` | 865–880 | correct | — |
| Fact `fact:fourier` | 890–902 | correct; attributions partly verified | minor |
| Lemma `lem:bump` | 904–930 | correct | minor (attribution) |
| Theorem `thm:T2b`(a) | 952–965, 991–1034 | correct with fixes | **major** (scope sentence, attribution) |
| Theorem `thm:T2b`(b) | 966–975, 1037–1062 | correct | **major** (significance, labelling) |
| Theorem `thm:T2b`(c) | 976–983, 1065–1081 | correct | **major** (significance) |
| "Consequently…" sentence of `thm:T2b` | 984–987 | gap | **major**, one-line fix |

## 2. Major issues and fixes

### M1. The toy class never uses design comparisons, so T2b does not separate a *three-query* method from anything (significance; major)

- Where: Definition `def:toy` (934–947), Theorem `thm:T2b`(b) (966–975), the phrase "three-action learner".
- On `Θ_toy`, `a = 0`. The learner in (b) asks simulations and outcome comparisons only (`N_D = 0`).
  It is a BOPE-type learner. What (a)+(b) prove is "BOPE-type beats simulator-free PBO in human effort
  when preferences are fully measured". That is the `a = 0` special case of Section 1.5, where the paper
  itself says design comparisons are unnecessary.
- T2a needs `B_a > 0` to give a positive floor; T2b's class has `B_a = 0`. So the file contains no single
  instance class on which the three-query method is shown to beat both extremes. The proposal's headline
  ("a separation showing it beats both extremes") is not yet supported.
- A referee will also note that `g` ranges over two functions. A two-point trade-off class makes
  `N_O = O(log 1/δ)` automatic.
- **Fix (minimal honest generalization).** State the separation on
  `Θ_min = {(h, g, a): h in the Matérn ball on [0,1]^d, g(y) = β·y with |β| ≤ 1 (m ≥ 1), a in the B_a-ball of a kernel k_a acting on d_a coordinates}`.
  - Lower-bound halves are already implied, because a lower bound on a subclass is a lower bound on the class:
    - no design comparisons: T2a applies directly (take `h ≡ 0`, floor `½ B_a diam_{k_a}`, Corollary `cor:T2a`(b));
    - no simulator: T2b(a) on the subclass `a = 0, g = id` (after the `{O,D}` extension in M3);
    - for `m > 1` use `h_2 = … = h_m = 0` and `g(y) = y_1`; nothing else changes.
  - Only the upper bound is new work. It does not need the full T1. A naive grid learner in the style of
    (b) should suffice — this is my sketch, not a proof: simulate on a `k_x`-net; learn `β` from outcome
    comparisons of far-apart hypothetical profiles (`m`-dimensional logistic regression); estimate `a` on
    a net of the `d_a`-dimensional active coordinates by repeated design comparisons against a reference
    design, with the now-known offset `g(h(x)) − g(h(x'))`. Human effort would be
    `poly(1/ε)` with exponent depending on `(m, d_a, ν_a)` and not on `d`. Crude, but self-contained.
  - General `g` in an RKHS ball on `Y ⊂ R^m` is what T1 is for. The lower-bound side is again free
    whenever the ball contains one function strictly increasing in `y_1` near 0 (variant C2, lines
    1138–1143; routine, constants change).

### M2. T2b(c) is an artifact of small-oscillation instances and does not extend (significance; major)

- Where: 976–983, 1065–1081, and motivation (M4) at 652–659.
- The proof is correct. But the hard pair has `osc(h) = 3ε`: every design already has regret `≤ 3ε`.
  The `Ω(ε⁻²)` is the cost of learning a sign from utility gaps of size `3ε`. For a fixed `h` with
  `osc(h) = ρ`, a `{S,D}` learner needs only `O(log(1/δ)/ρ²)` design comparisons for every `ε`.
- The advantage of outcome comparisons here comes entirely from asking about hypothetical profiles
  `±B_h` far outside `h(X)`. The paper says so in Remark `rem:T2b-scope`(4), which is honest, but the
  theorem statement hides it.
- It does not survive `a ≠ 0`: with a Matérn `k_a` on `d_a` coordinates, T2b(a) applied to `U = a`
  (take `h ≡ 0`) shows *every* learner needs `N_D ≳ ε^{-(2+d_a/ν_a)}` design comparisons. That exceeds
  `ε⁻²`, so on `Θ_min` there is no rate separation between `{S,O,D}` and `{S,D}`. This agrees with
  Proposition `prop:composite` and with the paper's own caveat at 657–659.
- **Fix.** Restate (c) in instance-dependent form, which is what the proof actually shows and is more
  useful: for every `h` with `ρ := osc(h) > 0` and every `ε < ρ/2`, any `{S,D}`-learner that is
  `(ε,δ)`-correct on `{(h, ±id, 0)}` has `E_{θ+}[N_D] ≥ 4(1−2δ)²/ρ²`, while `N_O = O(log(1/δ)/B_h²)`
  for small `B_h`. The gain factor is `(B_h/osc(h))²`: "outcome comparisons amplify signal by the ratio
  of the range of `Y` to the range of achievable outcomes". (Check: `r_+ + r_- = ρ`, so the two success
  events are disjoint when `ε < ρ/2`; per-round KL `≤ ρ²/2`; Pinsker gives `1−2δ ≤ (ρ/2)√N_D`. With
  `ρ = 3ε` this reproduces the paper's constant.)
- Present outcome comparisons as a cost / signal-amplification / modularity benefit, not a rate
  separation, and include the "composite-aware `{S,D}`" baseline in experiments (the file's own open
  issue 2 already says this; I agree it is necessary).

### M3. "Without the simulator" is claimed but only `{D}`-learners are covered (gap; major, trivial fix)

- Where: 984–987 versus 952–958.
- (a) is stated for `{D}`-learners. A simulator-free learner may also ask outcome comparisons.
- **Fix.** State (a) for `{O,D}`-learners with `T` replaced by the number of design comparisons. On the
  subclass `g = id` is known, so an outcome comparison has the same response law under every `θ_j` and
  contributes zero to Lemma `lem:div`. Then `Σ_j N_j ≤ 2 N_D` and the conclusion is
  `E_{θ_0}[N_D] ≥ M/(8ε²)`. The same remark upgrades the fixed budget `T` to an expectation under the
  null instance for free.

### M4. "Ties are the rule, not the exception" (Remark `rem:T2a-interp`(1), 785–789) is wrong in the standard case (major for the narrative, no theorem affected)

- The remark argues that for `d > m` the fibre `h⁻¹(y*)` has positive dimension. That holds at regular
  values. But when `g` is monotone (the usual multi-objective situation) `y*` lies on the boundary of
  `h(X)`, where `Dh` drops rank and the fibre can be a single point.
- Counterexample: `d = 2, m = 1, h(x) = −‖x − x_0‖²`, `g` increasing. The maximiser is unique;
  `diam_{k_a}(M_f) = 0`, and Corollary `cor:T2a`(a) gives nothing.
- **Fix.** Replace "the rule" by "can occur", and move the weight to the near-tie mechanism in (2),
  which is the generic one. Add the quantitative corollary: if `x_0 ∈ M_f` and
  `s(x) ≤ (κ/2) d_{k_a}(x_0,x)²` on a path from `x_0` reaching kernel distance `B_a/κ`, then
  `Δ_a ≥ B_a²/(2κ)`, so the floor is at least `B_a²/(4κ)`. (Take `x_1 = x_0` and `x_2` at kernel distance
  `r = B_a/κ` in (eq:Delta).) This gives "floor ≈ (size of unmeasured part)² / curvature of measured
  utility", which is the sentence the paper wants.
- Also state the converse honestly: `Δ_a = 0` iff the measured utility has a sharp peak
  (`s(x) ≥ B_a d_{k_a}(x_0,x)` for all `x`); e.g. linear `f` on a cube maximised at a vertex with small
  `B_a`. Remark (3) has the sufficiency; necessity is immediate from `x_1 = x_0`.

### M5. Attribution of the T2b(a) construction (major for a referee in this area; no mathematical effect)

- Where: 1116–1123, 1169–1174, bibliography entry `scarlett2017lower`.
- Scarlett, Bogunovic, Cevher 2017 do **not** use a compactly supported spatial bump. Their base
  function is the inverse Fourier transform of a bump (compact in frequency, tails in space), and they
  need a tail-summation lemma. The compact spatial bump with norm scaling `w^{-ν}` is Bull 2011
  (JMLR, Sec. A.2 / Lemma 5), reused as Lemma 4 of Cai & Scarlett 2021 for the Matérn case. See Section 4.
- **Fix.** Cite Bull 2011 and Cai & Scarlett 2021 (ICML; arXiv 2008.08757) for Lemma `lem:bump`; cite
  Scarlett et al. 2017 for the rate and the change-of-measure template. Cai & Scarlett also get the
  `log(1/δ)` factor (via Kaufmann et al. 2016, Lemma 1); the same substitution would give it here.

## 3. Line-by-line notes per result

### 3.1 Setting (84–318)

- `lem:cp`: correct. (i)⇒(ii) with `g(y) = V(y,q_0) − V(y_0,q_0)`, `b(q) = V(y_0,q)` checks.
  Cosmetic: the property is usually called *difference independence* and I believe the standard
  reference is Dyer & Sarin (1979), "Measurable multiattribute value functions", rather than
  Keeney–Raiffa (whose additive independence is about lotteries). **From memory; not opened — verify.**
- `lem:rkhs`: correct. (b): the net can be taken inside `Z` because a totally bounded set has nets with
  centres in the set. (c): fine.
- `def:learner`: adequate. Seed, adaptivity and Ionescu-Tulcea are handled; mixed query types make the
  response space a disjoint union, which is harmless. Cosmetic: "worst case over Θ' if random" for the
  sample complexity is vague; the lower bounds in fact control an expectation under a specific instance.
- Assumption A5(a): the requirement that `(ν_x)` does not depend on `(g,a)` is used in T2a Step 3 and
  T2b(c). Stated. Good.
- Section 1.5, "`a ≡ 0`: design comparisons unnecessary": needs the outcome-comparison graph to connect
  `h(X)`; say so. Cosmetic.

### 3.2 P1 (362–505)

- (i)(a): correct. `S`-equivalence iff `h = h'` uses only that `ν_x` has a mean.
- (i)(b): correct. `t_0 > 0` needs the three denominators finite and positive; all three are justified
  in the proof.
  - Minor: for the explicit pair (387), `t > 0` needs `B_g, L, B_a > 0`. Add this hypothesis.
- (i)(c): correct.
- (ii)(a): correct (isolated vertices are their own components).
- (ii)(b): correct in both directions.
- (ii)(c): correct. Cosmetic: `c_1, c_2` are defined only in the proof; define them in the statement.
- (ii)(d): correct.
- `ex:overlap1`: correct.
- `ex:overlap2`: minor. With the normalised linear kernel `k_x = ⟨x,x'⟩/d`, `‖x ↦ x_1‖_{k_x} = √d`, so
  `B_h ≥ √d` is needed for `h` to be in the ball. State it or pick another `k_x`.
- `ex:nooverlap`: correct.
- `rem:coverage`: the unique-continuation argument is right given analyticity. The claim attributed to
  Steinwart–Hush–Scovel 2006 **could not be verified** at source (Section 4).
- Section 2.1 ("what P1 does and does not say") is accurate and is the most referee-proof part of the
  file. Keep it.

### 3.3 `prop:composite` (600–629)

- (a) correct: feature map into `H_y ⊕ H_a`.
- (b) correct: `det(I+A+B) ≤ det(I+A) det(I+B)` for PSD `A, B`; proof via `B^{1/2}(I+A)^{-1}B^{1/2} ⪯ B`
  is fine. Checked numerically on 2000 random PSD pairs.
- Caveat for the text around it: the bound is for known `h`. It is a complexity statement, as the file
  says.

### 3.4 T2a (666–820)

- Step 1: `a*` is in the ball with `a*(x_1) − a*(x_2) = B_a d_{k_a}(x_1,x_2)`. Correct. No Lipschitz
  condition is imposed on `a`, so nothing else is needed for `θ_± ∈ Θ`.
- Step 2: `r_+(x) + r_-(x) ≥ Δ` for every `x`. Correct; checked numerically on 300 random instances.
- Step 3: identical transition kernels, hence identical transcript laws, including infinite transcripts
  and randomised learners. Correct. Relies on A4(c) and A5(a), both stated.
- Step 4: correct.
- Corollary (a)–(e): all correct.
- **Is this the most useful form? Almost.** Add:
  1. *Matching upper bound for every `(h,g)`.* Recommending any `x_0 ∈ argmax g∘h` has worst-case
     regret `max_{x'}[B_a d_{k_a}(x_0,x') − s(x')] ≤ Δ_a(h,g)`. So the minimax regret of outcome-only
     learners (with unlimited data) lies in `[Δ_a/2, Δ_a]` for **every** `(h,g)`, not only in the flat
     case. Remark (4) currently undersells this ("we have not characterised…"). Checked numerically:
     `Δ/2 ≤ min_x max_{x'}[B_a d(x,x') + s(x) − s(x')] ≤ Δ` on all 300 instances.
  2. The curvature corollary in M4.
  3. One sentence that the bound is minimax in `a` by necessity (for `a = 0` there is no floor).
- A referee will say T2a is close to a tautology (a learner that cannot see `a` cannot optimise `a`).
  That is fine for a separation, but the paper's value is the explicit `Δ_a` and its tightness; lead
  with those.

### 3.5 Tools (837–930)

- `lem:div`: correct. Cosmetic: the split `E[log Λ_n] = Σ_t E[log ℓ]` needs each term well defined;
  it is, since `E_E[(log ℓ)^-] = E_{E'}[ℓ (log ℓ)^-] ≤ 1/e`. The parenthetical in the proof gestures at
  this; make it explicit.
- `lem:kl`: (a) `log cosh(u/2) ≤ u²/8` and (b) `u tanh(u/2) ≤ u²/2` both correct; verified numerically
  on `u ∈ [−30, 30]`. The general bound `KL(Ber(σ(u)) ‖ Ber(σ(v))) ≤ (u−v)²/8` also holds (10⁶ random
  pairs, no violation). Part (b) is the case `v = −u` of that bound (`(2u)²/8 = u²/2`), so its constant
  cannot be improved by this route. Stating the general bound once would cover both parts and the C2
  variant.
- `fact:fourier`: statement is correct. Verified numerically in `d = 1` for `ν ∈ {1/2, 3/2, 5/2}`: the
  Fourier-side norm of the bump equals the limit of `fᵀK⁻¹f` on a fine grid to 3–4 digits.
- `lem:bump`: correct. The scaling step and the use of `w ≤ 1` are right. Numerically the ratio
  `‖φ_{0,w}‖² / (w^{-2ν} C_φ²)` is `0.75–0.95` for `w ∈ {0.5, 0.25, 0.1}`, i.e. the bound holds and is
  tight up to a constant.

### 3.6 T2b(a) (991–1034)

- Construction: `w ≤ 1/4`, `N ≥ 2`, balls disjoint and inside the cube, `‖f_j‖ ≤ B_h` exactly at the
  chosen `w`, `M ≥ (4w)^{-d}`. All correct.
- Identification: `r ≤ ε ⇒ x̂ ∈ R_j`. Correct. `f_0 = 0` is in the class, so the null is legitimate.
- Information: KL chain rule for adaptive duels applied correctly; per-round KL `≤ ε²/2`;
  `Σ_j N_j ≤ 2T`. Correct.
- Conclusion: Pinsker, sum, Cauchy–Schwarz, `M(1−δ) − 1 ≥ M/4`. Arithmetic checked: `T ≥ M/(8ε²)`.
- Hidden `d`-dependence (minor, already half-admitted in Remark `rem:T2b-scope`(2)): `C_φ` grows fast
  with `d`, and the admissible range `ε ≤ 4^{-ν} B_h /(2C_φ)` shrinks accordingly. See Section 7 for
  numbers (e.g. `ε ≤ 3.3e-5 · B_h` for `ν = 5/2`, `ℓ = 1`, `d = 4`). The statement "comparisons grow with `d`" is proved only as an exponent as `ε → 0`; at a
  fixed practical `ε` the theorem may be void. Say this in the main text, not only in a remark.
- Fixes: M3 (`{O,D}`, expectation), M5 (attribution). Optional: `log(1/δ)` factor.

### 3.7 T2b(b) (1037–1062)

- Hoeffding step, tie-breaking, sub-Gaussian averaging, union bound, and the final chain of four
  inequalities are all correct.
- "Human effort does not depend on `ε`, `d`, `k_x`": true, but it depends on `B_h` like `1/B_h²` when
  `B_h` is small. Say so; it is what makes (c) consistent with (b).
- `N_S` hides the `d`-dependence in `|N_η|`. Intended, and stated in Remark `rem:T2b-scope`(5).

### 3.8 T2b(c) (1065–1081)

- Correct. `h = (3ε/osc h_0) h_0` has norm `≤ B_h` because the factor is `≤ 1`.
- The bound actually proved is on `E_{θ+}[N_D]`, which is stronger than the "supremum" phrasing at
  980–982. Cosmetic.
- Significance: see M2.

## 4. Verification of cited facts

| Fact used | Status | What the source says |
|---|---|---|
| Scarlett, Bogunovic, Cevher, "Lower Bounds on Regret for Noisy Gaussian Process Bandit Optimization", COLT 2017, arXiv 1706.00090 | **verified** (ar5iv HTML) | Theorem 1: if `E[r^(T)] ≤ ε` (average simple regret, `ε ∈ (0,1/2)`, `ε/B` small) then `T = Ω((σ²/ε²)(log(B/ε))^{d/2})` for SE (Eq. 3) and `T = Ω((σ²/ε²)(B/ε)^{d/ν})` for Matérn (Eq. 4). No `δ` in the theorem; Sec. V-D extends to constant probability above 3/4. |
| Their packing construction | **verified**; differs from ours | Sec. III: `H(ξ) = exp(−1/(1−‖ξ‖²))` is a bump **in frequency**; `h` is its inverse Fourier transform (not compactly supported in space). `g(x) = (2ε/h(0)) h(xζ/w)` (Eq. 11); `M = ⌊(1/w)^d⌋` shifts on a grid of spacing `w` (Eq. 9), cropped to `[0,1]^d`. Tails handled by Lemma 5. |
| Their Matérn norm scaling | **verified** | Sec. IV-C: `K(ξ) = c_1(2ν/l² + 4π²‖ξ‖²)^{-(ν+d/2)}`; `‖g‖_k² ≤ c_2 a_0² w_0^{-2ν}(8π²)^{ν+d/2}` (Eq. 31), valid when `2νw_0²/l² ≤ 4π²`; hence `w_0 ∝ (ε/B)^{1/ν}` (Eq. 33) and `M = ⌊(Bc_3/ε)^{d/ν}⌋` (Eq. 34). Same `w^{-ν}` scaling as Lemma `lem:bump`. |
| Their Fourier norm formula and restriction | **verified** as cited there | Lemma 1 (Eq. 12): `‖f‖² = ∫|F(ξ)|²/K(ξ) dξ` for shift-invariant kernels on `R^d`; Lemma 2 (Eq. 13): norm on `D` is the infimum over extensions. Both attributed to Aronszajn 1950, Sec. 1.5. |
| Their information tool | **verified** | Lemma 3: `E_m[a] ≤ E_0[a] + A√(D(P_0‖P_m))` (Auer et al.), proved by Pinsker; Lemma 4: chain rule. Not Fano. Our proof uses the same template. |
| Cai & Scarlett, "On Lower Bounds for Standard and Robust Gaussian Process Bandit Optimization", ICML 2021, arXiv 2008.08757 | **verified** (ar5iv HTML, first 100k characters) | Theorem 1: `δ ∈ (0,1/3)`, `ε ∈ (0,1/2)`; `T = Ω((σ²/ε²)(B/ε)^{d/ν} log(1/δ))` for Matérn. Lemma 4 uses the **spatial** bump `h(x) = exp(−1/(1−‖x‖²))1{‖x‖<1}`, `g = (2ε/h(0)) h(x/w)`, `‖g‖_k ≤ c_1 (2ε/h(0)) w^{-ν} ‖h‖_k`, attributed to Bull 2011 (Sec. A.2, Lemma 5). `M = ⌊1/w⌋^d`. Tool: Kaufmann et al. 2016, Lemma 1. **This is the construction our Lemma `lem:bump` and T2b(a) reproduce.** |
| Bull 2011 (JMLR), Lemma 5 | could not verify at source | Known only through Cai & Scarlett's attribution. |
| Aronszajn 1950, Part I, Sec. 5 (restriction) | partly verified | Section number confirmed only through Scarlett et al.'s citation "[1, Sec. 1.5]"; a secondary source places the min-norm-extension theorem at p. 351. Original not opened. |
| Wendland 2004, Theorem 10.12 | **could not verify** the theorem number | Chapter 10 is "Native spaces" (table of contents confirmed). The formula itself is confirmed by Scarlett et al. Lemma 1 and by my numerical check in `d = 1`. |
| Rasmussen & Williams 2006, Eq. (4.15) | **could not verify** the equation number | The PDF text could not be extracted here. The density form `(2ν/ℓ² + 4π²s²)^{-(ν+D/2)}` with constant `2^D π^{D/2} Γ(ν+D/2)(2ν)^ν /(Γ(ν)ℓ^{2ν})` matches Scarlett et al. Sec. IV-C, who cite R&W Sec. 4.2. |
| Steinwart & Christmann 2008, Theorem 4.21 | confirmed by secondary sources | Several papers cite "Theorem 4.21" for exactly this statement (RKHS of a feature map, norm as infimum over representers). Book not opened. |
| Steinwart, Hush, Scovel 2006 (no nonzero constants in the Gaussian RKHS; analyticity) | **could not verify** | Preprint mirror unreachable. Used only in a remark and open issue 4; nothing depends on it. |
| Keeney & Raiffa 1976 | not checked | See 3.1; I suspect Dyer & Sarin 1979 is the right reference. Unverified. |

## 5. Novelty of the lower bound T2b(a)

| Paper | Lower bound for kernelized dueling / preferential bandits under BT? | Evidence |
|---|---|---|
| Kayal, Vakili, Toni, Shiu, Bernacchia, ICML 2025, arXiv 2505.23673 | **No.** | Corollary 4.5: `T = Õ(log(1/δ)/ε^{2+d/ν})` for Matérn. Remark 4.6 compares with Scarlett et al.'s `Ω(ε^{-(2+d/ν)})` but says that bound is for scalar Gaussian-noise feedback and offers the link only as "an informal justification of the tightness of our bounds". (HTML, first 100k characters read.) |
| Xu, Wang, Jiang, Svetozarevic, Jones, ICML 2024, arXiv 2402.05367 | **No.** | Theorems 5.2, 5.4, 5.5 are upper bounds. Remark 5.6 gives intuition only. The single "lower bound" in the appendix (App. M) is a covering-number bound. (Full HTML read in two parts.) |
| Pásztor, Kassraie, Krause, NeurIPS 2024, arXiv 2406.16745 (MaxMinLCB) | **No.** | All numbered results are upper bounds; "rate-optimal" in the abstract is not backed by a lower bound. (HTML read except the last ~1k characters.) |
| Ben Yahmed, Abeille, Calauzènes, NeurIPS 2026, arXiv 2609.39351 | **No kernelized lower bound.** | Proposition 6.3 is an upper bound on their eluder dimension by the information gain. Lower bounds appear only for linear utilities: tightness in `σ̇*` by "a straightforward adaptation" of Abeille et al. 2021, and "the lower bound `Ω(d√T)` established by Li et al. (2024)". Bakhtiari et al. 2025, Theorem 2, is cited for a lower bound on the *global eluder dimension*, not on regret. (PDF text extracted with Ghostscript; garbled in places.) |
| Two web searches for "kernelized dueling / preferential BO lower bound" | nothing found | Only scalar-feedback kernel lower bounds and finite-armed dueling lower bounds surfaced. |

- **Conclusion.** I found no prior statement of a sample-complexity or regret lower bound for kernelized
  dueling bandits under Bradley–Terry feedback. Re-proving is justified; there is nothing to cite
  instead.
- **Caveats.** The search was not exhaustive (no Google Scholar citation crawl; Li et al. 2024 and
  Bakhtiari et al. 2025 were not opened). The result is a short adaptation of Bull / Cai–Scarlett with
  the Bernoulli KL computed directly; a referee will rate it "new but incremental". There is no
  black-box reduction from the scalar-feedback bound (a Bernoulli duel cannot be simulated from one
  Gaussian observation per point), so a direct proof is needed.
- **How to position it.** As a proposition that closes the gap Kayal et al. flag in their Remark 4.6:
  their Matérn sample complexity is tight up to logarithmic factors under BT feedback itself. Do not
  make it a headline contribution.

## 6. Referee-significance judgment

- **Is the toy class too degenerate?** Yes, for the claim "separation from standard preferential BO by a
  three-query method". It supports the weaker claim "with a simulator and fully measured preferences,
  human effort need not depend on `d`, while simulator-free PBO pays `ε^{-(2+d/ν)}`". That weaker claim
  is correct and proved.
- **Minimal class a referee would accept:** `Θ_min` of M1 (`m ≥ 1`, linear or RKHS-ball `g`, `a ≠ 0`
  with fixed `d_a`).
  - Lower-bound halves: already implied by T2a and by T2b(a) on subclasses (after M3). No new
    lower-bound work.
  - Upper-bound half: needs either T1 or the naive grid learner sketched in M1.
  - On `Θ_min` the honest summary is a **two-sided** separation (no `D`: constant floor; no `S`:
    `d` in the exponent). The third side (no `O`) is not a rate separation; see M2.
- **T2a form:** good; add the factor-2 tightness for all `(h,g)` and the curvature corollary, and fix
  Remark (1).
- **What a referee will ask for next:** the `{S,D}` composite-kernel baseline (theory: Proposition
  `prop:composite` already shows it is `d`-free; experiments: must be included), and a stopping-time
  version of T2b(a) (free after M3).

## 7. Numerical checks run (tiny, local; scripts were temporary)

- Lemma `lem:kl`: closed forms match to `1e-14`; both inequalities hold on `u ∈ [−30,30]`; the general
  pair bound `(u−v)²/8` holds on 10⁶ random pairs.
- `prop:composite`(b): `log det(I+A+B) − log det(I+A) − log det(I+B) ≤ 0` on 2000 random PSD pairs
  (largest value `−9e-5`).
- `fact:fourier` + `lem:bump`, `d = 1`, `ℓ = 1`: `C_φ² = 2.005, 5.151, 84.58` for `ν = 1/2, 3/2, 5/2`;
  grid interpolation norms `2.005, 5.151, 84.18` (the last from a coarser grid, approaching from below
  as it must).
- T2a: Step 2 (`r_+ + r_- ≥ Δ` pointwise) and `Δ/2 ≤ R_det ≤ Δ`, where
  `R_det := min_x max_{x'}[B_a d(x,x') + s(x) − s(x')]`, on 300 random instances (SE `k_a`,
  `d ∈ {1,2}`, 60 design points): 0 violations. `R_det/Δ` ranged over `[0.504, 1.0]`, so both ends of
  the factor-2 window occur. `Δ > 0` in 85% of the random instances.
- `C_φ(d)` for the bump of Lemma `lem:bump` (radial Fourier integral), and the largest `ε/B_h` that
  Theorem T2b(a) admits, `4^{-ν}/(2C_φ)`. At that largest `ε` the packing has only `M = 2^d` needles.
  Values for `d ≥ 6` are indicative only (the integrand is large at high frequency).

  | `d` | `C_φ` (ν=3/2, ℓ=1) | max `ε/B_h` | `C_φ` (ν=5/2, ℓ=1) | max `ε/B_h` | `C_φ` (ν=5/2, ℓ=1/4) | max `ε/B_h` |
  |---|---|---|---|---|---|---|
  | 1 | 2.27 | 2.8e-2 | 9.20 | 1.7e-3 | not computed | — |
  | 2 | 5.78 | 1.1e-2 | 39.0 | 4.0e-4 | 2.24 | 7.0e-3 |
  | 3 | 15.6 | 4.0e-3 | 131 | 1.2e-4 | 5.04 | 3.1e-3 |
  | 4 | 44.6 | 1.4e-3 | 473 | 3.3e-5 | 16.0 | 9.8e-4 |
  | 6 | 422 | 1.5e-4 | 6.5e3 | 2.4e-6 | 208 | 7.5e-5 |
  | 8 | 4.8e3 | 1.3e-5 | 9.6e4 | 1.6e-7 | 3.1e3 | 5.1e-6 |

  Reading: `C_φ` grows by a factor of about 3–4 per dimension. For `ν = 5/2`, `ℓ = 1`, `d = 4` the
  theorem says nothing unless `ε ≤ 3.3e-5 · B_h`. The `d`-dependence is real in the exponent but the
  bound is asymptotic; with a unit lengthscale it is vacuous at any accuracy an experiment would use.
  A smaller lengthscale helps (last columns) but does not change the picture. A referee who computes
  this will object to any sentence of the form "PBO needs more comparisons as `d` grows" that is not
  qualified by "as `ε → 0`". The (`d = 1`) entries come from the separate one-dimensional check above.
