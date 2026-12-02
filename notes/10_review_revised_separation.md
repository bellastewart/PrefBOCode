# 10 — Adversarial review of the revised `paper/setting_and_identifiability.tex` (revision 2): single-class separation, role of outcome comparisons, T2a corollaries, stopping-time lower bounds

Reviewed 2026-11-30 as a sceptical ICML theory referee. No existing file was edited. Line numbers refer to
`paper/setting_and_identifiability.tex` (1792 lines). `notes/05` was used only to see what had already been
checked; everything below was re-derived from the tex.

## 0. Bottom line

- **No statement labelled Lemma / Proposition / Theorem / Corollary is false.** I re-derived every new proof
  line by line, recomputed every constant, and ran numerical checks (Section 6). Nothing broke.
- **The problems are in what the results are said to mean.** Four major issues, none fatal:
  1. Theorem `thm:sep` (ii) versus (iii) is a separation only when `d/ν > max{m, d_a}` (general `g`) or
     `d/ν > d_a` (`Θ_lin`). The condition is not stated. With the paper's own constants the proved lower
     bound overtakes the proved upper bound only below `ε ≈ 1e-25` (MJ1).
  2. The three-query learner's simulation count is `N_S = Õ(ε^{-(2+d)})` for Matérn `ν > 1`. That is more
     than the `ε^{-(2+d/ν)}` comparisons the simulator-free learner needs. The `d`-dependence is moved to the
     simulator, not removed; the order of `N_S` is never stated (MJ2).
  3. The `N_D` separation with `a = 0` is a relabelling. On `Θ°_0` an outcome comparison of achievable
     profiles has exactly the law of a design comparison. "`N_D = 0` on `Θ°_0`" is also a different learner
     from the one that is correct on `Θ°` (MJ3).
  4. Proposition `prop:ND` is conditional on an outcome map whose image contains a cube. The file does not
     exhibit one. It can be closed in five lines with tools already in the file (MJ4).
- **One result is stronger than the author claims.** For Matérn `κ_a` with `ν_a < 1` the naive learner
  already gives `N_D = Õ(ε^{-(2+d_a/ν_a)})`, matching `prop:ND`(d). Conjecture `conj:ND` is a theorem in that
  range, and the sentence "the naive learner does not give it" (1590–1592) is wrong there (m1).

## 1. Verdict table

| Item | Result | Lines | Verdict | Worst issue |
|---|---|---|---|---|
| (d) | Lemma `lem:div` (fixed budget) | 885–913 | correct | — |
| (d) | Lemma `lem:kl` (general bound `(u−v)²/8`) | 915–928 | correct | — |
| (d) | Lemma `lem:needle` (stopping times, expectation) | 932–977 | correct | — |
| (d) | Lemma `lem:bump`, attribution paragraph | 1003–1039 | correct | cosmetic (attribution detail) |
| (d) | Lemma `lem:packing` (norm AND Lipschitz) | 1041–1066 | correct | — |
| (a) | Lemma `lem:clip` | 1088–1098 | correct | — |
| (a) | Prop. `prop:naive`(a) three-query net learner | 1100–1203 | correct with fixes | minor (`σ_S` must be known) |
| (a) | Prop. `prop:naive`(b) `{S,D}` net learner | 1116–1122, 1205–1237 | correct | cosmetic |
| (a) | Remark `rem:naive-rates` (rates, linear `g`) | 1239–1268 | correct | — |
| (a) | Theorem `thm:sep`(i) | 1293–1297, 1326–1329 | correct | — |
| (a) | Theorem `thm:sep`(ii) | 1298–1313, 1331–1348 | correct | — |
| (a) | Theorem `thm:sep`(iii),(iv) | 1314–1321, 1350–1351 | correct | **major** (MJ1, MJ2: what it separates) |
| (e) | Table of four learner classes | 1354–1378 | correct with fixes | minor (m4) |
| (d) | Remark `rem:lower-scope` (`C_φ = 473`, regime) | 1380–1421 | correct | cosmetic (m5) |
| (b) | Section `sec:roleO`(a) cost bullets | 1429–1446 | correct | minor (constant about `1e-9`, m6) |
| (b) | Prop. `prop:amp` | 1452–1507 | correct | — |
| (b) | Prop. `prop:ND`(a) total effort, any learner | 1525–1527, 1546–1561 | correct, conditional on `h°` | **major** gap, easy fix (MJ4) |
| (b) | Prop. `prop:ND`(b) `{S,D}` lower bound | 1528–1530, 1562 | correct, conditional on `h°` | MJ4 |
| (b) | Prop. `prop:ND`(c) three-query upper bound | 1531–1536, 1564 | correct with fixes | **major** wording (MJ3) |
| (b) | Prop. `prop:ND`(d) `N_D` for `a`, any learner | 1537–1542, 1566–1574 | correct | — |
| (b) | Remark `rem:ND-status` | 1577–1603 | correct with fixes | minor (m1); Lipschitz correction is right |
| (b) | Conjecture `conj:ND` | 1605–1611 | labelled conjecture; provable for `ν_a < 1` | minor (m1) |
| (c) | Cor. `cor:T2a`(e) curvature floor `B_a²/(4κ)` | 798–801, 825 | correct | minor (m3) |
| (c) | Cor. `cor:T2a`(f) `Δ_a = 0` iff sharp peak | 802–805, 826–832 | correct | — |
| (c) | Cor. `cor:T2a`(g) factor-2 tightness | 806–816, 833–843 | correct | cosmetic (m8) |
| (c) | Remark `rem:T2a-interp` | 846–870 | correct | — |

