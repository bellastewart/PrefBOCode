# 69 — Adversarial review: the "reduction, written out" paragraph (app_theory_main.tex) and the r8 theory edits (2026-12-01)

Scope: the paragraph that replaced the `\CHECK` in the "Convention on operators" paragraph
(`paper/icml/sections/app_theory_main.tex`, now lines 976–1004). I compared it against the pre-r8 backup
(`<scratchpad>/r8/pre/sections/app_theory_main.tex`, old line 995) and against `paper/main_theorem.tex:1175–1187`,
which still has the `\CHECK`. I also checked every place that uses the convention or Eq. `M:eq:woodbury`
(lines 1062–1100, 1123, 1155–1290, 1316–1336), the `main.tex` cleveref change, and the r8 diffs in
`app_theory_setting.tex`, `app_theory_nohint.tex` (unchanged), `03_theory.tex` (unchanged) and `app_overview.tex`.
I did not edit the paper.

Note on the brief: in the paper, 𝒮 is `span{φ_i}` (the span of the comparison features). It is not a "hint set". The
derivation uses it with that meaning, consistently with Lemma M:lem:SN and Lemma M:lem:ell.

Verdict: **no CONFIRMED-ERROR.** Every algebraic step is correct. I checked the two Woodbury identities numerically
(random 7-dim example, n = 4, τ = 0.3; residuals ~1e-15). There are four GAPs, all wording or precision; none
affects a theorem.

## Findings

**1. OK — splitting into 𝒮 and 𝒮^⊥, and invertibility.**
- 𝒮 is finite-dimensional, so it is closed and 𝒲 = 𝒮 ⊕ 𝒮^⊥ (𝒲 = H_y ⊕ H_a is a Hilbert space).
- Both subspaces are invariant, and T acts as cI on 𝒮^⊥ because ⟨φ_i, v⟩ = 0 there.
- T_𝒮 ⪰ cI because α_i ≥ 0. So T^{-1} = T_𝒮^{-1} ⊕ c^{-1}I and ‖T^{-1}‖ ≤ 1/c.
- T is bounded because it is a finite sum of rank-one bounded operators.
- The derivation needs c > 0. The convention states this, and every instance satisfies it: τ, λ, τ_r > 0.

**2. OK — the cross term in the Loewner splitting.**
⟨v_𝒮, (T′−T)v_⊥⟩ = (c′−c)⟨v_𝒮, v_⊥⟩ = 0, so the displayed decomposition is exact. The "joint span" device is valid
because the convention allows α_i = 0.

**3. GAP (minor) — "if and only if" needs 𝒮^⊥ ≠ {0}.**
- The convention says 𝒲 "may be" infinite-dimensional, so a finite-dimensional RKHS (for example a linear or
  polynomial k_y) is not excluded. If 𝒮 = 𝒲, then 𝒮^⊥ = {0} and "c ≤ c′" is not necessary.
- Only the "if" direction is used: in Lemmas U and P (∇²𝓛 ⪰ κ^{-1}V, G and H ⪰ κ^{-1}V) and in Lemma ell(c)
  (V_i ⪰ V_{i−1}).
- Corrected LaTeX:
```latex
+(c'-c)\|v_{\perp}\|^2$ for $v=v_{\mathcal S}+v_\perp$, so $T\preceq T'$ if
$T_{\mathcal S}\preceq T'_{\mathcal S}$ and $c\le c'$ (and only if, when $\mathcal S^\perp\neq\{0\}$); the same splitting applies to inverses,
square roots and quadratic forms: $T^{-1/2}=T_{\mathcal S}^{-1/2}\oplus c^{-1/2}I$ and
$\ip{\psi}{T^{-1}\psi}=\ip{\psi_{\mathcal S}}{T_{\mathcal S}^{-1}\psi_{\mathcal S}}+c^{-1}\|\psi_\perp\|^2$.
```
- The square-root clause also closes GAP 4(b).

**4. GAP — the opening sentence overclaims what "every operator below" is. The written-out reduction covers this, but
only implicitly.**
- "Every operator below has the form cI + Σ α_i φ_i⊗φ_i, c > 0, α_i ≥ 0" is false as written:
  - V^{-1}, H^{-1}, G^{-1}, (V^y)^{-1} and V^{-1/2} (Lemma P Step 2, line 1248) are not of this form.
  - H − G (line 1271) has signed coefficients and c = 0.
