# 79 — Adversarial review of the condensed theory appendix (2026-12-01)

Scope: icml/sections/{app_overview,app_theory_setting,app_theory_main,app_theory_nohint}.tex vs. the long
version (paper_backups/icml_before_cuts_20261201/sections/app_theory_*.tex), supplement pointers, the
main-text \cref targets, and Tables 5/6. No file was edited.

## Checks that passed
- **The supplement is verbatim.** `diff -q` of tech_supplement/sections/{app_theory_setting,main,nohint,macros_theory}.tex
  against the backup gives no differences.
- **The supplement builds cleanly.** A fresh build (TeX Live 2024 latexmk, outdir paper_work/review79_build/)
  has 0 undefined refs/cites; the only warnings are font-shape warnings.
- **All 29 `\supp{}` pointers resolve correctly** against review79_build/supplement.aux:
  P1=S1.6, T2a=S1.15, CorT2a=S1.16, needle=S1.21, Def sep=S1.29, sep=S1.30, cube=S1.35, ND=S1.36, aug=S2.1,
  missp=S2.2, Sec. alg=S2.2, Alg. 1, T1=S2.5, BI=S2.6, T1-U=S2.8, net=S2.9, C1=S2.10, Fact ig=S2.11,
  kernels=S2.12, m0=S2.14, cost=S2.16, CorND=S2.17, kayal=S2.18, Lemma P=S2.26, split=S2.31, const=S2.34.
  The one wrong-looking pointer is "\supp{S1.1}" (finding 18).
- **These statements match the long version:** Lemma cp, Cor T2a(a)–(c), Thm sep(i)/(ii) constants
  (ε_max = 4^{-ν}B_h/(2C_φ), which depends on d, ν, ℓ and B_h as claimed; M ≥ 4^{-d}(...)^{d/ν}), Prop ND(a)–(c)
  (= long (a),(b),(d)), Cor C1 (the stricter band ε/(4+2√(120G)) implies both long conditions; both β̄ forms correct),
  the range c ∈ [1, √(1+2/τ)], κ_R<6, the Cor ND exponents, the Prop cost inequality, and the NH scaling display.
- **The proof sketches are sound** for: the T2a "r_+ + r_- ≥ Δ" display, the KL bound (2ε)²/8 = ε²/2, the needle
  counting, the P1 proof idea, and the localisation/Hessian description of Lemma P.

## Findings

### 1. CONFIRMED-ERROR: Thm A.2 (`S:thm:T2a`) is stronger than the long version and false as written
The condensed statement says that on (h,g,a*) **or** on (h,g,−a*) the learner has expected regret ≥ Δ/2 **and**
regret ≥ Δ/2 with probability ≥ 1/2. This reads as one instance carrying both bounds. The long version (eq. S:eq:T2a)
takes the two maxima separately.

Counterexample: take g∘h constant, so s ≡ 0 and M_+ + M_- = Δ. A data-ignoring learner recommends a design A with
r_+(A) = 0.4Δ, r_-(A) = 0.6Δ (A exists by the intermediate value theorem on [0,1]^d) with probability 0.6, and
argmax(−a*) with probability 0.4. Then:
- E r_+ = 0.64Δ, but P(r_+ ≥ Δ/2) = 0.4;
- E r_- = 0.36Δ, but P(r_- ≥ Δ/2) = 0.6.

So no single instance has both properties. The main-text Thm 3.1 states only the expectation and is fine.

Fix (lines 76–80):
```latex
every learner that uses only simulations and outcome comparisons --- randomised or not, with any
number of queries, even if told $h$, $g$ and $a^\star$ but not its sign --- has expected regret at
least $\Delta_a(h,g)/2$ on one of $(h,g,a^\star)$, $(h,g,-a^\star)$, and regret at least
$\Delta_a(h,g)/2$ with probability at least $\frac12$ on one of them (possibly the other).
Hence no such learner is $(\epsilon,\delta)$-correct for $\epsilon<\Delta_a/2$ and $\delta<\frac12$.
```

### 2. CONFIRMED-ERROR: "(LOC) holds once the round is long enough" (Notation paragraph, line 98–99) is false in general
(LOC) is 2√(κ/λ) ρ_R σ^max ≤ 1/4, and ρ_R contains (w̄/4)√N_D. At a fixed simulation budget this gives
ρσ^max ≳ w̄√Γ, which does not shrink. The √Γ̂·σ^max part also needs Γ(n)²/n → 0. The long version says so itself
("For a fixed simulation budget this is false", reading of T1; Cor C1(a); the non-vacuous-regime list).

Fix:
```latex
The \emph{localisation condition} (LOC) says that the posterior standard deviations of round~$R$ are small
compared with the inverse confidence multiplier; it holds for long rounds provided the information gain
grows slower than $\sqrt n$ and the simulations keep $\wbar\sqrt{\ND}$ bounded (\supp{Thm.~S2.5}).
```