## 2. Major issues

### MJ1. `thm:sep`(ii) against (iii) is a separation only if `d/ν > max{m, d_a}`; this is not said (major, statement-level)

- Where: 1298–1321, table 1361–1375, Section `sec:honest` 639–640.
- (ii) gives the simulator-free learner `N_D = Ω(ε^{-(2+d/ν)})`. (iii) gives the three-query learner
  `N_O = Õ(ε^{-(2+m)})` and `N_D = Õ(ε^{-(2+d_a)})` (Remark `rem:naive-rates`(1)); on `Θ_lin`,
  `N_O = Õ(ε^{-2})`.
- So the proved human-effort exponent is smaller for the three-query learner only if `d/ν > max{m, d_a}`
  (on `Θ_lin`: `d/ν > d_a`). Counterexample to the unconditional reading: `d = 4`, `ν = 5/2`, `m = 2` gives
  `2 + d/ν = 3.6 < 4 = 2 + m`.
- Each of (ii), (iii) is true as worded ("exponent grows with `d`", "free of `d`"). A reader will combine
  them into "three queries beat simulator-free PBO", which is proved only under the condition above.
- The constants make it worse. For `d = 4`, `ν = 5/2`, `ℓ = 1`, unit `B_h, B_g, B_a, ℓ_a`, `d_a = 1`,
  `m = 1`, `δ = 0.1`, the lower bound (1307) exceeds the upper bound `N_O + N_D` only for `ε ≲ 1e-25` on
  `Θ_lin` and `ε ≲ 1e-30` for general `g` (`r10_crossover.py`).
- Every learner, simulator or not, also pays `Ω(ε^{-(2+d_a/ν_a)})` design comparisons for `a`
  (`prop:ND`(d)). The simulator removes the `d/ν` term only.
- **Fix.** Add a corollary after `thm:sep`: "If `d/ν > max{m, d_a}` (on `Θ_lin`: `d/ν > d_a`) and
  `d_{κ_a} ≤ ‖·‖/ℓ_a`, then as `ε → 0` every simulator-free learner needs polynomially more comparisons than
  the three-query learner." State that the condition comes from the naive upper bound and that the expected
  sharp condition is `d/ν > max{m/ν_y, d_a/ν_a}` (companion file, unproved). Say in the same place that the
  crossover accuracy is astronomically small for the constants proved.

### MJ2. `N_S` is stated but its order is not, and it exceeds the simulator-free comparison count (major, framing)

- Where: 1113, 1121, 1085 ("Only `N_X` depends on `d`").
- `N_S = P⌈7200 σ_S² L² m ε⁻² log(6mP/δ)⌉` with `P = N_X(η) + N_A`, `η ∝ ε`. For Matérn `ν > 1` the kernel
  metric is locally proportional to Euclidean distance (checked numerically), so `N_X(η) ≍ ε^{-d}` and
  `N_S = Õ(ε^{-(2+d)})`.
- That is larger than `ε^{-(2+d/ν)}`, the number of comparisons a simulator-free learner needs. In total
  query count the proved three-query learner is worse. For any fixed `c_S > 0` its proved total cost
  `c_S N_S + c_O N_O + c_D N_D` is asymptotically larger than the simulator-free learner's.
- The mathematics is fine; the simulation error enters only through `2L√m·e_h` in (G) (1185–1189) and is
  correctly budgeted. The issue is that "separation" here means "human effort only, simulations free".
- **Fix.** State `N_S = Õ(ε^{-(2+d)})` next to `N_O`, `N_D` in `rem:naive-rates`(1) and in `thm:sep`(iii).
  Reword (iii) as "the `d`-dependent part of the sample complexity is paid in simulations, not in human
  comparisons". Add an `N_S` column to the table. I expect `ε^{-(2+d/ν)}` simulations to suffice (the
  nonparametric regression rate; from memory, not verified, not proved in the file).

### MJ3. The `N_D` separation with `a = 0` is a relabelling, and "`N_D = 0` on `Θ°_0`" is a different learner (major, wording)

- Where: `prop:ND`(b),(c) 1528–1536; `rem:ND-status`(1) 1578–1580; table 1371–1372; 1432–1438.
- On `Θ°_0` (`a = 0`, `h°` fixed) the design comparison `(x, x')` has law
  `Ber(σ(g(h°(x)) − g(h°(x'))))`. That is the law of the outcome comparison `(h°(x), h°(x'))`. The hard
  needles sit inside `h°(X)`. So `prop:ND`(b) (`{S,D}` needs `M_y/(8ε²)` design comparisons) and the
  three-query "`N_D = 0`" describe the same questions under two names. `prop:ND`(a) already says this: total
  effort is the same.