- What the proofs need, and what the paragraph actually proves:
  - (a) the base operators V, V_i, V_{n_O}, ∇²𝓛(θ), G and H are of this form;
  - (b) inverses and square roots of them inherit the 𝒮 / 𝒮^⊥ splitting.
- The reduction says (b) for inverses but not for square roots. V^{-1/2}GV^{-1/2} ⪰ κ^{-1}I relies on it.
- Corrected LaTeX for the first sentence of the convention:
```latex
\paragraph{Convention on operators.} $\cW$ may be infinite-dimensional. Every operator below is
either of the form $cI+\sum_{i\le n}\alpha_i\phi_i\otimes\phi_i$ with $c>0$, $\alpha_i\ge0$ (bounded,
self-adjoint, positive, boundedly invertible), or an inverse, square root or difference of such
operators; all of them leave $\mathcal S:=\spn\{\phi_i\}$ and $\mathcal S^\perp$ invariant and act as
scalars on $\mathcal S^\perp$.
```
- The same sentence is in `paper/main_theorem.tex:1175–1179`, and that file still has the `\CHECK` at line 1187.
  `main_theorem.tex` is not in the ICML build, but if it is kept as the source of record it is now out of sync.

**5. OK — the first Woodbury identity.**
- VΦ^⊤ = τΦ^⊤ + Φ^⊤ΦΦ^⊤ = Φ^⊤(K+τI). K + τI ≻ 0 and V is invertible by item 1, so V^{-1}Φ^⊤ = Φ^⊤(K+τI)^{-1}.
- Then V(I − Φ^⊤(K+τI)^{-1}Φ) = τI.
- Taking ⟨ψ, ·ψ⟩ needs Φ^⊤ to be the adjoint of Φ. It is: ⟨Φ^⊤c, θ⟩ = c^⊤Φθ, which follows from the stated
  definitions, but the text does not say so. Optional: add "($\Phi^\top$ is the adjoint of $\Phi$)".
- Dimensions are consistent. I is the identity on 𝒲 in "τI + Φ^⊤Φ" and I_n in "(K+τI)". The equation itself
  writes I_n only on the right; this is standard, but consider writing `(K+\tau I_n)` throughout.

**6. OK — the second identity and ⪯ I_n.**
ΦV^{-1}Φ^⊤ = ΦΦ^⊤(K+τI)^{-1} = K(K+τI)^{-1}. This is symmetric because K and (K+τI)^{-1} commute, and its eigenvalues
ϱ/(ϱ+τ) lie in [0,1). The three downstream uses are valid:
- line 1096: σ_{i−1}(φ_i)² ≤ ‖φ_i‖²;
- line 1123: Cauchy–Schwarz;
- line 1170: ‖Φ^⊤b‖²_{V^{-1}} ≤ ‖b‖².

**7. GAP (notation) — k(ψ) is used before it is defined, and collides with other symbols.**
- Eq. `M:eq:woodbury` uses k(ψ). It was never defined in the pre-r8 text and is now defined only three lines
  later.
- k is also the generic kernel in γ^k_τ (line 65) and in Lemma M:lem:dueling-ig ("the k-kernel matrix").
- The letter c already means three things in this one paragraph:
  - the scalar in cI;
  - the vector in "Φ^⊤c = Σ c_i φ_i" (this one predates r8);
  - the vector c := ΦH^{-1}ψ in Lemma P.
- The constants c_4, c_8 and c_a also use c.
- Suggested LaTeX (define k(ψ) before the equation):
```latex
$K=\Phi\Phi^\top$, $V=\tau I+\Phi^\top\Phi$, $k(\psi):=\Phi\psi=(\ip{\phi_i}{\psi})_i$, $\|\psi\|_{V^{-1}}^2=\ip{\psi}{V^{-1}\psi}$. We use
```
  Then change "and with $k(\psi):=\Phi\psi$ this is the first identity" to "which is the first identity".
- Optional: replace "$\Phi^\top c=\sum_ic_i\phi_i$" with "$\Phi^\top v=\sum_iv_i\phi_i$ for $v\in\R^n$".