### 3. CONFIRMED-ERROR (same cause): "a correction that is at most of order κ_R for long rounds" (C_R bullet) and "ζ_2 is at most 1 for long rounds" (Cor B.3)
ζ_R ≤ 1 requires (SO). The long version shows (SO) fails at a fixed simulation budget (ζ_R grows like w̄²√(N_DΓ)), and
Cor C1(a) adds the extra requirement w̄^+ ≤ 1/√N_D for exactly this reason.

Fix (C_R bullet):
```latex
plus a correction $\kappa_R\zeta_R$ with $\zeta_R\le1$ for long rounds when, in addition, $\wbar^+\le\ND^{-1/2}$.
```
Fix (Cor B.3):
```latex
the correction $\zeta_2$ is at most $1$ for long rounds provided $\wbar^+\le\ND^{-1/2}$
(a stronger simulation requirement, \supp{Cor.~S2.10}(a)).
```

### 4. CONFIRMED-ERROR: false determinant claim in the proof sketch (line 187–188)
The sketch says "the determinant of a sum of positive semi-definite matrices is at most the product of the
determinants". This is false: det(I+I) = 2^n > 1 = det(I)det(I). The long version (proof of Lemma mixed-ig) uses
det(I+P+Q) ≤ det(I+P)det(I+Q).

Fix:
```latex
and $\det(I+P+Q)\le\det(I+P)\det(I+Q)$ for positive semi-definite $P,Q$. Hence
```

### 5. CONFIRMED-ERROR (minor): Thm B.1(a) misdescribes σ̄_1 and "the best candidate survives"
In the long version, σ̄_1 = sup over x,x' ∈ M_1 = X_c (all candidate pairs), not over survivors. Without burn-in,
only x* ∈ M_2 is proved, i.e. x* survives round 1, not all rounds.

Fix:
```latex
\item \emph{(without burn-in)} the best candidate survives round~1, and
  $U^\star_{\mathrm c}-U(\xhat)\le2\beta_1\sbar_1+2\wbar$, where $\sbar_1$ is the largest posterior
  standard deviation, after round~1, among all pairs of candidates;
```
The overview paragraph "Why elimination in rounds works" makes the same overclaim. Fix:
"Once the burn-in condition holds, the best design is never removed ... After the first round all survivors are
within one logit unit of each other".

### 6. GAP: Thm B.1 drops "option (A)"
Part (b) with the pointwise multiplier (C_R with log|X_c| and ζ_R) holds only under option (A). Under option (U),
C_R carries √Γ instead.

Fix (line 102–103):
```latex
Run PM-MR with option (A) of \supp{Algorithm~1} (pointwise multiplier when (LOC) holds), $\NS\ge1$ and $R\ge2$.
```
Add "option (A)" to Cor B.6 (`M:cor:ND`), Prop B.10 (`NH:prop:split`) and Prop B.11(i) (`NH:prop:const`), as in
Suppl. S2.17/S2.31/S2.34.

### 7. GAP: "vector of logit errors, whose norm is at most (w̄/4)√n^D_r" (line 166–167)
The logit errors have norm ≤ w̄√n^D. The (w̄/4)√n^D bound is for the probability-scale biases b_i = μ(u_i+e_i) − μ(u_i).

Fix:
```latex
The misspecification enters through the vector of response-probability biases $\mu(u_i+e_i)-\mu(u_i)$,
whose norm is at most $\frac{\wbar}{4}\sqrt{\nD_r}$.
```

### 8. GAP: A_R bullet hides λ
A_R ≤ 2 + √(κ c_8(τ)(Γ_a+Γ_y)/(2λ)), with c_8 ≤ κλ+4. This is O(κ√Γ) only for λ ≍ 1.

Fix:
```latex
$A_R=2+O\bigl(\kappa_R\sqrt{\Ga(\ND)+\Gy(\ND)}\bigr)$ for $\lambda$ of order one
```

### 9. GAP: Prop A.1(b) (`S:prop:P1`) is ambiguous and drops B_g, L, B_a > 0
Read universally, (b) is trivial (any such pair is indistinguishable by (a)). Read existentially, it needs
B_g, L, B_a > 0 (long (i)(b)).

Fix:
```latex
\item Suppose $\Bg,L,\Ba>0$ and the kernels of $g$ and $a$ \emph{overlap along $h$}: some non-constant
  $\delta\circ h$, with $\delta$ Lipschitz in the RKHS of $g$, also lies in the RKHS of $a$ up to a constant.
  Then there are two admissible instances, $(h,t\delta,0)$ and $(h,0,t(\delta\circ h+c))$ for some $t>0$,
  that attribute the same non-constant utility to $g$ and to $a$ respectively and are indistinguishable.
```