- "In particular `N_D = 0` on `Θ°_0` (taking `B_a = 0`)" (1534–1535): the learner tuned to `B_a > 0` is not
  adaptive. On an instance with `a = 0` it still asks `(N_A − 1)·n_D` design comparisons. `N_D = 0` holds
  for the learner built for the class with `B_a = 0`.
- For `B_a > 0` the claim has content: `{S,D}` needs `Ω(ε^{-(2+m/max{ν_y,1})})` design comparisons, the
  three-query learner `Õ(ε^{-(2+d_a)})`. Both are on the same class with the same assumptions (Section 4.6).
- **Fix.** In (c) write "for the class with `B_a = 0`, the learner built for that class has `N_D = 0`". In
  `rem:ND-status`(1) add: "on this class an outcome comparison of achievable profiles is a design comparison
  under another name; the statement is about which price is paid, not about information." Wording advice is
  in Section 5.

### MJ4. `prop:ND` assumes an outcome map `h°` whose image contains a cube; none is exhibited (gap, easy fix)

- Where: 1516–1518; open issue 4 (1662–1665, "from memory, not verified").
- Without such an `h°` in the ball, (a), (b) and the separation in `rem:ND-status` are conditional.
- **Fix (my construction, uses only `fact:fourier`).** Let `k_x` be Matérn on `[0,1]^d`, `d ≥ m`. Take
  `χ ∈ C_c^∞(R^d)` with `χ = 1` on `[0,1]^d` and `ψ_j(x) := x_j χ(x)`. Each `ψ_j` is Schwartz, so
  `c_ψ := max_j ‖ψ_j‖_{H_k(R^d)} < ∞` by `fact:fourier`(a),(c). Put `t := min{1, B_h/c_ψ}` and
  `h°_j := t ψ_j|_{[0,1]^d}` for `j ≤ m`. Then `‖h°_j‖_{k_x} ≤ B_h` (restriction, `fact:fourier`(b)),
  `|h°_j| ≤ B_h` so `h°(X) ⊆ Y = [−B_h, B_h]^m`, and `h°(X) = [0,t]^m`. So `ϱ = t`.
- Consequence to state: `ϱ = min{1, B_h/c_ψ}` enters `M_y = ⌊ϱ/(2w)⌋^m` and the regime `w ≤ ϱ/4`. I did not
  compute `c_ψ`. I expect it to grow with `d` as `C_φ` does, which would shrink the non-void regime of
  `prop:ND` as in `rem:lower-scope`(1); that expectation is unchecked.

## 3. Answers to the specific questions

### 3.1 Net learner `prop:naive`(a): is the analysis complete? Yes.

- **Off-net designs.** Only `x*` needs control: `ρ = max{d_{k_x}, d_{k_a}}`-net of radius
  `η = ε/(5(L√m B_h + B_a))`; `|h_j(x*) − h_j(x°)| ≤ B_h η`, Euclidean `≤ √m B_h η`, `g` is `L`-Lipschitz on
  `Y ∋ h(x)`, `|a(x*) − a(x°)| ≤ B_a η`. Sum `= ε/5` (1139–1143). Correct.
- **Off-net outcomes and simulation noise.** Property (G), 1180–1186: `ĝ(z) := ĝ(π_Y(z))` for any
  `z ∈ R^m`; `‖π_Y(z) − y‖ ≤ 2‖z − y‖ + η_Y` for `y ∈ Y`. This is where a noisy `h̄(p)` outside `Y` is
  handled. With `e_h ≤ ε/(60L√m)`: `E_1 = ε/60 + ε/60 + ε/30 = ε/15`. Correct.
- **Logits to utilities; where `κ` enters.** `lem:clip`: Hoeffding on `p̂`, clipping to
  `[σ(−D), σ(D)]`, then `|logit'| ≤ 1/(σ(D)σ(−D)) = 2 + 2cosh D = κ(D)` on that interval. `D = 2B_g` for
  outcome pairs, `D = 2B_g + 2B_a` for design pairs. Both ranges are valid (`|g| ≤ B_g`, `|a| ≤ B_a`).
  `κ` is exponential in `B_g + B_a`; the paper says so (1249–1250).
- **Chaining.** None. Outcome comparisons are a star to `v_0`, design comparisons a star to `x^{u_0}`. Each
  estimate has error `e_O` or `e_D + 2E_1` regardless of net size; the union bound costs only the
  logarithms. The `g(v_0)` offsets cancel in `â` (1160, 1193–1194). Correct.