**8. GAP (minor) — determinants are not covered by the reduction text.**
- Lemma ell(a) (line 1094), Lemma V(b) (line 1318, "on 𝒮") and Lemma SN use det V|_𝒮 and ratios det V_n / det V_{n_O}.
- These are well defined after the reduction: 𝒮 is the span of all n features, and V_{n_O} is invariant on it. The
  identity det(V|_𝒮) = τ^p det(I_n + τ^{-1}K) is stated in Lemma SN. So this is consistent.
- Optional: add one clause to the reduction: "determinants are taken of the restriction to $\mathcal S$ (the span
  of all features involved)".

**9. OK — the derivation establishes the convention's claim.**
"Loewner-order manipulations are the finite-dimensional ones on 𝒮 plus scalars on 𝒮^⊥" now follows (with item 4
for inverses and roots). Nothing in Theorems M:thm:main, M:cor:*, M:prop:* or the main-text informal statements
changes. The paragraph is a proof detail only. It renders in the same paragraph as Eq. `M:eq:woodbury`; a
`\par` before `\emph{The reduction, written out.}` would read better.

**10. OK — the cleveref aliasing in main.tex does not change the meaning of any statement.**
- All aliased environments share the `theorem` counter. The `env/<name>/begin` hook runs inside the environment's
  group, so the alias is local.
- `main.aux` now types the labels as: theorem 7, lemma 25, proposition 11, corollary 9, remark 16, definition 4,
  example 3, fact 3, conjecture 1. `assumption` has its own counter and is unaffected.
- Main-text cross-references to theory labels:
  - 03_theory: S:thm:T2a, S:thm:sep, M:thm:main (all theorems);
  - 04/05: thm:main-informal, cor:effort-informal;
  - 06: M:cor:m0, M:rem:kayal-gap;
  - app_effort: M:prop:BI.
  All now print the correct type.
- I found no `Lemma~\cref`-style doubling, no `\ref`-based "Theorem" text that the change could alter, and no
  numbering change (the counter is unchanged).

**11. Other r8 edits that touch theory (app_theory_setting.tex):**
- (a) **OK, but the claim is strengthened.** Line 511: "we believe … not verified at source" became the assertion
  "this holds for the SE kernel, whose RKHS consists of restrictions of holomorphic functions on ℂ^m
  [Steinwart et al. 2006]".
  - The mathematics is correct: Steinwart–Hush–Scovel 2006 describe H_σ(X) through entire functions.
  - The sentence's own hypotheses (real-analytic on a connected open neighbourhood; 𝒴_0 has nonempty interior)
    keep the unique-continuation claim correct.
  - notes/66 says the source "was confirmed by search, not opened". Under the adversarial-review rule, someone
    should open the paper and record the theorem number before the claim goes from hedged to unhedged. If nobody
    does, use "(this holds for the squared exponential kernel, whose RKHS functions extend to entire functions on
    $\mathbb C^m$; see \cite{steinwart2006gaussian})" and keep it as is only after a source check.
- (b) **OK.** Line 1718: "(… so for ν_a < 1 the naive learner attains this exponent.)" has the same meaning as the
  old "our sentence that it does not attain it was wrong for ν_a < 1". It is also consistent with (3), which shows
  tightness via β_a = ν_a.
- (c) **OK.** Line 1727, "For ν_y ≥ 1 the exponent 2+m/ν_y is correct", agrees with part (a)'s
  Ω(ε^{-(2+m/max{ν_y,1})}).
- (d) **OK.** Line 1530: `Proposition~\ref{M:prop:cost}` resolves to "Cost-weighted allocation at a fixed variance
  target" (app_theory_main:703). This is the right target.
- (e) **OK.** The rest are wording changes only ("companion file" → "Appendix B", provenance removed, and so on).
  The C_φ note: "an independent computation agrees except at (2, 5/2), where it gives 39.0 instead of our 36.2" is
  neutral and accurate to the old text.

## Recommended edits (priority order)
1. Item 4: reword the first sentence of the convention.
2. Item 7: define k(ψ) before the equation.
3. Item 3: weaken "if and only if" and add square roots.
4. Item 11(a): check the source, or soften the SE-kernel assertion.
5. Sync `paper/main_theorem.tex:1175–1187` if that file is still maintained.
