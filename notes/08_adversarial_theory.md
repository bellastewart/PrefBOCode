# 08 — Adversarial review of the theory claims (T1–T6)

Date: 2026-11-30. Written by the adversarial-review agent. Every claim was assumed false until re-derived or read in the primary source.

## 0. How to read this file

**Verdict scale.** TRUE / FALSE / TRUE WITH CORRECTION / UNRESOLVED.

**Evidence tags.**

- `[SRC]` — I read this statement myself in the arXiv LaTeX source (e-print) of the paper named.
- `[DERIVED]` — my own derivation, given in full here. Not in any paper. Check it before relying on it.
- `[SKETCH]` — my own argument with steps or constants missing. Not a proof.
- `[NUM]` — small numerical experiment I ran (scripts listed in Sec. 8).
- `[MEMORY]` — recalled, not re-opened today. Verify before citing.

**What I opened (arXiv e-print sources, read directly):** Kayal et al. 2505.23673 v1 (Secs. 2–4, App. B, App. C in full); Pásztor et al. 2406.16745 (theorem statements, Sec. 4 text on the projected estimator, App. lemma statements); Xu et al. 2402.05367 (theorem statements); Bogunovic–Krause 2111.05008 (Lemma 1, Lemma 2, Thm 1 bound); Chowdhury–Gopalan 1704.00445 (Thms 1–3 statements); Lin et al. BOPE 2203.11382 (likelihood, Thms 1–2); Astudillo–Frazier 1911.05934 (model section, all propositions); Ben Yahmed et al. 2609.39351 (all lower-bound mentions, kernel corollaries); Scarlett–Bogunovic–Cevher 1706.00090 (Thms 1–2, setup, function-class construction); Lattimore–Szepesvári–Weisz 1911.07676 (proposition statements); Li–Lu–Zhou 1703.00048 (Thms 1, 2, 3 statements); Maran–Szepesvári 2605.05967 (abstract, Sec. on Lebesgue constant, related work — skim only).

**Not opened / could not open.** PMLR and OpenReview PDFs of Kayal et al. (only arXiv v1 read; arXiv lists v1 only). Xu grey-box 2306.05150 beyond its assumption list. Li–Zhao–Gu 2024, Bakhtiari et al. 2025, Lazzaro et al. 2026, Cai–Scarlett 2021 (downloaded, not read), Ma–Scarlett 2610.11082 (abstract summary only), Lattimore COLT 2023 (search snippet only), Krause–Ong 2011, Abeille et al. 2021, kernel Lebesgue-constant literature. Anything attributed to these is `[MEMORY]` or flagged.

## 1. Verdict table

| Claim | Verdict | One-line reason |
| --- | --- | --- |
| T1 | TRUE WITH CORRECTION | RKHS containment and additive information gain are correct. "Independent of d" fails through log\|X\| unless arms are netted in the (m + d_a)-dimensional embedding, and needs k_a to act on known coordinates. Learned h adds a misspecification term paid in simulations. |
| T2 | TRUE WITH CORRECTION | Hypothesis, rates, finite X, regret units confirmed. The proof gap is real, and worse than alleged: Theorem 4.7 as stated is false for small λ (explicit counterexample, Sec. 3.3). GINOP is a third fully sequential option with κ only in a lower-order term. |
| T3 | TRUE WITH CORRECTION | The inequality is correct as an upper bound. The √γ^a amplification is a Cauchy–Schwarz artifact for Matérn/SE designs (exact factor is a Lebesgue constant, numerically 1–3), real for worst-case feature geometries, and absent altogether under joint estimation. The Lattimore lower bound does not make it unavoidable here. |
| T4 | TRUE WITH CORRECTION | For known h the conjecture is correct, including no amplification of g-error. It adds nothing to T1 in the order of N_O + N_D. The h-error is amplified in every bound I can prove, but only simulations pay. The κ-free constant does not transfer to outcome duels. |
| T5 | TRUE WITH CORRECTION | All confirmed in arXiv sources. One addition: Astudillo–Frazier's appendix has a monotonicity proposition for EI-UU that is structural, not computational. |
| T6 | TRUE WITH CORRECTION | Exponent is right and the Bernoulli KL computation closes the argument. Constants' d-dependence is unspecified in the source (d is treated as Θ(1)). I found no published statement of this bound. |

## 2. T1 — composite kernel with known h

### 2.1 Pullback RKHS `[DERIVED]`