- **Total.** `|Û(c) − (U(c) − const)| ≤ 3E_1 + e_D + B_a η_A = 2ε/5`; regret `≤ ε/5 + 2·2ε/5 = ε`. Correct.
- **Constants.** `1800 = 60²/2`, `50 = 10²/2`, `7200 = 2·60²`, `3200 = 2·40²`, `112.5 = 15²/2`; the
  logarithm arguments `6N_Y/δ`, `6N_A/δ`, `6mP/δ`, `4N'_Y N_A/δ`, `4m|C|/δ`, `6m/δ` all follow from the
  stated splits of `δ`. All confirmed.
- **Knowledge.** The learner uses `k_x, k_a, B_h, B_g, B_a, L, m, Y` (known by A1, A2), the index set `A`
  (A6), and **`σ_S`**, which A5 (219–234) does not declare known. Minor fix: add "`σ_S` (or an upper bound)
  is known" to A5.
- **(b).** Two-stage adaptivity (representatives depend on simulations) is handled correctly by
  conditioning (1220–1224). Same-key bound `4√m e_h + 2η'_Y` and `2η_A` correct; total `4ε/5 ≤ ε`.

### 3.2 Lower bounds: are the hard instances in the class? Yes.

- `thm:sep`(ii): `θ_j = ((f_j, 0, …, 0), π_1, 0)`. `‖f_j‖_{k_x} ≤ B_h`; `0 ≤ f_j ≤ 2ε ≤ B_h` so
  `h(X) ⊆ Y`; `‖π_1‖_{k_y} ≤ B_g` and `Lip(π_1) = 1 ≤ L` by Definition `def:sep`; in `Θ_lin`, `β = e_1`.
  No Lipschitz constraint applies to `h`, so `L = ∞` in `lem:packing` is right.
- `prop:ND`(a),(b): `g_j = 2ε φ((·−c_j)/w)` with `w = max{(2C_φ ε/B_g)^{1/ν_y}, 2Λ_φ ε/L}`. Norm
  `≤ 2ε C_φ w^{-ν_y} ≤ B_g` and `Lip = 2ε Λ_φ/w ≤ L`. Both hold. Checked exactly in one dimension
  (`r10_needles.py`): for `ν = 1/2`, `B = L = 1`, the Lipschitz term binds (`Lip = 1.0000`, norm `0.12` to
  `0.004`), and `M` scales as `ε^{-1}`, not `ε^{-2}`; for `ν = 3/2` the norm term binds (`0.865 ≤ 1`).
- **The Lipschitz correction (1597–1602) is right.** For `ν_y < 1` the construction gives exponent `2 + m`.
  This is not an artefact: `prop:naive`(a) gives the matching upper bound `N_O = Õ(ε^{-(2+m)})` using only
  the Lipschitz constraint, so `2 + m/ν_y > 2 + m` cannot be a valid lower bound on a class with A2. For
  `ν_y ≤ 1` the total-effort exponent `2 + m` is therefore tight (`a = 0`). The paper could say so.
  `Λ_φ = 2.170` (attained at `r = 0.760`).
- `prop:ND`(d): `a_j(x) = ã_j(x_A)` has `‖a_j‖_{k_a} ≤ B_a` by `lem:rkhs`(d); no Lipschitz constraint on
  `a`. Correct. (d) does not need the cube hypothesis on `h°`.

### 3.3 Adaptivity and stopping times: valid.

- `lem:needle` truncates at budget `n`, pads with a query `q_∅` whose law is the same under all instances
  (N4), applies the fixed-budget chain rule `lem:div` to `KL(P_0^n ‖ P_j^n)`, and lets `n → ∞` using
  `P_{θ_j}(τ > n) → 0`. `τ` may be infinite under `θ_0`; then the bound is trivial. Correct.
- Arithmetic: `M(1−δ) − 1 ≤ (ε/2)√(2M·E_{θ_0}[N_inf])`; `M(1−δ) − 1 ≥ M/4` for `M ≥ 2`, `δ ≤ 1/4`; hence
  `E ≥ M/(8ε²)`. Correct. (N1) (`|J(q)| ≤ 2`) gives `Σ_j N_j ≤ 2N_inf`. Correct.
- Per-round divergence `KL(Ber(½) ‖ Ber(σ(v))) ≤ v²/8 ≤ ε²/2` for `|v| ≤ 2ε`. Correct.

### 3.4 Does the simulator leak? No.

- In `prop:ND`(a),(b) all instances share `h°`, and A5(a) makes the noise family independent of `(g, a)`.
  A simulation has the same law under every `θ_j`, so it contributes zero divergence. The bump `g_j` is
  visible only through an outcome comparison with an endpoint in `R_j`, or a design comparison with
  `h°(x) ∈ R_j` or `h°(x') ∈ R_j`. Disjoint `R_j` give (N1). The learner may know `h°` exactly.
- In `thm:sep`(ii) the learner has no simulator, and outcome comparisons have law `Ber(σ(y_1 − y'_1))` under
  every `θ_j`.

### 3.5 Is "separation when `m/max{ν_y,1} > d_a`" a comparison on the same class? Yes, with three provisos.

- Lower bound: learners correct on `Θ°_0 ⊂ Θ° ⊂ Θ`. Upper bound: `prop:naive`(a) on all of `Θ`. Same
  kernels, same `B`'s, same `L`, A6 in both. A lower bound on a subclass and an upper bound on the superclass
  is the right direction.