### 10. GAP: Thm A.3 (`S:thm:sep`) under-states the class
"the kernel of g contain y ↦ y_1" omits ‖y↦y_1‖_{k_y} ≤ B_g and L ≥ 1, which the hard instances need (also
B_a > 0 and diam_{κ_a} > 0 for (i)). The pointer to Def. S1.29 covers this, but the in-line description is weaker.

Fix:
```latex
and let the kernel of $g$ contain $y\mapsto y_1$ with norm at most $\Bg$, with $L\ge1$ (the class $\Tsep$ of \supp{Def.~S1.29}).
```

### 11. GAP: Remark A.4 presents numerical estimates as fact
"ε_max and the constant shrink with d" rests on numerical quadrature of C_φ. The long version says "These numbers are
numerical estimates, not proved bounds".

Fix:
```latex
The bound is asymptotic: numerically, $\epsilon_{\max}$ and the constant shrink with $d$ (for $d=4$, $\nu=\frac52$
and unit length-scale, $\epsilon_{\max}\approx3\times10^{-5}\Bh$; numerical estimates, not proved bounds).
```

### 12. GAP: Prop A.5 (`S:prop:ND`) asserts existence of the cube map too broadly
"one exists when d ≥ m" holds for X = [0,1]^d, a Matérn k_x and Y ⊇ [−B_h,B_h]^m (Lemma S1.35), not in general.
Also, "The matching upper bound is Cor B.6" holds only for ν_y > m, ν_a > d_a.

Fix:
```latex
(one exists for $\cX=[0,1]^d$ with $d\ge m$, a Mat\'ern kernel for $h$ and $\cY\supseteq[-\Bh,\Bh]^m$;
\supp{Lemma~S1.35}).
```
and
```latex
For $\nu_y>m$ and $\nu_a>d_a$, the matching upper bound is \cref{M:cor:ND}.
```

### 13. GAP: Remark B.2 (Burn-in) omits a condition and the hardest case
- The sufficient condition also needs w̄^+ ≲ 1/(κ_1√G_1) (Prop S2.6).
- "first met after 3,000 to 10,000" omits B_g = B_a = 1, where (BI) was not reached at 100,000. These were also the
  smallest *tested* lengths.

Fix:
```latex
A sufficient deterministic first round has of order $\kappa_1^2G_1(G_1+\log(R/\delta))$ design comparisons and
needs $\wbar^+\lesssim1/(\kappa_1\sqrt{G_1})$, with ... (\supp{Prop.~S2.6}). It is large: on a 4-dimensional linear
toy problem an independent numerical check found (BI) at the smallest tested lengths $3{,}000$ ($\Bg=\Ba=0.05$) and
$10{,}000$ ($\Bg=\Ba=0.3$) design comparisons, and not at $100{,}000$ for $\Bg=\Ba=1$; at $100$--$200$ comparisons
the bound of part (a) exceeds the range of the utility.
```
Cor B.3's "a burn-in round long enough for (BI)" should likewise read "a burn-in round satisfying the sufficient
condition of \supp{Prop.~S2.6}".

### 14. GAP: Remark B.5 (`M:cor:kernels`) simulation counts are for the uniform-multiplier column only
Under Thm B.1(b) with (SO), the counts are multiplied by B² + log(|X_c|/δ) = O((m+d_a)log(1/ε)) (Suppl. S2.12, last sentence).

Fix — append:
```latex
These counts are for $A_R\wbar^+\le\epsilon/2$; keeping $\zeta_R\le1$ in \cref{M:thm:main} multiplies them by
$O((m+d_a)\log(1/\epsilon))$.
```

### 15. GAP: Remark B.8 (`M:cor:m0`) drops "up to ζ_R"
The long version reproduces Kayal Cor 4.4 "up to the additive correction ζ_R in the multiplier"; it also uses the
constrained fit in later rounds when (LOC) fails.

Fix:
```latex
\Cref{M:thm:main} then reproduces their Corollary~4.4 in the stronger utility-gap form, up to an additive correction
$\zeta_R$ in the multiplier, under the explicit conditions (BI) and (LOC) in place of their $T\ge T_0$ (\supp{Cor.~S2.14}).
```

### 16. GAP: Remark B.9 (`M:rem:kayal-gap`) wording
- "an inequality ... stated for norm-bounded parameters on the unconstrained fit" garbles the point. The point is
  that the inequality is *stated for* norm-bounded parameters but *applied to* the unconstrained fit.
- "(none observed for λ ≥ 0.1)" is inexact: the long version reports a frequency below 0.01 at λ = 0.1, i.e. no
  violation of the nominal level. The reader also needs δ = 0.1 to see that 0.12 is a failure.