Let $\psi_y:\mathcal Y\to\mathcal H_{k_y}$ be the canonical feature map. Define $\tilde k(x,x')=k_y(h(x),h(x'))=\langle\psi_y(h(x)),\psi_y(h(x'))\rangle$. A kernel with feature map $\Psi$ into a Hilbert space $\mathcal W$ has RKHS $\{x\mapsto\langle w,\Psi(x)\rangle\}$ with norm $\min\{\|w\|:\langle w,\Psi(\cdot)\rangle=f\}$. Taking $\Psi=\psi_y\circ h$ and $w=g$:

```latex
g\circ h\in\mathcal H_{\tilde k},\qquad \|g\circ h\|_{\mathcal H_{\tilde k}}=\min\{\|g'\|_{k_y}:g'\circ h=g\circ h\}\le\|g\|_{k_y}\le B_g .
```

Requirement: $h(\mathcal X)\subseteq\mathcal Y$. The step is correct.

### 2.2 Sum of kernels `[DERIVED]`

Feature map $\Psi(x)=(\psi_y(h(x)),\psi_a(x))$ in the direct sum. $U=g\circ h+a=\langle(g,a),\Psi(\cdot)\rangle$, so

```latex
U\in\mathcal H_{K_h},\quad K_h(x,x')=k_y(h(x),h(x'))+k_a(x,x'),\quad \|U\|^2_{K_h}\le B_g^2+B_a^2 .
```

Correct. Correction of constants: $K_h(x,x)\le2$, while Kayal's Assumption 2.1 normalizes $k\le1$. Using $K_h/2$ gives norm bound $\sqrt{2(B_g^2+B_a^2)}$.

### 2.3 Information-gain subadditivity `[DERIVED]`

For PSD $A,B$ and $C=(I+A)^{-1/2}\preceq I$:

```latex
\det(I+A+B)=\det(I+A)\det(I+CBC)=\det(I+A)\det(I+B^{1/2}C^2B^{1/2})\le\det(I+A)\det(I+B).
```

So at any fixed point set $\tfrac12\log\det(I+\lambda^{-1}(K^{(1)}+K^{(2)}))\le$ the sum of the two terms, and maximizing each side:

```latex
\gamma_\lambda^{K_h}(T;\mathcal X)\le\gamma^{k_y}_\lambda(T;h(\mathcal X))+\gamma^{k_a}_\lambda(T;\mathcal X)\le\gamma^y_\lambda(T)+\gamma^a_\lambda(T).
```

Exact, no additive $\log T$ term. The first term is over $h(\mathcal X)$, which can be much smaller than $\mathcal Y$.

### 2.4 Dueling kernel vs base kernel `[DERIVED]`

For $T$ pairs, $\mathbb K_T=DK_{2T}D^\top$ with $D\in\mathbb R^{T\times2T}$ the difference matrix, $\|D^\top D\|_{\rm op}\le2$. Then

```latex
\log\det(I+\lambda^{-1}DKD^\top)=\log\det(I+\lambda^{-1}K^{1/2}D^\top DK^{1/2})\le\log\det(I+2\lambda^{-1}K_{2T})\le2\log\det(I+\lambda^{-1}K_{2T}),
```

using $(1+2a)\le(1+a)^2$. Hence $\Gamma^{\rm duel}_\lambda(T)\le2\gamma_\lambda(2T)$. The dueling kernel of a sum is the sum of the dueling kernels, so

```latex
\Gamma^{{\rm duel},K_h}_\lambda(T)\le2\gamma^y_\lambda(2T)+2\gamma^a_\lambda(2T).
```

This does not need Pásztor et al.'s Proposition 4, which `[SRC]` assumes zero-mean eigenfunctions to get norm equality. In general only $\|f(\cdot)-f(\cdot')\|_{\mathbb k}\le\|f\|_k$ holds, which is the direction we need.

### 2.5 Does "independent of d" survive?

**Known h, through $\log|\mathcal X|$: not automatically.** Kayal's multiplier is `[SRC]` $\beta_{(r)}=L(B+\sqrt{(\kappa_r/\lambda)\log(2R|\mathcal X|/\delta)})$ and the paper gives no discretization argument. A net of a $d$-dimensional $\mathcal X$ has $\log|\mathcal X|\asymp d\log(1/\eta)$, so $N_D\propto\beta^2\Gamma/\varepsilon^2$ grows linearly in $d$.

Repair `[SKETCH]`: $U(x)$ depends on $x$ only through $u(x)=(h(x),x_A)\in\mathbb R^{m+d_a}$, where $x_A$ are the coordinates $k_a$ acts on. Net the image $\{u(x)\}$ instead: $\log|{\rm net}|\asymp(m+d_a)\log(1/\eta)$. This needs three things the proposal does not state:

1. $k_a$ is defined on a **known** low-dimensional coordinate set. If the active coordinates of $a$ are unknown, $k_a$ lives on $\mathbb R^d$ and $\gamma^a$ itself depends on $d$ (e.g. $\log^{d+1}T$ for SE).
2. $F$ and the estimate $\hat F$ are Lipschitz in $u$, which needs a norm-bounded estimator (Kayal's is unconstrained).
3. The elimination set is defined on net points.

Alternative: Pásztor et al.'s bound `[SRC]` is uniform in $x$ with no $|\mathcal X|$, at the price of $\sqrt{\gamma}$ in $\beta$.

**Learned h.** With $\hat h$ in the kernel inputs, write $U=[g\circ\hat h+a]+e$, $e(x)=g(h(x))-g(\hat h(x))$, $|e|\le L\|\hat h(x)-h(x)\|$. The bracket is in $\mathcal H_{K_{\hat h}}$ with the same norm bound (needs $\hat h(\mathcal X)\subseteq\mathcal Y$ and $g$ Lipschitz there). So learning $h$ is exactly a sup-norm misspecification of size $\varepsilon_h=L\sup\|\hat h-h\|$; there is no separate errors-in-variables effect, because training and prediction both use features at $\hat h(x)$. By Sec. 4, the provable floor is $\varepsilon_h$ times an amplification factor $\Lambda\le c\sqrt{\gamma^y+\gamma^a}$. This raises $N_S$ by $\Lambda^2$, not the human effort. $d$ enters $N_S$ through $\gamma^x$ only.

**Verdict T1: TRUE WITH CORRECTION.** The algebra is right. The consequence should read: human effort is free of $d$ provided $k_a$ acts on known coordinates and the union bound is taken over a net of the $(m+d_a)$-dimensional embedding, or a uniform (Pásztor-type) bound is used.

**Consequence the project has not faced.** T1 says a learner with the simulator and **design comparisons only** already gets $N_D=\tilde O((\gamma^y+\gamma^a)/\varepsilon^2)$. See Sec. 5.5.

## 3. T2 — Kayal et al. Theorem 4.7 and the adaptive alternatives

### 3.1 Exact hypothesis `[SRC]`

Theorem 4.7 (label `the:conf`): "Assume the observation points $\{(x_i,x_i')\}_{i=1}^t$ are independent of the observation values $\{y_i\}_{i=1}^t$. For a fixed $(x,x')$ ... with probability at least $1-\delta$, $|\mu(h_t(x,x'))-\mu(h(x,x'))|\le\beta(\delta)\sigma_t(x,x')$, $\beta(\delta)=L(B+\tfrac12\sqrt{(2\kappa/\lambda)\log(2/\delta)})$."

Pointwise in the pair, fixed $t$, any $\lambda>0$, unconstrained regularized MLE (Eq. (7)), $\kappa$ defined from the **true** $f$ only (Eq. (2)). The text after the theorem states that MaxMinLCB and POP-BO select points from label-dependent statistics. Confirmed.

### 3.2 Rates `[SRC]`

| Paper | Statement read | Rate |
| --- | --- | --- |
| Kayal Thm 4.1, Cor. 4.4 | $R(T)\le2CR\beta_{(R)}\sqrt{\Gamma_{4\lambda}(T)}(T^{1/2}+1)$; simple regret $2\beta_{(R)}C\sqrt{R\Gamma/T}$ | $\sqrt{\Gamma T}$, $\kappa$ in burn-in only |
| Pásztor Thm 2 / Cor. 5 / Thm 6 | $\beta_t=4LB+2L\sqrt{(2\kappa/\lambda)(\gamma_t+\log1/\delta)}$, anytime, uniform; $R^D(T)\le C_3\beta^D_T\sqrt{T\gamma^D_T}$, $C_3=(8+2\kappa)/\sqrt{\log(1+4(\lambda\kappa)^{-1})}$ | $\gamma\sqrt T$, global $\kappa$ |
| Xu Thm 5.2, 5.4, 5.5 | $R_T=O(\sqrt{\beta_T\gamma^{ff'}_TT})$, $\beta_T=O(\sqrt{T\log(T\mathcal N/\delta)})$; linear kernel $O(T^{3/4}(\log T)^{3/4})$ | $T^{3/4}$ cumulative, $T^{-1/4}$ simple |
| Ben Yahmed App. C.2.1 | $\mathcal R_T=O(\gamma_T\sqrt{T/\dot\sigma^\star}+\kappa\gamma_T^3)$ | $\gamma\sqrt T$, $\kappa$ lower-order |

Correction to T2: the dichotomy "Pásztor-type or Xu-type" is incomplete. GINOP is fully sequential with $\kappa$ confined to the term $\kappa\gamma_T^3$. So "global κ" is not forced on a sequential method; the extra $\sqrt\gamma$ is.

### 3.3 The alleged proof error: real, and the theorem as stated is false `[DERIVED]` `[NUM]`

**Gap A (the one the notes allege): noise-dependent coefficients.** App. C `[SRC]` bounds the stochastic term $L|\phi^\top(z)G_t(\theta^\star,\theta_t)^{-1}\sum_i\varepsilon_i\phi(z_i)|$ by saying "the sub-Gaussian parameter is determined by the norm of the coefficients applied to the independent noise terms". The coefficient vector $\phi^\top(z)G_t(\theta^\star,\theta_t)^{-1}\Phi_t^\top$ contains $\theta_t$, a function of $\varepsilon_{1:t}$. A fixed design does not make it deterministic. This is a real gap, not a misreading.

Supporting evidence `[SRC]`: Li–Lu–Zhou 2017, Theorem 1, proves the same type of statement for the finite-dimensional GLM MLE on independent samples and needs $\lambda_{\min}(V_n)\ge\frac{512M_\mu^2\sigma^2}{\kappa^4}(d^2+\log\frac1\delta)$; their SupCB-GLM (Theorem 3) needs $T_0=\Omega(\frac{\sigma^2}{\kappa^4}\max\{d^3,\ldots\})$. That condition exists to control exactly this dependence. Kayal's theorem has no analogue.

**Gap B (not in the notes): $G_t\succeq\kappa^{-1}V_t$ is unjustified.** Eq. (41) is taken from Pásztor's Lemma 12, which `[SRC]` is stated "for norm $B$-bounded $\theta_1,\theta_2$" with $\kappa=\sup_{a\le B}1/\dot s(a)$, and Pásztor's appendix works with a projected estimator $\theta^P_t$. Kayal applies it to the unconstrained $\theta_t$ with $\kappa$ defined from the true $f$. The mean-value coefficient $\alpha(z_i;\theta^\star,\theta_t)$ is small whenever $h_t(z_i)$ is large, whatever $h(z_i)$ is. The same hole invalidates $\kappa_r=6$ for $r\ge2$: Eq. (28) bounds $1/\dot\mu$ at the true $h$ on $\mathcal M_r$, not along the segment to $h_t$.

**Counterexample to the statement.** Linear kernel on the unit ball of $\mathbb R^m$, $f\equiv0$ (so any $B>0$ is valid, $\kappa=4$, $L=\tfrac14$). Design: pairs $z_j=(e_j/2,-e_j/2)$, $j=1..m$, each queried once (fixed design). Dueling features are $e_j$. Test pair with feature $c\mathbf 1$, $c\sqrt m=r$. The loss separates by coordinate: $\theta_j=s_jM(\lambda)$, $s_j=\pm1$ fair, where $\mu(-M)=\lambda M$. So $h_t(z)=cM\sum_js_j\approx rM\,\mathcal N(0,1)$, while

```latex
\beta\sigma_t(z)=\tfrac14\Big(B+\tfrac12\sqrt{\tfrac{8}{\lambda}\log\tfrac2\delta}\Big)\,r\sqrt{\tfrac{4\lambda}{1+4\lambda}}\ \approx\ r\sqrt{\tfrac12\log\tfrac2\delta}\quad(\lambda\to0).
```

The bound does not shrink with $\lambda$ but $M(\lambda)\approx\log(1/\lambda)$ grows. The linearized estimator has $M=2$ and satisfies the bound exactly at the Hoeffding level; the true MLE can violate it once $M(\lambda)>2$, i.e. roughly $\lambda\lesssim0.06$ (clear violations from $\lambda=0.01$ down).

Simulation, $m=400$, 200k replications, $B=0.1$ (`kayal_cex.py`):

| λ | M(λ) | r | δ | βσ_t(z) | P(violation) |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.40 | 0.2 | 0.1 | 0.114 | 0.000 |
| 0.1 | 1.63 | 0.2 | 0.1 | 0.210 | 0.006 |
| 0.03 | 2.51 | 0.1 | 0.01 | 0.155 | 0.0104 (borderline, about 2 standard errors above δ) |
| 0.01 | 3.36 | 0.2 | 0.1 | 0.241 | 0.122 (> δ) |
| 0.01 | 3.36 | 0.1 | 0.01 | 0.160 | 0.052 (> δ) |
| 0.001 | 5.25 | 0.2 | 0.01 | 0.325 | 0.145 (> δ) |
| 0.0001 | 7.23 | 0.1 | 0.01 | 0.163 | 0.343 (> δ) |

So Theorem 4.7, as printed ("any λ", unconstrained MLE, κ from the true f), fails. The counterexample does not hit Theorem 4.1 directly: it violates the burn-in condition (27), since $\sigma$ at the sampled pairs is large. It shows the confidence theorem cannot be cited as a black box.

**What a repaired statement would look like `[SKETCH]`.** Use a norm-constrained (or Pásztor-projected) estimator, so $D=\max_i|h_t(z_i)-h(z_i)|\le4B$. Self-concordance ($|\ddot\mu|\le\dot\mu$) gives $\dot\mu(a+t)\ge\dot\mu(a)e^{-|t|}$, hence

```latex
\alpha(z_i;\theta^\star,\theta_t)\ \ge\ \dot\mu(h(z_i))\,\frac{1-e^{-|\Delta_i|}}{|\Delta_i|}\ \ge\ \frac{\dot\mu(h(z_i))}{1+|\Delta_i|},\qquad G_t\succeq\frac{1}{1+D}H_t,\quad H_t=\lambda I+\sum_i\dot\mu(h(z_i))\phi_i\phi_i^\top .
```

This repairs Gap B with $\kappa_r\to6(1+4B)$ for $r\ge2$ (polynomial in $B$). For Gap A, split $G_t^{-1}=H_t^{-1}-H_t^{-1}(G_t-H_t)G_t^{-1}$. The first-order term $\phi^\top H_t^{-1}\sum\varepsilon_i\phi_i$ has deterministic coefficients and variance at most $\|\phi\|^2_{H_t^{-1}}\le\sigma_t^2(z)/\lambda$. The remainder is bounded by $\max_i|\phi^\top H_t^{-1}\phi_i|\cdot\|\theta_t-\theta^\star\|^2_{H_t}\lesssim\frac{\sigma_t(z)\sigma_{\max}}{\lambda}(1+D)^2(\gamma+\log\frac1\delta)$. It is lower-order when $\sigma_{\max}\lesssim\sqrt{\lambda}/((1+D)^2\gamma)$, i.e. with max-variance sampling

```latex
N_r\ \gtrsim\ \kappa_r\,(1+4B)^4\,\gamma(N_r)^3 .
```

This is the kernel analogue of Li–Lu–Zhou's $d^3$. For Matérn it needs $\gamma^3=o(N)$, i.e. $\nu>d$; Kayal's stated result needs only $\gamma=o(N)$. I have not proved this sketch. Whether the unrepaired rate holds for all $\nu>\tfrac12$ is **UNRESOLVED**.

### 3.4 Regret units and conversion `[SRC]` `[DERIVED]`

Kayal's regret (Eq. (1)) and simple regret are preference-probability gaps: $\mathbb P(x^\star\succ\hat x)-\tfrac12\le\epsilon_p$. Confirmed. With $\Delta=f(x^\star)-f(\hat x)\ge0$, $\mu(\Delta)-\tfrac12=\tfrac12\tanh(\Delta/2)$, so

```latex
\Delta=\log\frac{1+2\epsilon_p}{1-2\epsilon_p},\qquad 4\epsilon_p\le\Delta\le\kappa\,\epsilon_p,\qquad \Delta\le(4\log3)\,\epsilon_p\approx4.39\,\epsilon_p\ \text{ if }\epsilon_p\le\tfrac14 .
```

The $[\tfrac14,\tfrac34]$ regime holds for surviving arms after round 1. The notes' constant $16/3$ is valid but not sharp.

### 3.5 Finite X and burn-in `[SRC]` `[DERIVED]`

Finite $\mathcal X$: confirmed ($\log(2R|\mathcal X|/\delta)$ in Theorem 4.1; the union bound in Lemma B.1 is over pairs, so $|\mathcal X|^2$ is the right count).

Burn-in: the paper says only "for some constant $T_0>0$, independent of $T$ (specified in Appendix B)", and defines $T_0$ implicitly by Eq. (27). It does **not** state $\kappa^4\Gamma^2$. Solving (27) with $8/\log(1+4/(\lambda\kappa))\approx2\lambda\kappa$ and $L=\tfrac14$:

```latex
\sqrt{T_0}\ \gtrsim\ 8\,\kappa^2\,\Gamma_{\lambda\kappa}(\sqrt{T_0})\,\log\tfrac{2R|\mathcal X|}{\delta}\quad\Rightarrow\quad T_0\approx64\,\kappa^4\,\Gamma^2\log^2\tfrac{2R|\mathcal X|}{\delta}.
```

So "$\kappa^4\Gamma^2$" is our derivation, correct up to the $\log^2$ factor, and must be presented as ours. With $\kappa\ge4$ this is at least $1.6\times10^4\,\Gamma^2\log^2(\cdot)$; the planned budgets of 100–200 comparisons are below it for every $B$.

**Verdict T2: TRUE WITH CORRECTION.**

## 4. T3 — offset error in a frozen-g analysis

### 4.1 Logistic analogue of Bogunovic–Krause Lemma 2 `[DERIVED]`

Design duel $i$ at $z_i$: $y_i\sim{\rm Bern}(\mu(o_i^\star+\theta^{\star\top}\phi_i))$. Plug-in offsets $\hat o_i=o_i^\star+w_i$. Estimator $\hat\theta=\arg\min\sum_i\ell(y_i,\hat o_i+\theta^\top\phi_i)+\frac\lambda2\|\theta\|^2$. With $g_t(\theta)=\sum_i\mu(\hat o_i+\theta^\top\phi_i)\phi_i+\lambda\theta$ and $\varepsilon_i=y_i-\mu(o^\star_i+\theta^{\star\top}\phi_i)$:

```latex
G_t(\hat\theta-\theta^\star)=g_t(\hat\theta)-g_t(\theta^\star)=\sum_i\varepsilon_i\phi_i+\sum_ib_i\phi_i-\lambda\theta^\star,\qquad b_i=\mu(o_i^\star+\theta^{\star\top}\phi_i)-\mu(\hat o_i+\theta^{\star\top}\phi_i)=-\tilde\alpha_iw_i,
```

with $\tilde\alpha_i\in(0,\tfrac14]$ a mean-value coefficient. The new term, by Cauchy–Schwarz and $G_t\succeq\kappa^{-1}V_t$:

```latex
|\phi(z)^\top G_t^{-1}\Phi_t^\top b|\le\kappa\,\|\phi(z)\|_{V_t^{-1}}\sqrt{b^\top K_t(K_t+\lambda\kappa I)^{-1}b}\le\sqrt{\tfrac\kappa\lambda}\,\|b\|_2\,\sigma_t(z)\le\tfrac14\sqrt{\tfrac\kappa\lambda}\,\|w\|_2\,\sigma_t(z).
```

This matches the claim. A sharper version: with $A={\rm diag}(\alpha_i)$ the curvature weights in $G_t$ and $\tilde\alpha_i\le\rho\alpha_i$,

```latex
\|\Phi_t^\top\tilde Aw\|^2_{G_t^{-1}}\le\sum_i\frac{\tilde\alpha_i^2}{\alpha_i}w_i^2\le\frac\rho4\|w\|_2^2,\qquad |{\rm bias}|\le\frac{\sqrt\rho}{2\sqrt\lambda}\,\|w\|_2\,\sigma_t(z),
```

so the $\sqrt\kappa$ is removable (by self-concordance $\rho\le e^{|w_i|+|\Delta_i|}$). The bound inherits Gaps A and B of Sec. 3.3.

With max-variance sampling, $\|w\|_2\le\epsilon_{\rm off}\sqrt N$ and $\sigma\le C\sqrt{\gamma^a/N}$ give the floor $\propto\epsilon_{\rm off}\sqrt{\gamma^a}$, hence $N_O\sim\gamma^y\gamma^a/\varepsilon^2$ in that analysis. Arithmetic confirmed.

### 4.2 Is the amplification real?

To first order the bias at $z$ is linear in $w$: $\sum_i\omega_i(z)w_i$, $\omega(z)=A\Phi_tH_t^{-1}\phi(z)$. The exact worst case over $|w_i|\le\epsilon_{\rm off}$ is $\epsilon_{\rm off}\Lambda(z)$ with $\Lambda(z)=\|\omega(z)\|_1$, the Lebesgue function of the smoother. Cauchy–Schwarz replaces $\|\omega\|_1$ by $\sqrt N\|\omega\|_2$, which produces $\sqrt\gamma$.

`[NUM]` Regression analogue, max-variance designs, $\Lambda=\max_z\|(K+\tau I)^{-1}k(z)\|_1$ against the C–S factor $\max_z\sqrt N\sigma_N(z)/\sqrt\tau$ (`expA_lebesgue.py`):

| Setting | N | √γ_N | Λ (exact) | C–S factor |
| --- | --- | --- | --- | --- |
| 1-D Matérn-5/2, ℓ=0.05, τ=1 | 100 / 1600 | 4.10 / 7.16 | 1.01 / 1.21 | 4.32 / 5.80 |
| 1-D SE, ℓ=0.05, τ=1 | 100 / 1600 | 3.89 / 6.35 | 1.16 / 1.48 | 3.91 / 4.67 |
| 2-D Matérn-5/2, ℓ=0.1, τ=1 | 100 / 1600 | 5.43 / 12.33 | 0.99 / 1.44 | 7.50 / 12.35 |
| 1-D Matérn-5/2 dueling pairs, τ=1 | 100 / 1600 | 4.70 / 7.74 | 2.40 / 2.11 | 4.78 / 5.83 |
| Random unit features, d=40, k=2000 | 160 / 640 | 10.9 / 12.2 | 5.62 / 5.28 | 6.88 / 6.44 |
| Random unit features, d=160, k=2000 | 640 / 2560 | 21.7 / 24.2 | 11.5 / 10.4 | 14.2 / 12.9 |

For Matérn and SE the exact factor stays at or below 2.4 while $\sqrt\gamma$ grows to 12. For random (Johnson–Lindenstrauss-type) features it grows like $0.9\sqrt d$.

Conclusions:

- For the plug-in algorithm with standard stationary kernels, the $\sqrt{\gamma^a}$ factor is an **artifact of the Cauchy–Schwarz step** in these experiments. I have no proof for Matérn/SE on a cube. Maran–Szepesvári 2026 (arXiv 2605.05967, `[SRC]` abstract and Sec. on the Lebesgue constant, skim) prove logarithmic or polylogarithmic amplification for Fourier-diagonal product kernels and state that ordinary Matérn/SE kernels restricted to a compact domain do not satisfy their assumption "merely by stationarity". They also state the $\sqrt{\gamma_n}$ factor "cannot be improved in full generality".
- For worst-case feature geometries it is real: the random-feature rows above, and Lattimore et al.'s lower-bound proposition and corollary (source labels `prop:badmx`, `cor:badmx`; rendered numbers not checked) `[SRC]`, which are existence statements ("there exists a feature matrix $\Phi$"). Their own text says "Not all feature matrices have a high query complexity."
- **The Lattimore lower bound does not make the amplification unavoidable here**, for three independent reasons: (i) it is for an adversarially chosen feature matrix, not a fixed Matérn/SE kernel; (ii) it is for unstructured misspecification, while $w=\delta g\circ h$ is a function in a known RKHS composed with a known map; (iii) the problem itself is well-specified under the joint model of T4, so the misspecification exists only because the algorithm chose to freeze $\hat g$.
- Under joint estimation the $g$-error is not amplified at all (Sec. 5.2).

**Verdict T3: TRUE WITH CORRECTION.** The inequality and the resulting product bound are a correct analysis of the frozen-offset algorithm. The product $\gamma^y\gamma^a$ is a property of that analysis, not of the problem, and for common kernels probably not even of that algorithm.

## 5. T4 — the joint augmented model

### 5.1 The construction is valid `[DERIVED]`

$K((y,x,s),(y',x',s'))=k_y(y,y')+ss'k_a(x,x')$ is PSD (sum of a PSD kernel and a product of PSD kernels). $F(y,x,s)=g(y)+s\,a(x)=\langle(g,a),(\psi_y(y),s\psi_a(x))\rangle$, $\|F\|_K^2\le B_g^2+B_a^2$. Outcome duels are $F(y,\cdot,0)-F(y',\cdot,0)$; design duels are $F(h(x),x,1)-F(h(x'),x',1)=U(x)-U(x')$. Every comparison is a BTL duel of one function in one RKHS.

### 5.2 Information gain and no g-amplification `[DERIVED]`

For a mixed batch the dueling kernel matrix is $\mathbb K^y+\mathbb K^a$, where $\mathbb K^a$ has zero rows for outcome duels. By Sec. 2.3:

```latex
\tfrac12\log\det(I+\tau^{-1}(\mathbb K^y+\mathbb K^a))\le\Gamma^{y}_\tau(N_O+N_D)+\Gamma^a_\tau(N_D).
```

Stronger, and the point of the conjecture: take a two-stage variance-only design. Stage 1: $N_O$ outcome duels, max-variance over $\{(h(x),h(x')):x,x'\in\mathcal M\}$; let $\epsilon_y^2$ be the largest posterior variance of a $g$-duel on that set afterwards, $\epsilon_y^2\le c_\tau\Gamma^y_\tau(N_O)/N_O$, $c_\tau=8/\log(1+4/\tau)$. Stage 2: $N_D$ design duels, max joint posterior variance. The stage-2 prior kernel is $\mathbb K^{y,{\rm post}}+\mathbb K^a$, and $\log\det(I+A)\le{\rm tr}A$ gives

```latex
\sigma^2_{\rm joint}(z)\le\frac1{N_D}\sum_{n\le N_D}\sigma^2_{n-1}(z_n)\le c_\tau\Big[\frac{\Gamma^a_\tau(N_D)}{N_D}+\frac{\epsilon_y^2}{2\tau}\Big]\le c_\tau\frac{\Gamma^a_\tau(N_D)}{N_D}+\frac{c_\tau^2}{2\tau}\frac{\Gamma^y_\tau(N_O)}{N_O}\qquad\forall z\in\mathcal M^2 .
```

The two complexities add in the variance. With a valid fixed-design bound $|F(z)-\hat F(z)|\le\beta\sigma_{\rm joint}(z)$, $\beta\approx\sqrt{B_g^2+B_a^2}+\sqrt{(\kappa/\lambda)\log(|{\rm pairs}|/\delta)}$, this gives $N_D\sim\beta^2\gamma^a/\varepsilon^2$ and $N_O\sim\beta^2\gamma^y/\varepsilon^2$. No $\sqrt{\gamma^a}$ multiplies the $g$-error, because the $g$-error is posterior uncertainty inside a well-specified model, not misspecification.

`[NUM]` Linear-Gaussian surrogate, $m=1$, $d_a=1$, Matérn-5/2, 160 arms with unrelated $h(x)$ and $x_A$, $\tau=1$ (`expB_joint.py`):

| N_O | N_D | max joint var | ε_y² | Γ^a/N_D | plug-in Λ | plug-in C–S |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 200 | 0.259 | — | 0.144 | 2.71 | 6.23 |
| 200 | 200 | 0.195 | 0.131 | 0.147 | 2.53 | 5.73 |
| 800 | 200 | 0.156 | 0.042 | 0.148 | 2.48 | 5.41 |
| 0 | 800 | 0.078 | — | 0.059 | 2.82 | 7.42 |
| 800 | 800 | 0.059 | 0.042 | 0.060 | 2.61 | 6.65 |
| 3200 | 800 | 0.048 | 0.014 | 0.061 | 2.44 | 6.13 |

The joint variance tracks $\Gamma^a/N_D+\epsilon_y^2$ with no extra factor. Note the first row of each block: **design duels alone** reach a variance only about 1.3 times larger.

### 5.3 Flaws found

1. **The h-error is amplified in every bound I can prove.** With $\hat h$, the working arm location is $\hat u=(\hat h(x),x,1)$ and $F(u)=F(\hat u)+e(x)$, $|e|\le L\|\hat h(x)-h(x)\|$. This is exactly a logit misspecification on design duels (none on outcome duels). Sec. 4.1 applies with $\|w\|_2\le2L\epsilon_h\sqrt{N_D}$:

```latex
{\rm floor}\ \lesssim\ L\,\epsilon_h\,\sqrt{\tfrac{\rho}{\lambda}}\ \sqrt{c_\tau\big(\Gamma^a_\tau(N_D)+N_D\epsilon_y^2/2\tau\big)}\ \asymp\ L\,\epsilon_h\,\sqrt{\gamma^a}\quad\text{(balanced budgets)} .
```

   The conjecture's "bounded by $L\|\hat h-h\|$" gives the size of the misspecification, not its effect. Here the error is unstructured from the joint model's viewpoint ($h-\hat h$ is a rough function of all $d$ coordinates), so the Lattimore-type caveat applies in principle; the true factor is the Lebesgue constant of the joint smoother (2.1–2.8 in the dueling experiments). Only $N_S$ pays: $N_S\sim L^2m\beta_h^2\gamma^x\Lambda^2/\varepsilon^2$.
2. **Elimination over $\{(\hat h(x),x,1)\}$ works only with inflated widths.** $x^\star$ survives if the elimination threshold includes both the direct term $2L\epsilon_h$ and the amplified bias. The band must hold at all queried design pairs and all candidates, and $\hat h(\mathcal X)$ must stay in a region where $g\in\mathcal H_{k_y}$ and is $L$-Lipschitz. $\hat h$ may be refit between rounds (the model is then refit at the new features); it must not depend on the current round's comparison labels. It does not, since simulation noise is independent of labels.
3. **The κ-free leading constant does not transfer.** Kayal's $\kappa_r=6$ needs every queried pair in rounds $r\ge2$ to be a near-tie. Outcome duels on $h(\mathcal M_r)^2$ are near-ties in $U$, not in $g$: $|g(y)-g(y')|$ can be $2\|a\|_\infty$. The joint estimator's $\kappa_r$ is of order $e^{2\|a\|_\infty}$ unless outcome duels are restricted to $\hat g$-near-ties and chained, which costs a factor polynomial in $\|a\|_\infty$ `[SKETCH]`.
4. **It rests on a fixed-design confidence theorem that is currently unproven** (Sec. 3.3), and on finite pair sets (Sec. 2.5).
5. **Mixed action sets are outside Kayal's algorithm.** MR-LPF samples max-variance pairs inside $\mathcal M_r^2$. Outcome duels are not candidate arms. The two-stage design of Sec. 5.2 handles this; a cost-weighted greedy mix has no bound that I can see.

### 5.4 Does T4 reduce to T1?

For the order of total human effort, yes. T1 with design duels only gives $N_D\sim(\gamma^y+\gamma^a)/\varepsilon^2$. T4 gives $N_O\sim\gamma^y/\varepsilon^2$, $N_D\sim\gamma^a/\varepsilon^2$. Same sum. T4's only new content is that the $\gamma^y$ share can be moved from design duels to outcome duels without a penalty factor.

### 5.5 Are outcome comparisons theoretically necessary?

**No, not for the order of $N_O+N_D$.** Under the proposal's own model, a design-comparison-only learner using the kernel $k_y(\hat h(x),\hat h(x'))+k_a(x,x')$ has the same $d$-free human effort. Differences of $U$ are identified from design duels alone; separating $g$ from $a$ is not needed to optimize $U$. The proposal's identifiability proposition P1 is true but does not motivate the three-action algorithm.

Rigorous or near-rigorous senses in which outcome comparisons still help:

1. **Cost.** If $c_O<c_D$, total cost drops from $c_D(\gamma^y+\gamma^a)$ to $c_O\gamma^y+c_D\gamma^a$ (upper bounds, order level).
2. **Number of design comparisons, with a lower bound.** If $h(\mathcal X)$ has non-empty interior in $\mathcal Y$, any design-only learner needs $N_D=\Omega(\varepsilon^{-(2+m/\nu_y)})$ (Sec. 7 applied to $g$ on $h(\mathcal X)$, $a=0$). With outcome duels $N_D=\tilde O(\varepsilon^{-(2+d_a/\nu_a)})$, given a valid joint upper bound. This is a true separation in $N_D$ when $m/\nu_y>d_a/\nu_a$, and trivially when $a=0$ ($N_D=0$). It is not a separation in $N_O+N_D$.
3. **Curvature burn-in** `[SKETCH]`. Design duels in round 1 range over $|U(x)-U(x')|\le2(\|g\|_\infty+\|a\|_\infty)$, so $T_0\propto\kappa_U^4$. Outcome duels plus simulations can first discard arms whose $g$-gap exceeds $2\|a\|_\infty$, after which design duels see $\kappa\approx e^{4\|a\|_\infty}$. This compares upper bounds only.

**Missing baseline.** The experiment plan has no "design-only PBO with the simulator-informed kernel" baseline. By T1 it should also be flat in $d$ in E1. A reviewer will ask for it; the headline claim should be made against it, on cost or on $N_D$, not on $N_O+N_D$.

**Verdict T4: TRUE WITH CORRECTION.**

## 6. T5 — literature claims

- **BOPE** `[SRC]`: probit likelihood $\Phi((g(y_1)-g(y_2))/(\sqrt2\lambda))$. Theorem 1: if $\lambda=0$ and posterior mean/covariance are continuous, $\arg\max_{\mathcal Y}{\rm EUBO}\subseteq\arg\max_{\mathbb R^k}V$ and is non-empty. Theorem 2: $V_\lambda(y_1^\star,y_2^\star)\ge\max V_0-\lambda C$, $C=e^{-1/2}/\sqrt2$. Both one-step. A text search of paper and supplement finds "regret", "convergence", "consistent" only in experiment prose. Confirmed.
- **Astudillo–Frazier 2020** `[SRC]`: parametric family $\{U(\cdot;\theta)\}$ (nonparametric is mentioned as possible, not used). Propositions 1–2 (gradient estimator; closed form for linear $U$) and their appendix versions are computational. **Correction:** the appendix section "Exploration and exploitation trade-off" has one more proposition: for convex non-decreasing $U(\cdot;\theta)$, $\mu_n(x)\ge\mu_n(x')$ and $K_n(x)\succeq K_n(x')$ imply EI-UU$(x)\ge$ EI-UU$(x')$. Structural, not computational; still no regret or convergence result.
- **Kayal Matérn** `[SRC]`: arXiv v1 (the only arXiv version) has $\tilde O(\log(1/\delta)/\epsilon^{2+d/\nu})$ in Corollary 4.5, in Remark 4.6 ($\Omega(\epsilon^{-(2+d/\nu)})$), and in App. B.3. No other Matérn sample-complexity expression occurs in the source. The discrepancy is unconfirmed. I did not open the PMLR or OpenReview PDFs.
- **Ben Yahmed et al.** `[SRC]`: no lower bound of their own. They cite $\Omega(d\sqrt T)$ for linear dueling bandits (Li et al. 2024) and a lower bound on the global eluder dimension (their reference "Local2025eluder", Theorem 2). I opened neither cited paper.

**Verdict T5: TRUE WITH CORRECTION** (the extra Astudillo–Frazier proposition).

## 7. T6 — lower bound with comparison feedback

### 7.1 Source statement `[SRC]`

Scarlett–Bogunovic–Cevher 2017, Theorem 1: for the Matérn kernel, average simple regret $\le\epsilon$ requires $T=\Omega\big(\frac{\sigma^2}{\epsilon^2}(\frac B\epsilon)^{d/\nu}\big)$, "provided that $\epsilon/B$ is sufficiently small". Gaussian noise. The paper states: "we assume that the dimension $d$ ... as well as the parameters $l$ and $\nu$ ... behave as $\Theta(1)$."

### 7.2 Comparison-feedback version `[DERIVED]`

Take their class: $M=\Theta((B/\epsilon)^{d/\nu})$ shifted copies $f_j$ of a bump with peak $2\epsilon$, values in $[-2\epsilon,2\epsilon]$, and $\sum_jf_j(x)^2=O(\epsilon^2)$ uniformly in $x$ (their lemma on the sum over shifts). A design duel at $z=(x,x')$ under $f_j$ is ${\rm Bern}(\mu(\Delta_j(z)))$, under $f_0\equiv0$ it is ${\rm Bern}(\tfrac12)$, and

```latex
{\rm KL}\big({\rm Bern}(\tfrac12)\,\|\,{\rm Bern}(\mu(\Delta))\big)=\log\cosh(\Delta/2)\le\frac{\Delta^2}{8},\qquad \sum_j\Delta_j(z)^2\le2\sum_j\big(f_j(x)^2+f_j(x')^2\big)=O(\epsilon^2).
```

So the total divergence summed over hypotheses is $O(T\epsilon^2)$, the same as for $2T$ scalar queries with noise variance $\sigma^2=4$. The rest of their argument (change of measure from $f_0$, counting visits to each region) uses the observation model only through this per-query divergence. Result:

```latex
N_D=\Omega\Big(\frac{1}{\epsilon^{2}}\Big(\frac{B}{\epsilon}\Big)^{d/\nu}\Big)\quad\text{for utility-gap simple regret }\epsilon,\ \text{constant success probability}.
```

The exponent is right. Because $\Delta\ge4\epsilon_p$, the same exponent holds for Kayal's probability-gap regret. The hard instances have $|f|\le2\epsilon$, so $\kappa\approx4$: curvature plays no role. The argument uses the Bernoulli KL directly, so Kayal's Gaussian-versus-Gumbel caveat (Remark 4.6) does not arise.

To get the separation T2b: take $g(y)=c\,y_1$ (a smooth function restricted to compact $\mathcal Y$, in the Matérn RKHS since that is a Sobolev space `[MEMORY]`) and $a=0$. Then $U=c\,h_1$ ranges over a ball of $\mathcal H_{k_x}$ on $\mathbb R^d$, and any simulator-free learner needs $\Omega(\epsilon^{-(2+d/\nu_x)})$ design comparisons.

### 7.3 Corrections

- **d-dependence of constants is not available from the source.** $d$, $l$, $\nu$ are $\Theta(1)$ there. The constant involves $c_1=\frac{2^d\pi^{d/2}\Gamma(\nu+d/2)(2\nu)^\nu}{\Gamma(\nu)l^{2\nu}}$ `[SRC]`, the width constant $\zeta$, the $d$-fold product of bump integrals, the lattice tail sum (which is a $d$-th power), and the threshold on $\epsilon/B$. The statement "comparisons grow with $d$" is a statement about the exponent $d/\nu$ at fixed $d$ as $\epsilon\to0$. For an explicit curve in $d$ at fixed $\epsilon$ (what experiment E1 plots) the constants must be recomputed; my rough estimate is that the bump count grows with $d$ at fixed $B$ and $l$, but I did not verify the tail-sum and threshold terms.
- **It is a minimax bound over the full $d$-dimensional ball.** It says nothing about a specific instance with inactive padded variables; a simulator-free method with ARD could adapt to those. E1's padding construction is not covered by the lower bound.
- **It does not apply to learners with the simulator**, including the design-only learner of T1.

### 7.4 Already in the literature?

Not found. Kayal et al. Remark 4.6 `[SRC]` gives only an informal comparison and says so. Ben Yahmed et al. has no lower bound. Three web searches returned scalar-feedback kernel lower bounds only (Scarlett et al. 2017; Cai–Scarlett; Ma–Scarlett 2026, arXiv 2610.11082, whose abstract mentions only "noisy feedback"). Absence from three searches is not proof of novelty; the argument is short and may be folklore.

**Verdict T6: TRUE WITH CORRECTION.**

## 8. Numerical experiments

Scripts (scratch, not in the repo): `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/scripts/kayal_cex.py`, `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/scripts/expA_lebesgue.py`, `/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/scripts/expB_joint.py`. Scratch is cleared on reboot; copy them into `code/` if they are to be kept.

Limits: `kayal_cex.py` uses the closed-form coordinate-wise MLE of an orthogonal design, one seed, 200k replications per cell. `expA` and `expB` are single-seed, regression (Gaussian) surrogates of the logistic model, with grid candidates. They show the size of the Lebesgue factor in these configurations; they prove nothing about other kernels, dimensions or designs.

## 9. What can actually be proved

**Route that avoids the Sec. 3.3 gaps, not yet written out** (Pásztor-type confidence sequence; I read its statement and the projected-estimator device, not its full proof):

> Joint kernel-logistic model on $K=k_y(\hat h,\hat h')+ss'k_a$, projected estimator, two-stage variance design (outcome duels on $\hat h(\mathcal M)^2$, then design duels), simulations until $L\beta_h\sigma^h\le\varepsilon/\Lambda$. Then, uniformly in $x$ and with no finite-$\mathcal X$ requirement,
> ```latex
> U(x^\star)-U(\hat x)\ \lesssim\ c_\kappa\,\beta_P\sqrt{\frac{\gamma^a_{N_D}}{N_D}+\frac{\gamma^y_{N_O}}{N_O}}\ +\ \Lambda\,L\,\beta_h\sqrt{\frac{m\,\gamma^x_{N_S}}{N_S}},\qquad\beta_P\asymp\sqrt{\kappa(\gamma^y+\gamma^a+\log\tfrac1\delta)},\quad\Lambda\le c_\kappa\sqrt{\gamma^a},
> ```
> with $c_\kappa$ polynomial in the global $\kappa$ (I did not track the power). Human effort $N_O+N_D=\tilde O({\rm poly}(\kappa)(\gamma^y+\gamma^a)^2/\varepsilon^2)$, free of $d$. This statement is a `[SKETCH]`: it combines Pásztor's Corollary 5 with Secs. 4.1 and 5.2 and has not been written out. The complexities add inside the square root; the extra $(\gamma^y+\gamma^a)$ is the price of an adaptive confidence sequence, not a product from offset amplification.

**Conditional on a repaired fixed-design bound** (Sec. 3.3 sketch; needs constrained estimator, finite net of the $(m+d_a)$-dimensional embedding, and burn-in $N_r\gtrsim\kappa_r\,{\rm poly}(B)\,\gamma^3$): the same statement with $\beta\asymp B+\sqrt{(\kappa_r/\lambda)(m+d_a)\log(1/\eta\delta)}$, i.e. $N_D\sim\gamma^a/\varepsilon^2$ and $N_O\sim\gamma^y/\varepsilon^2$.

**Separations.** T2a (vs BOPE) is unaffected. T2b as a true lower bound against simulator-free PBO follows from Sec. 7. A lower-bound separation in $N_D$ against design-only learners with the simulator follows from Sec. 5.5 item 2. No separation in $N_O+N_D$ against that learner exists at the level of rates.

## 10. Actions for the proof-writer

1. Do not cite Kayal Theorem 4.7 or the $\kappa_r=6$ step as black boxes. Either re-prove with a constrained estimator and an explicit extra burn-in, or build on the Pásztor confidence sequence.
2. Replace the frozen-offset crux (proposal step 4) by the joint model. The product bound $\gamma^y\gamma^a$ should not appear in the paper as a property of the problem.
3. State that $k_a$ acts on known coordinates, and take union bounds over a net of $(\hat h(x),x_A)$, or use a uniform bound.
4. Rewrite the motivation: outcome comparisons reduce cost and the number of design comparisons; they do not reduce the order of total human effort. Add the design-only composite-kernel baseline to E1/E2.
5. State all guarantees in utility units with the conversion of Sec. 3.4, and the burn-in as our derivation.
6. T2b: state the lower bound for the minimax class, fixed $d$, $\epsilon\to0$; do not attach it to the padded-variable experiment.
7. Verify before citing: Li–Zhao–Gu 2024; Maran–Szepesvári 2026 in full; kernel Lebesgue-constant results; Matérn RKHS = Sobolev on bounded domains; PMLR version of Kayal et al.