- Provisos: (1) `h°` must exist (MJ4); (2) the upper bound `ε^{-(2+d_a)}` needs `d_{κ_a} ≤ ‖·‖/ℓ_a`
  (squared exponential, or Matérn `ν_a > 1`), which the paper states; (3) the lower bound needs
  `δ ≤ 1/4` and `w ≤ ϱ/4`.
- It can host `thm:sep` too: take `k_y` Matérn with `π_1` in the `B_g`-ball. So one class carries
  everything.

### 3.6 (c) T2a corollaries

- (e): `Δ_a ≥ B_a·(B_a/κ) − (κ/2)(B_a/κ)² = B_a²/(2κ)`; floor `B_a²/(4κ)`. Correct.
- (f): both directions correct; "some `x_0` ⇔ every `x_0`" follows from the triangle inequality.
- (g): `sup_a r(x̂) = max_x[B_a d(x̂,x) − s(x)] + s(x̂) ≤ Δ_a + 2s(x̂)`. Correct. The finite-sample claim
  (regret `≤ Δ_a + 2ε'`) is correct; Monte Carlo: 0 violations in 40 instances, `r/Δ_a` up to `1.02`
  (within the `2ε'` allowance).

## 4. Minor and cosmetic issues

- **m1. `conj:ND` and 1588–1595.** For Matérn `κ_a` with `ν_a < 1`, `d_{κ_a}(u,u') ≍ ‖u−u'‖^{ν_a}`
  (numerical local exponents `0.300`, `0.500`, `0.746` for `ν = 0.3, 0.5, 0.75`). So
  `N_A(η) ≍ η^{-d_a/ν_a}` and the naive learner has `N_D = Õ(ε^{-(2+d_a/ν_a)})`, matching (d). The
  conjecture's parenthetical "for `ν_a` large enough" points the wrong way: small `ν_a` is the proved case.
  Fix: state this as a proved remark (it needs a proved bound `1 − k(r) ≤ C r^{2ν}` for `ν < 1`; I checked
  it only numerically), and restrict the conjecture to `ν_a > 1`.
- **m2.** `σ_S` must be known (Section 3.1).
- **m3. `cor:T2a`(e)** needs a point at kernel distance exactly `B_a/κ`, hence `B_a/κ ≤ diam_{k_a}(X)`.
  More usable: `Δ_a ≥ B_a r − κr²/2` for any attained distance `r` at which the quadratic bound holds; take
  `r = min{B_a/κ, r_max}`. The symbol `κ` now has four meanings (curvature, `κ(D)`, `κ_a`, the kernel in
  `ex:overlap2`). Rename.
- **m4. Table (1354–1378).** Titled "on `Θ_sep`" but cites `prop:amp` (a two-point linear class, `m = 1`)
  and `prop:ND` (needs Matérn `k_y`, `h°`). "Consistency" for `{D}` is justified by identification, which is
  not a learner; a net over `X` with a star of design comparisons gives it in one line
  (`N_D = (N_X(η) − 1)·O(ε⁻² log)`). Add an `N_S` column (MJ2).
- **m5. `rem:lower-scope`(1).** All quoted `C_φ` values confirmed: `2.27`, `9.20`, `36.2`, `44.6`, `473`
  (I get `473.5`), and `ε_max = 3.30e-5·B_h`, `M = 16`. The sentence "agrees with the referee's computation
  in `notes/05`" is not accurate for `(d,ν) = (2, 5/2)`: `notes/05` has `39.0`; the tex value `36.2` is the
  right one. At `ε = ε_max` the bound reads `E[N_D] ≥ 1.8e9/B_h²`; worth quoting, since "void" above
  `ε_max` and "1.8e9" at `ε_max` together make the point.
- **m6. Cost bullet (1432–1438).** "`M`" should be `M_y`. The "constant" below which `c_O/c_D` must lie is
  about `7e-10/log` for `m = 1` and unit parameters (`r10_constants.py`, part 7). Say that it is tiny or
  drop the sentence.
- **m7.** 332–334 says upper bounds have deterministic counts; in `prop:naive`(b) `N_D` is random and
  bounded.
- **m8.** `cor:T2a`(g) does not need A6 (the `B_a := 0` learner has `N_A = 1`).
- **m9.** Kayal et al. measure regret as `P(x* ≻ x̂) − ½`; for small gaps this is about a quarter of the
  utility gap. Same order; say it in `rem:lower-scope`(3).
- **m10.** At moderate accuracy the paper's own bounds do not favour the three-query learner: with unit
  parameters and `m = 3`, `d_a = 1`, `ε = 0.5`, bound (a) on `N_O + N_D` is 2.9 times bound (b) on `N_D`.
  In my Monte Carlo (`m = 1`, `ε = 0.4`) (a) used `4.0e8` comparisons and (b) `4.1e7`. Asymptotically (a)
  wins. Both are existence results, as the paper says.