Fix:
```latex
and it applies an inequality of \citet[Lemma~12]{pasztor2024}, stated for norm-bounded parameters, to the
unconstrained fit. In a fixed design of $400$ orthogonal duels with $\delta=0.1$, exact simulation shows the stated
interval failing with frequency $0.12$ at $\lambda=0.01$ and $0.29$ at $\lambda=0.001$ (below the nominal $0.1$ for
$\lambda\ge0.1$).
```

### 17. GAP: Prop B.7 (`M:prop:cost`) formal statement is stronger than the long version
The condensed statement says "is cheaper ... iff". The long version compares *sufficient budgets* from the variance
bound at the *same* τ. The "Proof idea" says this, but the statement does not.

Fix:
```latex
Fix a target for the remaining variance in the last round and the regulariser $\tau$, the same for both allocations.
... The cost-optimal mixed budget that guarantees this target is cheaper than the design-only budget that guarantees
it if and only if
```

### 18. GAP: Prop B.11 (`NH:prop:const`) hidden constants and regime
- (i): Õ also depends on B_h (through log|X_c| and C_0'; long version). Add "$\Bh$" to the list. Option (A) is
  missing (see finding 6).
- (ii): "For small ε" is ε ≤ 4^{-ν}s/(2C_φ), a regime that shrinks with s, while (i) stresses uniformity in s.
  Fix: "If $\epsilon\le4^{-\nu}s/(2C_\varphi)$, every ...".

### 19. GAP: Remark B.12 (`NH:rem:hintfloor`) overstates when the floor is 0
"it is 0 when ĥ's error factors through ĥ" is stronger than the long version. The long version needs, for example,
ĥ = φ∘h with φ invertible **and** g∘φ^{-1} in the B_g-ball.

Fix:
```latex
it can be $0$, for example if $\hhat=\phi\circ h$ with $\phi$ invertible and $g\circ\phi^{-1}$ in the $\Bg$-ball.
```

### 20. GAP (pointer style): "formally: \supp{S1.1}" (setting, line 10)
This prints "Suppl. S1.1", which is also Lemma S1.1 (the cp lemma). Fix: `\supp{Section~S1.1}`.

### 21. GAP (main text, read-only): Table 1 row {S,O} "N_O ≍ Γ_y/ε² if a≡0" has no support in the paper appendix
Cor a0 was moved to the supplement only (S2.13), and no remark carries this label. Suggest adding "(Suppl. Cor. S2.13)"
to the Table 1 caption or the cell.

### 22. OK: main-text \cref targets that now print "Remark B.x"
- 03_theory l.74 "bound exceeds the utility's range at 100–200 comparisons (\cref{M:prop:BI})" → Remark B.2 states
  this. OK.
- Cor 3.4 header \cref{M:cor:C1,M:cor:net} → Cor B.3 + Remark B.4. B.4 gives the min{γ, m+d_a} effort formula. OK.
- l.71 "d enters only through the simulations ... smaller than ε/2" (\cref{M:cor:C1,M:cor:kernels}) → supported
  (C1 band ⇒ A w̄ ≤ ε/2; Remark B.5). OK.
- 06_related \cref{M:cor:m0,M:rem:kayal-gap} for "builds on the multi-round structure of Kayal" → supported. OK.
- main.tex Limitations \cref{M:prop:BI}, \cref{S:rem:lower-scope}, \cref{NH:sec}; app_effort \cref{NH:rem:hintfloor}
  → supported. OK.
- Optional, as in note 75: Thm 3.3's "β² ≍ B² + log(|X_c|/δ)" and "α ≲ √(Γ_a+Γ_y)" hide κ_R (<6 only without last-round
  outcome comparisons) and need ζ_R ≤ 1 (finding 3).

### 23. OK, with small suggestions: Table 5 (query type → term) and Table 6 (proof roadmap)
**Table 5** is accurate: the three terms, their sources and the "min" alternative (N = N_O or N_D) match (M:eq:three).
Suggestions:
- Simulation row: "information gain of h (d variables), amplified by A_R ≈ κ_R√(Γ_a+Γ_y)", because A_R also grows with
  the comparison gains.
- Design row: "(d_a variables under A7)".
- The table overflows by 15 pt (build_theory/main.log, app_theory_main.tex lines 45–54). Shorten the middle cell,
  e.g. "outcome (N=N_O) or design (N=N_D) comparisons".

**Table 6** is accurate: band → per-round interval → elimination 2β_Rσ̄_R + 2w̄ → σ̄_R² ≲ Γ/N matches Lemmas sim/U/P,
induction (d_r) and Lemma V. It is labelled `fig:proof-roadmap` but is a table; it prints "Table 6", which is correct.

### 24. OK: the appendix overview map table
Every main-text result points to the right appendix item(s). There is no row for Table 1's a≡0 cell (finding 21).