- **m11. Attribution.** Bull's Lemma 5 is the lengthscale-change bound
  (`‖f‖²_{H_{tθ}} ≤ C″ t^{2ν} ‖f‖²_{H_θ}`, `t ≥ 1`); the bump construction is in his Section A.2 according
  to Cai and Scarlett. "cf." in the lemma title is fine; the sentence at 1033–1035 should name Section A.2.
  Bull attributes Lemma 1 to Parzen (1963) with proof in Wendland §10.2.

## 5. Referee's view: is a separation in `N_D` alone meaningful?

- **As a headline, no.** `prop:ND`(a) proves the three-query learner pays the same order of total human
  comparisons. A reviewer will read "`N_D` separation" as a relabelling of the `g`-share of the effort, and
  for `a = 0` it literally is one (MJ3). With MJ1 and MJ2, every separation in the file is a relocation of
  sample complexity between query types with different prices. That is a coherent story, but it is a cost
  story.
- **As a supporting proposition, yes**, if two things are added: evidence or an argument that `c_O < c_D`
  for real decision-makers, and the composite-aware `{S,D}` baseline in the experiments (the file's open
  issue 1 already commits to this).
- **Wording.**
  - Do not use "separation" for `prop:ND`. Use "substitution" or "reallocation".
  - Suggested sentence: "Any learner must spend `Ω(ε^{-(2+m/max{ν_y,1})})` comparisons learning the
    trade-off `g` (Proposition X(a)). Without outcome comparisons all of them are design comparisons; with
    outcome comparisons all of them can be outcome comparisons, leaving `Õ(ε^{-(2+d_a)})` design comparisons
    for the unmeasured part. The order of total human effort is unchanged; the benefit is the price
    difference `c_D − c_O` on the `g`-share."
  - State the `N_O + N_D` lower bound in the same sentence as the `N_D` gain, never in a later remark.
  - For `thm:sep`: "human effort free of `d`; the `d`-dependent sample complexity is paid in simulations",
    with the condition of MJ1 and the caveat that the lower bound is asymptotic.
  - Keep the phrases "existence result" and "not rate-optimal" for `prop:naive`.

## 6. Numerical checks (scripts in `code/review_checks_theory/`, prefix `r10_`)

| Script | What it checks | Result |
|---|---|---|
| `r10_constants.py`, `r10_cphi_quick.py` | `C_φ(p,ν,ℓ)` by radial Fourier quadrature, two resolutions; spatial cross-check for `p = 1`, `ν = 1/2, 3/2` | `C_φ(4, 5/2, 1) = 473.5`; `(2, 5/2) → 36.19`; `(4, 3/2) → 44.59`; `(1, 5/2) → 9.197`; `(1, 3/2) → 2.270`; `(4, 5/2, ℓ=¼) → 16.0`. Fourier and spatial agree to 4 digits |
| same | `Λ_φ`; regime of `thm:sep`(ii) | `Λ_φ = 2.170`; `ε_max = 3.300e-5`, `M = 16`, bound `1.84e9` at `ε_max` |
| same | `κ(D)` identity; sample-size coefficients; error budgets; `KL ≤ (u−v)²/8` on 10⁶ pairs | all as in the paper; largest `KL − (u−v)²/8` is `−4e-12` |
| same | local exponent of the Matérn kernel metric | `min{ν, 1}` (`ν = 1` shows the logarithm) |
| `r10_naive_learner.py` | Monte Carlo of `prop:naive`(a) and (b) as written: `d = 2`, `m = 1`, `d_a = 1`, `ε = 0.4`, `δ = 0.1`, 150 instances (generic, needle `g`, extremal `a`) | failure rate 0 for both; largest regret `0.055` (a), `0.067` (b). Sample sizes scaled by `1e-2`, `1e-3`: still 0 failures. At `1e-4`: 18% (a), 7% (b). So the constants have about three orders of magnitude of slack |
| same | `cor:T2a`(g) for the `B_a := 0` learner | 0 violations of `r ≤ Δ_a + 2ε'` in 40 instances |
| `r10_needles.py` | needles of `lem:packing` in the class, `p = 1`, exact norms | norm and Lipschitz constraints both hold; Lipschitz binds for `ν = ½`; `M ∝ ε^{-1}` with `L`, `ε^{-2}` without |
| same | finite-armed needle game, learner probing two needles per query | needs 24 to 49 times `M/(8ε²)`; bound not violated |
| `r10_crossover.py` | accuracy at which lower bound (ii) exceeds upper bound (iii) | `ε ≈ 1e-25` (`Θ_lin`), `1e-30` (general `g`, `m = 1`) |

The Monte Carlo used binomial draws in place of individual Bernoulli responses and Gaussian simulation
noise; both are exact for these non-adaptive learners. It was a small run (150 instances per setting), so
it confirms the guarantee is not violated; it does not measure the failure probability precisely.

## 7. Externally cited facts

| Fact | Status | Source read |
|---|---|---|
| Bull 2011, Lemma 1 (Fourier norm, convention `e^{-2πi⟨x,ξ⟩}`, assumptions: continuous integrable PD, `K̂` isotropic radially non-increasing) | **verified** | ar5iv HTML of arXiv 1101.3501, read through the fetch tool's extraction (first 100k characters), not the raw LaTeX |
| Bull 2011, Lemma 2 (restriction; norm is the infimum over extensions; attributed to Aronszajn §1.5) | **verified** | same |
| Bull 2011, Lemma 5 (`‖f‖²_{H_{tθ}(S)} ≤ C″ t^{2ν} ‖f‖²_{H_θ(S)}`, `t ≥ 1`) | **verified**; it is a lengthscale lemma, not the bump lemma (m11) | same |
| Bull 2011 bibliographic data (JMLR 12:2879–2904, 2011) | **verified** | jmlr.org |
| Cai & Scarlett 2021, Lemma 4 (spatial bump, `‖g‖_k ≤ c_1 (2ε/h(0)) w^{-ν} ‖h‖_k`, attributed to Bull Sec. A.2 and Lemma 5); Theorem 1 Matérn bound with `log(1/δ)` | **verified** | ar5iv HTML of arXiv 2008.08757, same caveat |
| Kayal et al. 2025, Remark 4.6 (phrases "a formal comparison is not strictly valid", "an informal justification of the tightness of our bounds"); Corollary 4.5 (`T = Õ(log(1/δ)/ε^{2+d/ν})`, regret in preference-probability units) | **verified** | arXiv HTML v1 of 2505.23673, same caveat; PMLR version not opened |
| Lin et al. BOPE venue | AISTATS 2022 according to the arXiv listing | arXiv abstract page |
| Rasmussen & Williams Eq. (4.15) | **could not verify** the equation number | chapter PDF downloaded; text not extractable here. The formula is confirmed numerically (Fourier and spatial norms agree) |
| Wendland §10.2; Aronszajn §1.5 (primary sources) | **not verified** | known only through Bull's attribution |
| Steinwart & Christmann Thm 4.21; Steinwart, Hush & Scovel 2006; Dyer & Sarin 1979; Keeney & Raiffa 1976 | **not verified** | not opened |
| Scarlett, Bogunovic & Cevher 2017; Xu et al. 2024; Ben Yahmed et al. 2026 | **not re-opened** | rely on `notes/05` |
| Minimax rate `ε^{-(2+d/ν)}` for learning `h` from noisy simulations (used only in my comment under MJ2) | from memory, **not verified** | — |

---

# Round 3 — delta review of revision 3 (2026-11-30)

Scope: only what changed since the read above. Line numbers refer to the 2029-line file. Paper files were
not edited. Checks are in `code/review_checks_theory/r10_round3.py`.

## R3.0 Bottom line

- **All six new or changed items are correct as stated.** No fatal or major issue.
- **One correction to my own Round 2 report, which the revision copied.** In MJ2 I wrote that the
  three-query learner's proved total cost is "asymptotically larger than the simulator-free learner's".
  That compared an upper bound with a lower bound. It is not a valid ranking of the two learners. The
  revision repeats it at 1329–1337. Fix in R3.2.
- Two wording points remain under item 6 (minor).

## R3.1 Verdicts

| # | Item | Lines | Verdict | Worst issue |
|---|---|---|---|---|
| 1 | Corollary `cor:sep`, counterexample, crossover values | 1450–1500 | correct | cosmetic |
| 2 | `N_S` order; reworded `thm:sep`(iii); table | 1319–1337, 1408–1414, 1502–1539 | correct with one fix | minor (R3.2, my error) |
| 3 | `prop:naive`(c), simulator-free net learner | 1174–1178, 1296–1304 | correct | — |
| 4 | Lemma `lem:cube` (`h° = t·(x_1,…,x_m)`) | 1694–1715 | correct | — |
| 5 | Lemma `lem:matern-metric`; `ν_a < 1` case | 1078–1117, 1803–1810, 1829–1836 | correct | — |
| 6 | `a = 0` statements; "reallocation" wording | 1588–1600, 1717–1745, 1787–1802 | correct with fixes | minor (R3.3) |

## R3.2 Notes per item

**1. `cor:sep`.**
- Upper bound: `N_Y(ε/(60L)) ≤ ⌈60LB_h√m/ε⌉^m` follows from `lem:matern-metric`(b) with `C = 2B_h`,
  `β = 1`. `N_A` bound follows with `(C_a, β_a)`. So `N_O + N_D = O(ε^{-(2+e_3)} log(1/ε))` with
  `e_3 = max{m, d_a/β_a}`; on `Θ_lin`, `e_3 = d_a/β_a`. Correct.
- (a) and (b) follow. Counterexample `d = 4`, `ν = 5/2`, `m = 2`: `3.6 < 4`. Correct on `Θ_sep`. Cosmetic:
  say "on `Θ_sep`", because on `Θ_lin` with `d_a = 1` the same numbers satisfy the condition.
- Crossover, recomputed by root-finding: `5.4e-25` (`Θ_lin`) and `6.1e-27` (general `g`). The paper's
  `5e-25` and `6e-27` are right. Coefficients confirmed: lower bound `ε^{-3.6}/(7.4e6)` (asymptotic form
  without the floor), `8.0e5`, `9.8e6`, logarithm arguments `300/ε` and `3600/ε`.

**2. `N_S` and the table.**
- `ρ ≤ max{C_x, C_a}‖·‖^{min{β_x, β_a}}` at distances at most 1, so
  `N_X(η) = O(η^{-d/min{β_x,β_a}})` and `N_S = Õ(ε^{-(2+d)})` for `ν > 1` and Lipschitz `d_{κ_a}`. Correct.
  The parenthetical about using the Hölder bound only at distances at most 1 is right.
- Table: all four rows match the cited results; the class named in each cell is now correct.
- **Fix (my Round 2 error, minor).** 1329–1337 says the proved three-query bounds are "asymptotically worse
  than the simulator-free lower bound" in total query count and cost. The proved simulator-free upper bound
  on `Θ_sep` is `prop:naive`(c), `N_D = Õ(ε^{-(2+d)})`, the same order as `N_S`. No simulator-free learner
  with `ε^{-(2+d/ν)}` comparisons is proved on `Θ_sep` (the bound of Kayal et al. needs `U` in an RKHS ball,
  which holds on a subclass such as linear `g`, not on all of `Θ_sep`). Replace by: "In total query count
  the proved bounds for all learners are of order `ε^{-(2+d)}`; the three-query learner is not shown to use
  fewer queries in total than a simulator-free learner. The claims concern human effort only."

**3. `prop:naive`(c).** Star of design comparisons from `c_0` over the `ρ`-net. Union bound
`2(|C|−1)e^{−2nt²} ≤ δ` gives the stated `n`. Errors `ε/10` each; regret `≤ ε/5 + ε/5 = 2ε/5`. Uses only A1,
A2 and the known kernels. Correct.

**4. `lem:cube`.** Yes, legitimate.
- `ψ_j = x_j χ` is in `C_c^∞(R^d)`, hence Schwartz, hence has finite `H_k(R^d)` norm by `fact:fourier`(a),(c).
- On `[0,1]^d`, `χ = 1`, so `tψ_j` restricted to the cube is `t·x_j`. `fact:fourier`(b) says the restriction
  is in `H_k([0,1]^d)` with norm at most `t‖ψ_j‖ ≤ B_h`.
- This is the construction I proposed, not a different one: the cutoff is invisible on the cube.
- `t ≤ B_h` (evaluate at `(1,…,1)`), so `[0,t]^m ⊆ Y`; `t ≤ 1` so `ϱ = t` is admissible in `prop:ND`.
- Sanity check in one dimension: the grid estimate of `‖x‖` on `[0,1]` converges (about `1.25` for
  `ν = 3/2`, about `1.42` for `ν = 5/2`, `ℓ = 1`; indicative only, eigenvalue-truncated).

**5. `lem:matern-metric`.** Re-derived line by line.
- `ν > 1`: `d_k² ≤ 4π²‖x‖² ∫K̂‖ξ‖²`, integral `≤ 1 + c'ω_p/(2ν−2)`. Correct.
- `ν < 1`: split at `R = 1/‖x‖`; the two pieces give `2π²‖x‖² + c'ω_p(π²/(1−ν) + 1/ν)‖x‖^{2ν}`. Correct;
  the case `‖x‖ > 1` is handled by `d_k² ≤ 4`.
- (b) correct. Numerically `sup_r d_k/r^β` is between `1.28` and `1.94` for `ν ∈ {0.3, 0.5, 0.75, 1.5, 2.5}`,
  below the proved constants (about `6.3` to `7.1`).
- Use: with `β_a = ν_a < 1`, `prop:ND`(c) gives `N_D = Õ(ε^{-(2+d_a/ν_a)})`, matching (d). The `ν_a < 1` case
  of the former conjecture is proved. The conjecture is now correctly restricted to `ν_a > 1`.

**6. Wording.** The `a = 0` relabelling is stated plainly (1789–1794) and (c) now names the right learner.

## R3.3 Remaining wording points (minor)

- **"The order of `N_O + N_D` is unchanged" (1598) is proved only as a lower bound.** For `ν_y > 1` the
  three-query learner's proved `N_O` is `ε^{-(2+m)}`, above the lower bound `ε^{-(2+m/ν_y)}`. Write "the
  lower bound on `N_O + N_D` is the same" and keep the caveat at 1622–1623 next to it.
- **The example at 1801 hides its price.** For `m = 3`, `ν_y = 2`, `d_a = 1`: design comparisons fall from
  `Ω(ε^{-3.5})` to `Õ(ε^{-3})`, but the proved cost is `Õ(ε^{-5})` outcome comparisons. That exceeds the
  `{S,D}` lower bound on total effort (`ε^{-3.5}`), though it is below the `{S,D}` proved upper bound
  (`ε^{-6}`). Add this sentence to `rem:ND-status`(2).
