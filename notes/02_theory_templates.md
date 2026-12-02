# 02 — Theory templates: proof ingredients for partially measurable PBO

Date: 2026-11-30. Written by the theory-reading agent against `research-proposal-partially-measurable-pbo.md`.

## 0. How to read this file

**Sources.** Unless stated otherwise, statements were transcribed from the arXiv LaTeX source (e-print) of each paper, and theorem/lemma/equation numbers were then checked against the rendered PDF (arXiv PDF, or PMLR PDF for Kayal et al.). Numbers are those of the rendered PDF named in each section header.

**Status tags.**

- `[FULL]` — relevant sections and proofs read line by line.
- `[SKIM]` — statements read, proofs skimmed or only partly read.
- `UNVERIFIED` — I could not confirm this from the source; what I tried is stated.
- `[OURS]` — my own derivation or inference. **Not in any paper.** Must be re-derived before it is relied on.

**Notation used for our setting.** $U(x)=g(h(x))+a(x)$; $z=(x,x')$; $o^\star(z)=g(h(x))-g(h(x'))$ (true offset); $\hat o(z)$ plug-in offset; $w(z)\ge|\hat o(z)-o^\star(z)|$ offset band; $\Delta_a(z)=a(x)-a(x')$; $\mathbb{k}_a$ the dueling kernel of $k_a$; $\gamma^x,\gamma^y,\gamma^a$ information gains.

**Reading coverage.**

| # | Paper | Coverage |
| --- | --- | --- |
| 1 | Kayal et al. 2025 (arXiv 2505.23673 v1; PMLR v267) | FULL: Secs. 2–4, App. B, App. C |
| 2 | Xu et al. 2024 POP-BO (arXiv 2402.05367) | FULL: Secs. 2, 3, 5, App. A–E, proofs of Thms 5.2/5.4/5.5. Not read: Sec. 4 computation, experiments |
| 3 | Xu et al. nested grey-box (arXiv 2306.05150) | FULL: Secs. 3–7. SKIM: Sec. 8 (constraints) |
| 4a | Sussex et al. MCBO (arXiv 2211.10257) | FULL: Sec. 5, App. Lemmas 1–6. SKIM: rest |
| 4b | Li & Scarlett cascaded (arXiv 2211.05430) | SKIM: setup, Lemmas 1–2, Theorem 1 statement only |
| 5 | Chowdhury & Gopalan 2017 (arXiv 1704.00445) | FULL: Theorems 1–3 statements, Lemma on sum of std devs. Proofs not re-read |
| 6a | Bogunovic & Krause 2021 (arXiv 2111.05008) | FULL: Secs. 2–3.3, App. B, C, D |
| 6b | Lattimore, Szepesvári, Weisz 2020 (arXiv 1911.07676) | SKIM: statements only |
| 6c | Pásztor, Kassraie, Krause 2024 (arXiv 2406.16745) | SKIM: Sec. 4–5 statements, App. lemma statements |
| 7a | Astudillo & Frazier 2020 (arXiv 1911.05934) | SKIM: setup, algorithm, all proposition statements |
| 7b | Lin et al. BOPE (arXiv 2203.11382) | FULL: Sec. 4.1, Theorems 1–2, SM lemmas for Thm 2. Thm 1 proof not read |
| 8 | Ben Yahmed, Abeille, Calauzènes 2026 (arXiv 2609.39351) | SKIM: Secs. 2, 4, 5, 6 statements, App. B, kernel corollaries |
| — | Lazzaro et al. 2026 (arXiv 2604.25025) | SKIM: main theorem and proof sketch only |

---

## 1. Kayal, Vakili, Toni, Shiu, Bernacchia — "Bayesian Optimization from Human Feedback: Near-Optimal Regret Bounds" `[FULL]`

ICML 2025, PMLR 267:29449–29468. arXiv 2505.23673 (only v1 exists). Numbering below is the PMLR PDF.

### 1.1 Setting and assumptions

- Action set $\mathcal X$, "continuous or (possibly very large) discrete". Query pair $(x_t,x'_t)$, observe $y_t=\mathbb 1\{x_t\succ x'_t\}$ with $\mathbb P(y=1\mid x,x')=\mu(f(x)-f(x'))$, $\mu$ the sigmoid (BTL).
- **Assumption 2.1.** $f\in\mathcal H_k$, $\|f\|_{\mathcal H_k}\le B$, $k(\cdot,\cdot)\le 1$.
- Curvature constant, Eq. (2):
```latex
\kappa = \sup_{x,x'\in\mathcal X}\frac{1}{\dot\mu\big(f(x)-f(x')\big)} .
```
  The paper notes $f\in[-5,5]$ gives $\kappa>22028$, and that $1/\dot\mu\approx 4$ for near-ties.
- **The theorem needs finite $\mathcal X$**: the confidence multiplier contains $\log(2R|\mathcal X|/\delta)$ (Theorem 4.1). No discretization argument for continuous $\mathcal X$ is given in the paper.

### 1.2 Dueling kernel

With $z=(x,x')$ and $h(z)=f(x)-f(x')$:
```latex
\mathbb{k}(z_1,z_2)=k(x_1,x_2)+k(x_1',x_2')-k(x_1,x_2')-k(x_1',x_2),
\qquad \|f\|_{\mathcal H_k}=\|h\|_{\mathcal H_{\mathbb k}} .
```
Attributed to Pásztor et al. 2024, Proposition 4. Remark 4.2: by that proposition the eigenvalues of $\mathbb k$ are exactly twice those of $k$, so $\Gamma$ has the same growth rate in $T$ for both kernels.

### 1.3 Estimator and uncertainty

Regularized logistic MLE in the dueling RKHS (Eq. (7)):
```latex
h_t=\arg\min_{h\in\mathcal H_{\mathbb k}}\ \sum_{i=1}^{t}\Big[-y_i\log\mu(h(z_i))-(1-y_i)\log\big(1-\mu(h(z_i))\big)\Big]+\frac{\lambda}{2}\|h\|^2_{\mathcal H_{\mathbb k}},
```
with representer form $h_t(\cdot)=\sum_i\theta_i\,\mathbb k(\cdot,z_i)$ (Eq. (8)). Uncertainty, Eq. (10) — note the regularizer is $\lambda\kappa$, not $\lambda$:
```latex
\sigma_t^2(z)=\mathbb k(z,z)-\mathbb k_t^\top(z)\,(\mathbb K_t+\lambda\kappa I)^{-1}\,\mathbb k_t(z).
```
Information gain, Eq. (13): $\Gamma_\lambda(T)=\max_{z_1..z_T}\tfrac12\log\det(I+\lambda^{-1}\mathbb K_T)$.

### 1.4 Confidence bound — Theorem 4.7 (Confidence Bounds)

> Assume the observation points $\{(x_i,x_i')\}_{i=1}^t$ are **independent of the observation values** $\{y_i\}_{i=1}^t$. For a **fixed** $(x,x')$ and any $\delta\in(0,1)$, with probability at least $1-\delta$,
```latex
\big|\mu(h_t(x,x'))-\mu(h(x,x'))\big|\le\beta(\delta)\,\sigma_t(x,x'),
\qquad
\beta(\delta)=L\Big(B+\tfrac12\sqrt{\tfrac{2\kappa}{\lambda}\log(2/\delta)}\Big),
\quad L=\sup_{x,x'}\dot\mu(h(x,x')).
```

Properties to keep in mind: pointwise in $z$ (not uniform); fixed $t$ (not anytime); no $\sqrt{\Gamma}$ in $\beta$; $\kappa$ enters as $\sqrt{\kappa/\lambda}$.

**Proof structure (App. C)** — this is the template the crux step modifies:

1. First-order condition: $g_t(\theta_t)=\sum_i y_i\phi(z_i)$ where $g_t(\theta)=\sum_i\phi(z_i)\mu(\theta^\top\phi(z_i))+\lambda\theta$ (Eqs. (38)–(39)).
2. Mean-value operator $G_t(\theta_1,\theta_2)=\lambda I+\sum_i\alpha(z_i;\theta_1,\theta_2)\phi(z_i)\phi(z_i)^\top$, with $g_t(\theta_2)-g_t(\theta_1)=G_t(\theta_1,\theta_2)(\theta_2-\theta_1)$ (Eq. (40)) and $G_t\succeq\kappa^{-1}V_t$, $V_t=S_t+\kappa\lambda I$ (Eq. (41)); both taken from Pásztor et al., Lemmas 11–12.
3. Decomposition with $\varepsilon_i=y_i-\mu(h(z_i))$:
```latex
|\mu(h_t(z))-\mu(h(z))|\le
\underbrace{L\Big|\phi^\top(z)G_t^{-1}\sum_i\varepsilon_i\phi(z_i)\Big|}_{\text{stochastic}}
+\underbrace{L\lambda\big|\phi^\top(z)G_t^{-1}\theta^\star\big|}_{\text{bias}} .
```
4. Stochastic term: $\varepsilon_i$ are $\tfrac12$-sub-Gaussian; coefficient norm $\le\tfrac12L\sqrt{\kappa/\lambda}\,\sigma_t(z)$ (Eq. (42)), using $\|\phi(z)\|_{V_t^{-1}}=\sigma_t(z)/\sqrt{\lambda\kappa}$ and $\|\Phi_tV_t^{-1}\Phi_t^\top\|_{\rm op}\le1$.
5. Bias term $\le LB\sigma_t(z)$ (Eq. (43)).

**Caveats found while reading (flag to the proof-writer):**

- `[OURS]` **Apparent gap in step 4.** The coefficient vector $\phi^\top(z)G_t(\theta^\star,\theta_t)^{-1}\Phi_t^\top$ depends on $\theta_t$, hence on the noise $\varepsilon_{1:t}$. The proof treats it as a fixed vector applied to independent noise. Independence of the *design* from the labels does not make $G_t(\theta^\star,\theta_t)$ independent of the labels. I found no erratum; I did not find the point addressed in the paper. Treat Theorem 4.7 as a published result we cite, but if we re-prove it with an offset we inherit this step and should either fix it (e.g. a two-step argument through $V_t$) or state the dependence on their theorem explicitly.
- Lemma B.1 as printed says $\mathbb P(\mathcal E)\le1-\delta$ and defines $\mathcal E=\bigcup_r\mathcal E_r$; clearly meant $\ge$ and $\bigcap$.
- The union bound is over all pairs in $\mathcal M_r$ and rounds, but the printed multiplier uses $\log(2R|\mathcal X|/\delta)$ rather than $|\mathcal X|^2$. Constant-level only.
- $R$ is stated as $\le\lceil\log_2\log_2T\rceil+1$ in Theorem 4.1 and $\lceil\log\log_2T\rceil+1$ in App. B.

### 1.5 Why MR-LPF is multi-round

Algorithm 1: horizon split into rounds, $N_1=\lceil\sqrt T\rceil$, $N_r=\lceil\sqrt{N_{r-1}T}\rceil$. Inside round $r$, the $n$-th pair maximizes variance over the active set (Eq. (11)):
```latex
(x_{(n,r)},x'_{(n,r)})=\arg\max_{x,x'\in\mathcal M_r}\sigma_{(n-1,r)}(x,x').
```
Each round uses **only its own data** ($\mathbb H_{0,r}=\emptyset$). Elimination at the end of the round (Eq. (12)):
```latex
\mathcal M_{r+1}=\{x\in\mathcal M_r:\ \forall x'\in\mathcal M_r,\ \mu(h_{(N_r,r)}(x,x'))+\beta_{(r)}\sigma_{(N_r,r)}(x,x')\ge\tfrac12\}.
```
Reason given (text after Theorem 4.7): within a round the pairs depend only on $\sigma$, which does not depend on labels, so the independence hypothesis of Theorem 4.7 holds for that round's data. This is what removes the $\sqrt{\Gamma(T)}$ factor relative to Pásztor et al. Adaptivity exists only between rounds. The paper states that MaxMinLCB and POP-BO select points using statistics that depend on past labels, so Theorem 4.7 does not apply to them.

### 1.6 Regret definitions

Cumulative, Eq. (1), in **preference-probability units**:
```latex
R(T)=\sum_{t=1}^{T}\frac{\mathbb P(x^\star\succ x_t)+\mathbb P(x^\star\succ x'_t)-1}{2}.
```
Stated to be equivalent up to link-dependent constants to $\sum_t\big(f(x^\star)-(f(x_t)+f(x_t'))/2\big)$ (citing Saha 2021). Simple regret / sample complexity: $\mathbb P(x^\star\succ\hat x_T)-\tfrac12\le\epsilon$.

### 1.7 Main results

**Theorem 4.1 (Regret bound for MR-LPF).** With
```latex
\beta_{(r)}(\delta)=L\Big(B+\sqrt{\tfrac{\kappa_r}{\lambda}\log\tfrac{2R|\mathcal X|}{\delta}}\Big),\qquad \kappa_1=\kappa,\quad \kappa_r=6\ (r>1),
```
there is $T_0$ independent of $T$ such that for all $T\ge T_0$, with probability at least $1-\delta$,
```latex
R(T)\le 2CR\,\beta_{(R)}(\delta)\sqrt{\Gamma_{(4\lambda)}(T)}\,\big(T^{1/2}+1\big),\qquad C=2\sqrt{\tfrac{2}{\log(1+4(6\lambda)^{-1})}},\quad R\le\lceil\log_2\log_2T\rceil+1 .
```
Remark 4.3: $R(T)=\tilde O\big(\sqrt{\Gamma_\lambda(T)\,T\log(|\mathcal X|/\delta)}\big)$.

**Where $\kappa$ went.** It is not eliminated; it is moved into the burn-in. $T_0$ is the smallest integer with (Eq. (27))
```latex
2\beta_{(1)}(\delta)\sqrt{\tfrac{8}{\log(1+4(\lambda\kappa)^{-1})}}\sqrt{\tfrac{\Gamma_{(\lambda\kappa)}(\lceil\sqrt{T_0}\rceil)}{\lceil\sqrt{T_0}\rceil}}\le\tfrac14 ,
```
with $\beta_{(1)}\propto\sqrt{\kappa}$. After round 1 every surviving pair has $\mu(h(x,x'))\in[\tfrac14,\tfrac34]$, so $1/\dot\mu\le 16/3<6$ (Eq. (28)), which justifies $\kappa_r=6$. `[OURS]` Since $\sqrt{8/\log(1+4/(\lambda\kappa))}\approx\sqrt{2\lambda\kappa}$ for large $\lambda\kappa$, Eq. (27) needs roughly $\sqrt{T_0}\gtrsim\kappa^2\,\Gamma\log(|\mathcal X|/\delta)$, i.e. $T_0$ of order $\kappa^4$ up to $\Gamma$ and log factors. With budgets of 100–200 comparisons this burn-in is not met for moderate $B$.

Supporting facts used in the proof (App. B):

- Sum of variances, Eq. (20), from Pásztor et al. Lemma 14: $\sum_{n\le N_r}\sigma^2_{(n-1,r)}(z_{(n,r)})\le\frac{8}{\log(1+4(\lambda\kappa_r)^{-1})}\Gamma_{(\lambda\kappa_r)}(N_r)$.
- Max-variance sampling gives a uniform width at the end of the round, Eq. (21): $\sigma_{(N_r,r)}(z)\le\sqrt{\tfrac{8}{\log(1+4(\lambda\kappa_r)^{-1})}}\sqrt{\Gamma_{(\lambda\kappa_r)}(N_r)/N_r}$ for all $z\in\mathcal M_r^2$.
- Lemma B.2: on $\mathcal E$, $x^\star\in\mathcal M_R$.
- Per-point bound, Eq. (31): for $x\in\mathcal M_r$, $\mu(h(x^\star,x))-\tfrac12\le2\beta_{(r-1)}C\sqrt{\Gamma_{(\lambda\kappa_{r-1})}(N_{r-1})/N_{r-1}}$.

**Corollary 4.4 (simple regret).** If $T=t_R$, for any $\hat x_T\in\mathcal M_{R+1}$, w.p. $\ge1-\delta$,
```latex
\mathbb P(x^\star\succ\hat x_T)-\tfrac12\le 2\beta_{(R)}(\delta)\,C\sqrt{\frac{R\,\Gamma_{(4\lambda)}(T)}{T}} .
```

**Corollary 4.5 (kernel-specific sample complexity).** Linear: $T=\tilde O(d\log(1/\delta)/\epsilon^2)$. SE: $T=\tilde O(\log(1/\delta)/\epsilon^2)$. Matérn: $T=\tilde O\big(\log(1/\delta)/\epsilon^{2+d/\nu}\big)$. Uses $\Gamma=O(d\log T)$, $O(\log^{d+1}T)$, $\tilde O(T^{d/(2\nu+d)})$ (Vakili et al. 2021).

Remark 4.6: matches the $\Omega(\epsilon^{-(2+d/\nu)})$ lower bound of Scarlett et al. 2017 for scalar-feedback BO, but the authors say explicitly this is an **informal** justification: that lower bound assumes Gaussian noise, whereas BTL corresponds to Gumbel noise.

### 1.8 The reported Matérn main-text vs appendix discrepancy — NOT confirmed

The proposal says the published main text and appendix give different Matérn sample complexities. I checked both the arXiv source (v1, the only version) and the PMLR v267 PDF. In both, Corollary 4.5 (main text) and App. B.3 "Proof of Corollary 4.5" state the same thing, $\tilde O(\log(1/\delta)/\epsilon^{2+d/\nu})$. That exponent is also the correct one: $\sqrt{\Gamma/T}=T^{-\nu/(2\nu+d)}\le\epsilon$ gives $T=\epsilon^{-(2+d/\nu)}$. The OpenReview PDF could not be fetched (bot check), so a discrepancy may exist there. **Action:** drop the remark from the proposal's writing conventions, or point to the exact version and page.

---

## 2. Xu, Wang, Jiang, Svetozarevic, Jones — "Principled Preferential Bayesian Optimization" (POP-BO) `[FULL]`

ICML 2024 (arXiv comment "Accepted to ICML 2024"; oral status UNVERIFIED — not checked). arXiv 2402.05367. Numbering from the arXiv PDF.

### 2.1 Assumptions

2.1 $\mathcal X$ compact. 2.2 $f\in\mathcal H_k$, $\|f\|_k\le B$; $\mathcal B_f$ is the radius-$B$ ball. 2.4 $k\le1$, continuous. 2.5 BTL: $\mathbb P(\mathbb 1_{x\succ x'}=1)=\sigma(f(x)-f(x'))$. **No finiteness of $\mathcal X$ and no independence requirement**: probabilities are over oracle and algorithm randomness, with a filtration $\mathcal F_t$.

Constants (App. B): $u=\tilde f(x)-\tilde f(x')\in[-2B,2B]$, $\underline\sigma=1/(1+e^{2B})$, $\bar\sigma=1/(1+e^{-2B})$, $\underline{\sigma'}=1/(2+e^{2B}+e^{-2B})$, $\bar{\sigma'}=\tfrac14$, $B_p=\bar\sigma/\underline\sigma-\underline\sigma/\bar\sigma$, $H_\sigma=1/(2\bar\sigma^2)$, $C_L=1+2/(1+e^{-2B})$. So $1/\underline{\sigma'}$ is exactly Kayal's worst-case $\kappa$.

### 2.2 Likelihood-ratio confidence set — Theorem 3.1

Log-likelihood $\ell_t(\hat f)=\sum_{\tau\le t}\log p_{\hat f}(x_\tau,x'_\tau,\mathbb 1_\tau)$; constrained MLE $\hat f_t^{\rm MLE}\in\arg\max_{\tilde f\in\mathcal B_f}\ell_t(\tilde f)$.
```latex
\mathcal B_f^{t+1}=\{\tilde f\in\mathcal B_f:\ \ell_t(\tilde f)\ge\ell_t(\hat f^{\rm MLE}_t)-\beta_1(\epsilon,\delta,t)\},\qquad
\beta_1(\epsilon,\delta,t)=\sqrt{32tB^2\log\frac{\pi^2t^2\,\mathcal N(\mathcal B_f,\epsilon,\|\cdot\|_\infty)}{6\delta}}+C_L\epsilon t ,
```
and $\mathbb P(f\in\mathcal B_f^{t+1}\ \forall t\ge1)\ge1-\delta$.

Proof ingredients (App. C): Lemma C.1 — for fixed $\hat f$, Azuma–Hoeffding on the martingale $\sum_\tau(z_\tau-y_\tau-z'_\tau+y'_\tau)(\mathbb 1_\tau-p_\tau)$, increments bounded by $4B$. Lemma C.2 — union over $t$. **Lemma C.3** — if $\|f_1-f_2\|_\infty\le\epsilon$ then $\ell_t(f_1)-\ell_t(f_2)\le C_L\epsilon t$. Then a union bound over an $\epsilon$-cover.

### 2.3 What it yields for the duel-wise error

**Lemma 3.5 (Elliptical Bound).** For any $\mathcal F_t$-measurable $\hat f_{t+1}\in\mathcal B_f^{t+1}$, w.p. $\ge1-\delta$, for all $t$:
```latex
\sum_{\tau=1}^{t}\Big(\big(\hat f_{t+1}(x_\tau)-\hat f_{t+1}(x'_\tau)\big)-\big(f(x_\tau)-f(x'_\tau)\big)\Big)^2\le\beta(\epsilon,\delta/2,t),
```
with $\beta_2(\epsilon,\delta,t)=8H_\sigma\bar{\sigma'}^2\epsilon^2t+2C_L\epsilon t+\sqrt{8tB_p^2\log\frac{\pi^2t^2\mathcal N(\mathcal B_f,\epsilon,\|\cdot\|_\infty)}{3\delta}}$ and $\beta=O\big(\sqrt{t\log\frac{t\mathcal N}{\delta}}+\epsilon t+\epsilon^2t\big)$.

**Printed-constant warning.** The statement prints $\beta=\frac{\underline{\sigma'}^2}{H_\sigma}(\beta_2+2\beta_1)$. The proof (App. D) shows $H_\sigma\sum(\hat p-p)^2\le\beta_2+2\beta_1$ and $\sum(\hat p-p)^2\ge\underline{\sigma'}^2\sum(\cdot)^2$, which gives $\beta=\frac{1}{H_\sigma\underline{\sigma'}^2}(\beta_2+2\beta_1)$. `[OURS]` The printed prefactor looks inverted; the correct dependence is $\beta\propto\kappa^2$.

**Theorem 3.6 (Duel-wise Error Bound).** For any $\mathcal F_t$-measurable $\hat f_{t+1}\in\mathcal B_f^{t+1}$, w.p. $\ge1-\delta$, for all $t\ge1$ and **all** $(x,x')\in\mathcal X\times\mathcal X$:
```latex
\big|(\hat f_{t+1}(x)-\hat f_{t+1}(x'))-(f(x)-f(x'))\big|\le 2\Big(2B+\lambda^{-1/2}\sqrt{\beta(\epsilon,\delta/2,t)}\Big)\,\sigma^{ff'}_{t+1}((x,x')).
```
Here $\sigma^{ff'}$ is the posterior std of the **additive** kernel $k^{ff'}((x,x'),(\bar x,\bar x'))=k(x,\bar x)+k(x',\bar x')$ with regularizer $\lambda$ (Eq. (9)); the difference function lives in the radius-$2B$ ball of that RKHS. This is a different pair kernel from Kayal's dueling kernel.

Underlying deterministic tool, **Theorem E.1** (black-box RKHS interpolation; reusable as-is): if $\mathcal S_t=\{\tilde h\in\mathcal B:\sum_{\tau<t}(\tilde h(\tilde x_\tau)-h(\tilde x_\tau))^2\le\tilde\beta_t\}$ with $\mathcal B$ a radius-$\tilde B$ ball, then for all $\tilde h\in\mathcal S_{t+1}$ and all $\tilde x$: $|\tilde h(\tilde x)-h(\tilde x)|\le2(\tilde B+\lambda^{-1/2}\tilde\beta_{t+1}^{1/2})\tilde\sigma_{t+1}(\tilde x)$. Its proof contains the same Cauchy–Schwarz step as Bogunovic–Krause Lemma 2 (Sec. 6 below).

### 2.4 Algorithm and regret

POP-BO (Alg. 1): $x'_t=x_{t-1}$; $x_t\in\arg\max_x\max_{\tilde f\in\mathcal B_f^t}(\tilde f(x)-\tilde f(x'_t))$. Fully sequential. Reported solution $x_{t^\star}$ with $t^\star\in\arg\min_t2(2B+\lambda^{-1/2}\sqrt{\beta_t})\sigma_t^{ff'}((x_t,x'_t))$ (Eq. (11)).

Regret in **utility units**, Eq. (12): $R_T=\sum_t(f(x^\star)-f(x_t))$.

**Theorem 5.2.** W.p. $\ge1-\delta$: $R_T=O\big(\sqrt{\beta_T\gamma_T^{ff'}T}\big)$, $\beta_T=\beta(1/T,\delta,T)=O\big(\sqrt{T\log\frac{T\mathcal N(\mathcal B_f,1/T,\|\cdot\|_\infty)}{\delta}}\big)$.
Explicitly from the proof (App. H): $R_T\le2(2B+\lambda^{-1/2}\beta_T^{1/2})\sqrt{4(T+2)\gamma_T^{ff'}}$.

**Theorem 5.4.** $f(x^\star)-f(x_{t^\star})\le O\big(\sqrt{\beta_T\gamma_T^{ff'}}/\sqrt T\big)$.

**Theorem 5.5 (kernel-specific).** Linear: $O(T^{3/4}(\log T)^{3/4})$. SE: $O(T^{3/4}(\log T)^{\frac34(d+1)})$. Matérn: $O\big(T^{3/4}(\log T)^{3/4}T^{\frac d\nu(\frac14+\frac{d+1}{4+2(d+1)d/\nu})}\big)$, needing $\nu>\tfrac d4(3+d+\sqrt{d^2+14d+17})=\Theta(d^2)$. The Matérn rate uses $\gamma^{ff'}_T=O(T^{d(d+1)/(2\nu+d(d+1))}\log T)$ via Kandasamy et al. 2015 Thm 4, not the tighter Vakili et al. rate. Simple-regret rates (Table 3, App. L) are $T^{-1/4}$ up to those factors.

$\kappa$ dependence is not reported by the authors (Kayal et al. note this in a footnote). `[OURS]` From the proof: width $\propto\sqrt\beta\propto\kappa\sqrt{B_p}\,T^{1/4}$, with $B_p\approx e^{2B}$.

### 2.5 Assessment: Kayal vs Xu under a known-offset-with-error in the logit `[OURS]`

**Xu's set is easier to modify; Kayal's analysis gives the better rate once modified.**

*Xu.* The proof already carries a slack term for sup-norm perturbations of the logit: Lemma C.3 ($C_L\epsilon t$), used for the cover. The log-likelihood is 1-Lipschitz in each logit ($|\tfrac{d}{du}\log\sigma(u)|\le1$), so replacing true offsets $o^\star(z_\tau)$ by plug-ins with $|\hat o-o^\star|(z_\tau)\le w_\tau$ changes $\ell_t$ by at most $\sum_\tau w_\tau$ for every candidate. The same two-line argument as in the main proof of Theorem 3.1 then gives a valid set with radius $\beta_1+2\sum_{\tau\le t}w_\tau$, and Lemma 3.5 goes through with $\beta\to\beta+O(\kappa^2\sum_\tau w_\tau)$. No independence, no fixed design, uniform over $\mathcal X$, anytime. Because $\beta_1$ is already $\Theta(\sqrt t)$, offset errors with $\sum_{\tau\le t}w_\tau=O(\sqrt t)$ are free. The cost is the base rate: $T^{-1/4}$ simple regret and $\kappa$ in the leading term.

*Kayal.* The estimator is a score equation, so the offset error enters as a deterministic bias vector $b$ (Sec. 9.1), bounded by the Bogunovic–Krause Cauchy–Schwarz step. This keeps the $T^{-1/2}$ rate, and the extra width is linear in the offset error. But Theorem 4.7 needs fixed design within a round and finite $\mathcal X$, so it only supports batched adaptivity.

Both routes tolerate, at no loss in rate, an average offset error of order $n_D^{-1/2}$ at the queried design pairs ($\ell_1$ sense for Xu, $\ell_2$ sense for Kayal). The GINOP log-loss set (Sec. 8) has a tighter radius $O(\log\mathcal N)$ and so tolerates only $\sum_\tau w_\tau=O(\log\mathcal N)$.

---

## 3. Xu, Jiang, Svetozarevic, Jones — "Bayesian Optimization of Expensive Nested Grey-Box Functions" `[FULL Secs. 3–7]`

arXiv 2306.05150 (June 2023). Venue UNVERIFIED (arXiv metadata lists none). Numbering from the arXiv PDF.

### 3.1 Known vs black-box

$f(x)=e_{n+m}^\top\Phi_{m-1}(\cdots\Phi_0(x))$ with intermediate variables $z_{i+1}=\phi_i(s_i)$, $s_i=[x,z_1..z_i]$. Each $\phi_i$ is either a **known white-box** function ($i\in\mathcal I_W$) or an **unknown black-box** function ($i\in\mathcal I_B$). The composition graph is known.

Assumptions 4.1–4.6: $\mathcal X$ compact; $\phi_i\in\mathcal H_{k_i}$, $\|\phi_i\|\le B_i$ for $i\in\mathcal I_B$; $k_i(s,s)\le1$; a known box $\mathcal C_z$ contains all intermediate values, with $C_{z,i+1}\ge B_i$; **every $\phi_i$ (black and white) is $L_{\phi_i}$-Lipschitz in the 1-norm** on $\mathcal S_i$ (4.5); **each black-box $\phi_i$ can be evaluated separately at a chosen input, with i.i.d. $\sigma$-sub-Gaussian observation noise** (4.6). A footnote states there is no process noise in the chain.

### 3.2 Confidence intervals

Lemma 5.1 = Chowdhury–Gopalan Theorem 2 with $\delta\to\delta/m$, $\lambda=1+2/T$:
```latex
|\mu_{i,t-1}(s_i)-\phi_i(s_i)|\le\Big(B_i+\sigma\sqrt{2(\gamma_{i,t-1}+1+\ln(m/\delta))}\Big)\sigma_{i,t-1}(s_i)=:\beta_{i,t}\,\sigma_{i,t-1}(s_i).
```
Definition 5.1 truncates: $l_{i,t}=\max\{\mu-\beta\sigma,-B_i\}$, $u_{i,t}=\min\{\mu+\beta\sigma,B_i\}$. Lemma 5.2: all hold jointly w.p. $\ge1-\delta$.

### 3.3 Propagation through the composition — Lemma 7.1 (Output Discrepancy Bound)

For $x^t$ with true augmented state $z^t$, and **any** $z$ consistent with the confidence intervals ($l_{i,t}(s_i)\le z_{i+1}\le u_{i,t}(s_i)$ for $i\in\mathcal I_B$, $z_{i+1}=\phi_i(s_i)$ for $i\in\mathcal I_W$), w.p. $\ge1-\delta$:
```latex
|f(x^t)-z_m|\le\sum_{i\in\mathcal I_B}A_i\,\beta_{i,t}\,\sigma_{i,t-1}(s_i),\qquad
A_i=2\Big(\sum_{j=1}^{m-1-i}2^j\prod_{i<k_1<\cdots<k_j=m-1}L_{\phi_{k_j}}\Big).
```
Recursion in the proof: white-box layer $|z^t_{i+1}-z_{i+1}|\le2L_{\phi_i}\sum_{j\le i}|z_j^t-z_j|$; black-box layer $|z^t_{i+1}-z_{i+1}|\le2L_{\phi_i}\sum_{j\le i}|z^t_j-z_j|+2\beta_{i,t}\sigma_{i,t-1}(s_i)$. **The widths are evaluated at the hypothesized inputs $s_i$, not the true ones**, which is why the algorithm queries the black boxes at the optimistic inputs $\bar s_i^t$ (Alg. 1, line 4) and why Assumption 4.6 is needed.

### 3.4 Algorithm, regret definition, bound

Alg. 1: solve the optimistic auxiliary problem $\min_{x,z}z_m$ subject to the confidence constraints; then query each black box at $\bar s_i^t$.

Regret (minimization): $R_T=\sum_{t}(f(x^t)-f(x^\star))$.

Lemma 7.2: $[f(x^t)-f(x^\star)]^+\le\sum_{i\in\mathcal I_B}A_i\beta_{i,t}\sigma_{i,t-1}(\bar s_i^t)$. Lemma 7.3 (= C&G Lemma 4): $\sum_t\sigma_{i,t-1}(\bar s_i^t)\le\sqrt{4(T+2)\gamma_{i,T}}$.

**Theorem 7.1.** W.p. $\ge1-\delta$:
```latex
R_T\le\sum_{i\in\mathcal I_B}2A_i\,\beta_{i,T}\sqrt{(T+2)\gamma_{i,T}}=O\Big(\sum_{i\in\mathcal I_B}A_i\gamma_{i,T}\sqrt T\Big).
```
**Theorem 7.2.** Some $\tilde x^T\in\{x^1..x^T\}$ has $f(\tilde x^T)-f(x^\star)\le O\big(\sum_iA_i\gamma_{i,T}/\sqrt T\big)$ (existence only; the best iterate is identifiable there because outputs are observed).

### 3.5 What transfers to our step 3, and what does not `[OURS]`

For $g\circ h$ with band $h_j(x)\in[\hat h_j(x)\pm\beta_h\sigma^h(x)]$ and a uniform band $|\tilde g(y)-g(y)|\le W_g(y)$:
```latex
|\tilde g(\tilde y)-g(h(x))|\le L_g\,\|\tilde y-h(x)\|+W_g(\tilde y),\qquad \tilde y\in\text{box}(x).
```
- The structure of Lemma 7.1 transfers. Its hypothesis that the outer black box is **scalar-observed with sub-Gaussian noise at a chosen input** does not hold: our $g$ is seen only through BTL comparisons. $W_g$ must come from a preference confidence set, and must hold at *predicted* outcome vectors, so it must be uniform over $\mathcal Y$ (or over a finite net of $\mathcal Y$, which is cheap since $\mathcal Y\subset\mathbb R^m$).
- Lipschitz norm matters for the $m$-dependence. With 1-norm Lipschitz (their 4.5) and $m$ outputs sharing sample points, the simulation term is $L\,m\,\beta_h\sigma^h$; with 2-norm Lipschitz it is $L\sqrt m\,\beta_h\sigma^h$. The proposal's target has $\sqrt m$; it needs the 2-norm convention stated.
- $\tilde y$ must stay inside the domain $\mathcal Y$ on which $g$'s RKHS and Lipschitz constant are defined (their Assumption 4.4 plus truncation in Definition 5.1).

---

## 4. Causal / cascaded propagation lemmas (brief)

### 4a. Sussex, Makarova, Krause — "Model-based Causal Bayesian Optimization" `[FULL Sec. 5 + App. lemmas]`

ICLR 2023 (arXiv comment). arXiv 2211.10257.

Assumptions 1–3: all $f_i$ are $L_f$-Lipschitz; **posterior mean and std functions are $L_\mu$, $L_\sigma$-Lipschitz** (an assumption on the model, argued via Lipschitz kernels); calibrated model $|f_i-\mu_{i,t-1}|\le\beta_t\sigma_{i,t-1}$ elementwise for all inputs. Noise is additive at every node, zero-mean with known distribution.

**Propagation lemma (Appendix Lemma 3).** With $\bar L_{f,t}=1+L_f+2\beta_tL_\sigma$, $K$ the max number of parents and $N$ the max path length to the reward node, for the true vs optimistic (reparametrized) dynamics under the same noise:
```latex
\|x_{m,t}-\tilde x_{m,t}\|\le2\beta_tK^N\bar L_{f,t}^{N}\sum_{i=0}^{m}\|\sigma_{i,t-1}(z_{i,t},a_{i,t})\| .
```
Here widths are evaluated at the **true** inputs, which is what costs the extra $L_\sigma$ assumption (contrast with Sec. 3.3).

**Theorem 1.** $R_T\le O\big(L_f^NL_\sigma^N\beta_T^NK^Nm\sqrt{T\gamma_T}\big)$, $\gamma_T=\max_i\gamma_{i,T}$. Note $\beta_T^N$: for a depth-2 graph this is $\beta_T^2$, worse than the grey-box bound. Regret is on expected reward, cumulative.

Use for us: bound shape only. Prefer the grey-box Lemma 7.1, which has no $\beta^N$ and no $L_\sigma$ assumption.

### 4b. Li & Scarlett — "Regret Bounds for Noise-Free Cascaded Kernelized Bandits" `[SKIM]`

Authors Zihan Li and Jonathan Scarlett (NUS). TMLR (source uses the TMLR 2024 template; arXiv comment "TMLR"). arXiv 2211.05430.

Setting: $g=f^{(m)}\circ\cdots\circ f^{(1)}$, all layers unknown, each in $\mathcal H_k(B)\cap\mathcal F(L)$ (Lipschitz, 2-norm, $L>1$); **noise-free** queries; **all intermediate outputs observed**.

- Lemma 1 (Kanagawa et al. 2018, Cor. 3.11): noise-free, deterministic $|f(x)-\mu_t(x)|\le B\sigma_t(x)$.
- Propagation: Lipschitz-tightened bounds $\overline{\rm UCB}^{(i)}_t(z)=\min_{z'}({\rm UCB}^{(i)}_t(z')+L\|z-z'\|_2)$ and recursive confidence regions $\Delta^{(i+1)}_t(x)=[\min_{z\in\Delta^{(i)}_t(x)}\overline{\rm LCB}^{(i)}_t(z),\max_{z\in\Delta^{(i)}_t(x)}\overline{\rm UCB}^{(i)}_t(z)]$.
- **Theorem 1 (chains).** $R_T\le2^{m+1}BL^{m-1}\Sigma_T$, $\Sigma_T=\max_i\max_{z_1..z_T}\sum_t\sigma^{(i)}_{t-1}(z_t)$.
- The paper also has algorithm-independent lower bounds (Theorems 5–6) and a non-adaptive sampling method (Theorem 4). Not read.

Use for us: confirms the $L^{\text{depth}-1}$ factor; the noise-free and observed-intermediates assumptions do not match our setting.

---

## 5. Chowdhury & Gopalan 2017 — "On Kernelized Multi-armed Bandits" `[FULL statements]`

ICML 2017. arXiv 1704.00445. Numbering from the arXiv source order (Theorem 1 self-normalized, Theorem 2 confidence, Theorem 3 IGP-UCB regret); consistent with how Xu et al. cite it ("Theorem 2", "Lemma 4").

**Theorem 1 (self-normalized).** $x_t$ predictable w.r.t. $\{\mathcal F_t\}$; $\epsilon_t$ $\mathcal F_t$-measurable and conditionally $R$-sub-Gaussian given $\mathcal F_{t-1}$. For $\eta>0$, w.p. $\ge1-\delta$, simultaneously for all $t\ge0$:
```latex
\|\epsilon_{1:t}\|^2_{((K_t+\eta I)^{-1}+I)^{-1}}\le2R^2\ln\frac{\sqrt{\det((1+\eta)I+K_t)}}{\delta}.
```

**Theorem 2 (the one we reuse).** Same hypotheses, $f\in\mathcal H_k(D)$ with $\|f\|_k\le B$, $k(x,x)\le1$. W.p. $\ge1-\delta$, **for all $x\in D$ and all $t\ge1$**:
```latex
|\mu_{t-1}(x)-f(x)|\le\Big(B+R\sqrt{2(\gamma_{t-1}+1+\ln(1/\delta))}\Big)\sigma_{t-1}(x),
```
with $\mu,\sigma$ the GP posterior using regularizer $\lambda=1+\eta$, $\eta=2/T$. Uniform in $x$, anytime, valid for adaptively chosen points, no discretization.

**Sum of standard deviations (Lemma 4 in the arXiv version).** $\sum_{t=1}^T\sigma_{t-1}(x_t)\le\sqrt{4(T+2)\gamma_T}$.

**Theorem 3.** IGP-UCB: $R_T=O\big(B\sqrt{T\gamma_T}+\sqrt{T\gamma_T(\gamma_T+\ln(1/\delta))}\big)$.

**Extension to $m$ outputs.** Apply Theorem 2 to each $h_j$ with $\delta/m$ and union bound; this is exactly Lemma 5.1/5.2 of the grey-box paper:
```latex
\forall j\in[m],\ \forall x,\ \forall t:\quad|\hat h_{j,t-1}(x)-h_j(x)|\le\beta_{h,t}\,\sigma^h_{t-1}(x),\qquad\beta_{h,t}=B_h+R\sqrt{2(\gamma^x_{t-1}+1+\ln(m/\delta))}.
```
With a shared kernel and shared sample points, $\sigma^h$ is common to all outputs. `[OURS]` Then $\|\hat h(x)-h(x)\|_2\le\sqrt m\,\beta_h\sigma^h(x)$ and $\|\cdot\|_1\le m\,\beta_h\sigma^h(x)$. A vector-valued self-normalized bound could replace $\ln(m/\delta)$ but the gain is only inside the log.

---

## 6. Misspecified kernel bandits

### 6a. Bogunovic & Krause — "Misspecified Gaussian Process Bandit Optimization" `[FULL]` — **primary reference for the crux**

NeurIPS 2021 (confirmed on the NeurIPS proceedings site). arXiv 2111.05008. Numbering from the arXiv PDF.

**Setting.** $y^\star_t=f^\star(x_t)+\eta_t$, $\sigma$-sub-Gaussian noise; $\min_{f\in\mathcal F_k(D;B)}\|f-f^\star\|_\infty\le\epsilon$ (Eq. (3)). Equivalent view, Eq. (7): $y^\star_t=\tilde f(x_t)+m(x_t)+\eta_t$ with $\tilde f$ best-in-class and a fixed unknown $m:D\to[-\epsilon,\epsilon]$. $R^\star_T$ (w.r.t. $f^\star$) and $R_T$ (w.r.t. $\tilde f$) differ by at most $2\epsilon T$.

**Lemma 1** (realizable, anytime, uniform): $|f(x)-\mu_{t-1}(x)|\le\beta_t\sigma_{t-1}(x)$, $\beta_t=\frac{\sigma}{\lambda^{1/2}}\big(2\ln(1/\delta)+\sum_{t'<t}\ln(1+\lambda^{-1}\sigma_{t'-1}(x_{t'}))\big)^{1/2}+B$.

**Lemma 2 — the key inequality.** For any $x\in D$, $t\ge1$, $\lambda>0$, with $\mu^\star_t$ the posterior mean computed from the misspecified observations and $\mu_t$ from the hypothetical in-class ones:
```latex
|\mu_t(x)-\mu^\star_t(x)|\le\frac{\epsilon\sqrt t}{\sqrt\lambda}\,\sigma_t(x).
```
It is **deterministic** (holds for every sequence of points, adaptive or not). Proof (App. D): $|k_t(x)^\top(K_t+\lambda I)^{-1}m_t|\le\|\phi(x)\|_{(\Phi_t^*\Phi_t+\lambda I)^{-1}}\|\Phi_t^*m_t\|_{(\Phi_t^*\Phi_t+\lambda I)^{-1}}=\lambda^{-1/2}\sigma_t(x)\sqrt{m_t^\top K_t(K_t+\lambda I)^{-1}m_t}\le\lambda^{-1/2}\sigma_t(x)\|m_t\|_2$, then $\|m_t\|_2\le\sqrt t\,\epsilon$. **The proof actually gives the sharper data-dependent form $\lambda^{-1/2}\sigma_t(x)\|m_t\|_2$**, which is what we want when the offset band varies across queried pairs.

**How $\epsilon$ enters the width.** Additively in the multiplier: $\beta_t\to\beta_t+\epsilon\sqrt t/\sqrt\lambda$ (EC-GP-UCB, Eq. (11)).

**Theorem 1 (EC-GP-UCB, known $\epsilon$).** W.p. $\ge1-\delta$:
```latex
R_T=O\Big(B\sqrt{\gamma_TT}+\sqrt{(\ln(1/\delta)+\gamma_T)\gamma_TT}+\epsilon\,T\sqrt{\gamma_T}\Big).
```
From the proof: $R_T\le2\beta_T\sqrt{(2\lambda+1)\gamma_TT}+2\frac{\epsilon}{\sqrt\lambda}T\sqrt{(2\lambda+1)\gamma_T}$. So the linear term is $\epsilon T$ **amplified by $\sqrt{\gamma_T}$**.

**Theorem 2 (Phased GP Uncertainty Sampling, unknown $\epsilon$).** Same bound up to polylog: $R^\star_T=\tilde O\big(B\sqrt{\gamma_TT}+\sqrt{(\ln(1/\delta)+\gamma_T)\gamma_TT}+\epsilon T\sqrt{\gamma_T}\big)$. Algorithm 2 is structurally the same as MR-LPF: episodes of doubling length, max-variance sampling inside an episode on the active set, model reset each episode, elimination at the end.

Key intermediate inequalities from the proof of Theorem 2 (App. D), directly reusable for a batched design-comparison phase:

- Max-variance sampling: $\max_{x}\sigma_{m_e}(x)\le\sqrt{(1+2\lambda)\gamma_{m_e}/m_e}$.
- Episode-end width under misspecification:
```latex
|\mu^\star_{m_e}(x)-f(x)|\le\beta_{m_e+1}\sigma_{m_e}(x)+\epsilon\sqrt{(2+\lambda^{-1})\gamma_{m_e}(k,D)} .
```
  The $\sqrt{m_e}$ from Lemma 2 cancels against the $1/\sqrt{m_e}$ of the max-variance width, leaving a **non-vanishing floor $\epsilon\sqrt{\gamma}$**.
- With unknown $\epsilon$ the optimum can be eliminated, but a point within $2\epsilon\sqrt{(2+\lambda^{-1})\gamma_{m_e}}$ of it survives each episode. With known $\epsilon$ (our case: the offset band is computed, not assumed) one inflates the elimination width and $x^\star$ is never eliminated.

**Lower bound (App. C).** $\Omega(\epsilon T)$ is unavoidable; the construction is a single-point perturbation in the noiseless case. It does not show the $\sqrt{\gamma_T}$ factor is necessary.

### 6b. Lattimore, Szepesvári, Weisz — "Learning with Good Feature Representations in Bandits and in RL with a Generative Model" `[SKIM]`

ICML 2020 (venue as cited in Bogunovic–Krause's bibliography; not independently checked). arXiv 1911.07676. Statement labels below are from the source; **rendered numbers UNVERIFIED**.

- Least squares on a near-optimal design (label `prop:inf`): for $\mu$ $\epsilon$-close to linear and noise $\eta\in[-\beta,\beta]^k$, $\|\Phi\hat\theta-\mu\|_\infty\le\epsilon+(\epsilon+\beta)\sqrt{2d}$. Misspecification is amplified by $\sqrt d$.
- Misspecified OFUL-type regret: $R_n=O\big(d\sqrt n\log n+n\epsilon\sqrt{d\log n}\big)$.
- Lower bound: there is a feature matrix $\Phi\in\mathbb R^{k\times d}$ such that for any algorithm some $\epsilon$-misspecified instance has $R_n\ge\epsilon\min(n,(k-1)/2)\sqrt{\frac{d-1}{8\log k}}$.

Use for us: evidence that the $\sqrt{\text{dimension}}$ amplification of $\epsilon$ is unavoidable for **unstructured** misspecification in the linear case. Whether it is avoidable for our structured offset error is open (Sec. 9.3).

### 6c. Misspecified GLM / logistic bandits, kernel logistic with offset — nothing found

Two web searches for misspecified generalized-linear or logistic bandits with an $\epsilon$-dependent confidence width returned only linear results (Ghosh et al. 2017; Liu et al. gap-adjusted; Zhang et al.) and the GP paper above. **I did not find a reference that handles an uncertain offset in a logistic or kernel-logistic confidence set.** Di, He, Gu, "Nearly Optimal Algorithms for Contextual Dueling Bandits from Adversarial Feedback" (arXiv 2404.10776, ICML 2025 per arXiv comment) treats adversarial label flips in dueling GLMs; downloaded but not read, so no claims are made about it. The logistic misspecification lemma in Sec. 9.1 is therefore ours to prove.

### 6d. Adaptive kernel-logistic confidence sequence (needed for a fully sequential variant) — Pásztor, Kassraie, Krause 2024 `[SKIM]`

"Bandits with Preference Feedback: A Stackelberg Game Perspective", NeurIPS 2024 (arXiv comment). arXiv 2406.16745. Numbering from the arXiv PDF.

**Theorem 2 (Kernelized Logistic Confidence Sequences).** $\|f\|_k\le B$,
```latex
\beta_t(\delta)=4LB+2L\sqrt{\tfrac{2\kappa}{\lambda}\big(\gamma_t+\log(1/\delta)\big)},\qquad
\mathbb P\big(\forall t\ge1,\ \forall x:\ |s(\hat f_t(x))-s(f(x))|\le\beta_t(\delta)\sigma_t(x)\big)\ge1-\delta ,
```
with $\sigma_t^2(x)=k(x,x)-k_t^\top(x)(K_t+\lambda\kappa I)^{-1}k_t(x)$, $\kappa=\sup_{a\le B}1/\dot s(a)$, $\gamma_t$ defined with regularizer $\lambda\kappa$. Anytime, uniform in $x$, adaptive. **Corollary 5** is the same statement for the dueling kernel. **Theorem 6**: MaxMinLCB has $R^{\rm D}(T)\le C_3\beta^{\rm D}_T\sqrt{T\gamma^{\rm D}_T}=O(\gamma^{\rm D}_T\sqrt T)$ with $C_3=(8+2\kappa)/\sqrt{\log(1+4(\lambda\kappa)^{-1})}$.

Proof tools (statements only read): Lemma 7 (Whitehouse et al. 2023, Cor. 1) self-normalized bound $\|\sum_{\tau\le t}\varepsilon_\tau\phi(x_\tau)\|_{V_t^{-1}}\le\sigma\sqrt{2\log(\delta^{-1}\sqrt{\det(I+\rho^{-2}K_t)})}$; Lemma 8 (gradient-space bound) $\|g_t(\theta_t)-g_t(\theta^\star)\|_{V_t^{-1}}\le\tfrac12\sqrt{2\log(1/\delta)+2\gamma_T}+\sqrt{\lambda/\kappa}B$; Lemma 12 $\|\theta_1-\theta_2\|_{V_t}\le\kappa\|g_t(\theta_1)-g_t(\theta_2)\|_{V_t^{-1}}$ for $B$-bounded $\theta$'s; Lemma 13 $\sqrt{\lambda\kappa}\|\phi(x)\|_{V_t^{-1}}=\sigma_t(x)$; Lemma 14 sum-of-variances bounds.

---

## 7. Composite preference frameworks: what the theory actually proves

### 7a. Astudillo & Frazier — "Multi-Attribute Bayesian Optimization with Interactive Preference Learning" `[SKIM]`

AISTATS 2020 (arXiv comment). arXiv 1911.05934.

- Model: multi-output GP on attributes $f$; a **parametric** utility family $\{U(\cdot;\theta)\}$ with a Bayesian prior on $\theta$ updated from pairwise judgments. Probit/logit likelihoods are mentioned; the experiments assume fully accurate responses. Nonparametric utilities are mentioned as possible but computationally harder.
- Algorithm 1: the attribute pair shown to the DM is chosen **uniformly at random** among attributes of previously evaluated designs; the design is chosen by EI-UU.
- Performance measure: Bayesian expected utility of the best evaluated design, $\mathbb E[\max_iU(f(x_i);\theta)]$.
- Formal results in the main text are two computational propositions: **Proposition 1** (EI-UU is differentiable a.e. and its gradient has an unbiased estimator) and **Proposition 2** (closed form for EI-UU when $U(y;\theta)=\theta^\top y$). Propositions 3–4 in the appendix are their formal versions.

**Verdict.** No regret bound, no convergence or consistency result, no one-step optimality result. The proposal's description ("no regret analysis") is confirmed; "learns a utility over attribute vectors" should say *parametric* utility with a prior.

### 7b. Lin, Astudillo, Frazier, Bakshy — BOPE `[FULL Thms 1–2]`

AISTATS 2022 (source uses the AISTATS 2022 style file; arXiv journal-ref "AISTATS 2022"). arXiv 2203.11382. **This resolves the proposal's "venue to verify".**

Likelihood: **probit**, $\mathbb P(r(y_1,y_2)=1)=\Phi\big((g(y_1)-g(y_2))/(\sqrt2\lambda)\big)$, GP prior on $g$. Not Bradley–Terry. In the main experiments the simulated DM picks the worse option 10% of the time; probit noise is in the supplement.

Setting of the theorems: preference exploration over a **known** outcome set $\mathcal Y$. One-step value of a query and EUBO:
```latex
V(y_1,y_2)=\mathbb E_m\Big[\max_{y\in\mathcal Y}\mathbb E_{m+1}[g(y)]-\max_{y\in\mathcal Y}\mathbb E_m[g(y)]\Big],\qquad
\mathrm{EUBO}(y_1,y_2)=\mathbb E_m\big[\max\{g(y_1),g(y_2)\}\big].
```

**Theorem 1.** If $\lambda=0$ (noise-free responses) and the posterior mean and covariance of $g$ are continuous, then
```latex
\arg\max_{y_1,y_2\in\mathcal Y}\mathrm{EUBO}(y_1,y_2)\subseteq\arg\max_{y_1,y_2\in\mathbb R^k}V(y_1,y_2),
```
and the left-hand side is non-empty. (The right-hand maximization is over $\mathbb R^k$ as printed.)

**Theorem 2.** For $(y_1^\star,y_2^\star)\in\arg\max\mathrm{EUBO}$:
```latex
V_\lambda(y_1^\star,y_2^\star)\ge\max_{y_1,y_2\in\mathcal Y}V_0(y_1,y_2)-\lambda C,\qquad C=e^{-1/2}/\sqrt2 .
```
The benchmark on the right is the **noise-free** optimum $V_0$. Proof: probit inequality $\Phi(\tfrac{r_1-r_2}{\sqrt2\lambda})r_1+\Phi(\tfrac{r_2-r_1}{\sqrt2\lambda})r_2\ge\max\{r_1,r_2\}-\lambda C$ (SM Lemma 1), hence $\mathrm{EUBO}_\lambda\ge\mathrm{EUBO}_0-\lambda C$ (Lemma 2), and $W_\lambda\ge\mathrm{EUBO}_\lambda$ (Lemma 3).

**Verdict.** "One-step guarantees, no regret bounds" is confirmed: Theorem 1 is one-step Bayes optimality of the EUBO query in the noise-free case; Theorem 2 is an additive $\lambda C$ bound on the one-step loss from probit noise. A text search of the paper and supplement found no regret, convergence or consistency statement. Two corrections to how we describe it: (i) the guarantees are Bayesian (expectation under the GP posterior), for a known outcome set, and say nothing about the experimentation stage; (ii) BOPE's response model is probit, so "Bradley–Terry, as in BOPE" is inaccurate.

---

## 8. Ben Yahmed, Abeille, Calauzènes — "On the Complexity of Preference-Based Bandits" `[SKIM]`

arXiv 2609.39351 — **the ID resolves** (submitted 2026-09-30; arXiv journal-ref: NeurIPS 2026). Authors: Ahmed Ben Yahmed, Marc Abeille, Clément Calauzènes (Criteo AI Lab). Numbering from the arXiv PDF.

**It is an upper-bound paper. It proves no new lower bound.**

- Setting: BT feedback with a general reward class $\mathcal F$, $f\in[-S,S]$ (Assumptions 2.1–2.2), average regret in utility units $\mathcal R_T=\sum_t\big(f^\star(x^\star)-\tfrac{f^\star(x_t)+f^\star(x'_t)}{2}\big)$, same $\kappa$ as Kayal.
- Log-loss confidence set, Eq. (2), **fully adaptive**:
```latex
\mathcal F_t=\{f\in\mathcal F:\ \mathcal L(f;\mathcal H_{t-1})\le\mathcal L(\hat f_t;\mathcal H_{t-1})+\beta_t(\delta)\},\qquad
\beta_t(\delta)=\tfrac52+60(2S+1)\log\frac{\mathcal N_T(\Phi(\Delta\mathcal F))(e+\log(1+t))}{\delta}.
```
  **Lemma 4.1**: $f^\star\in\bigcap_t\mathcal F_t$ w.p. $\ge1-\delta$ (adapted from Bakhtiari et al. 2025, Prop. 22). The radius is $O(\log\mathcal N)$, versus $\Theta(\sqrt t)$ in Xu et al.
- **Proposition B.1**: w.p. $\ge1-\delta$, for all $f,t$: $\sum_{s\le t}\bar\varphi_f(x_s,x'_s)\le2\big(\sum_{s\le t}\varphi_f(y_s,x_s,x'_s)+\beta_t(\delta)\big)$ (expected vs empirical excess log-loss).
- GINOP plays $\arg\max_{x,x'}\hat f_t(x)+\hat f_t(x')+\omega_t(x,x')$ with $\omega_t(x,x')=\sup_{f,f'\in\mathcal F_t}(\Delta_f-\Delta_{f'})(x,x')$.
- **Theorem 5.1**: with a "locally sensitive eluder dimension" $d_{\rm elud}$ (Definition 5.1),
```latex
\mathcal R_T=\tilde O\Big(\sqrt{\tfrac{T}{\dot\sigma^\star}\log(\mathcal N_T/\delta)\,d_{\rm elud}}+\kappa\,\Gamma_T\Big),\quad\Gamma_T=\tilde O\big(\log(\mathcal N_T/\delta)\,d_{\rm elud}^2\big),\quad\dot\sigma^\star=\tfrac14 .
```
- **Proposition 6.3** (kernel): $d_{\rm elud}=O(\gamma_T(\lambda;\mathcal X\times\mathcal X))$ for the dueling kernel. With $\log\mathcal N_T\asymp\gamma_T$ (as they state), App. C.2.1 gives $\mathcal R_T=O\big(\gamma_T\sqrt{T/\dot\sigma^\star}+\kappa\gamma_T^3\big)$; linear $\tilde O(d\sqrt T)$, SE $\tilde O(\log^{d+1}(T)\sqrt T)$, Matérn $\tilde O(T^{\frac12+\frac d{2\nu+d}})$ assuming $\nu>3d/2$.

So GINOP is fully sequential with $\kappa$ only in a lower-order term, but its kernel rate is $\gamma_T\sqrt T$, a factor $\sqrt{\gamma_T}$ worse than Kayal.

**Lower bounds mentioned.** Only by citation: (i) $\Omega(d\sqrt T)$ for linear dueling bandits, attributed to Li, Zhao, Gu 2024 ("Feel-Good Thompson Sampling for Contextual Dueling Bandits"); (ii) Bakhtiari et al. 2025 Theorem 2, that the global eluder dimension must scale with $\kappa$ in GLMs. **Both UNVERIFIED** — I did not open either paper.

**Known lower bounds for kernelized dueling / preferential BO.** I found none. Kayal et al. Remark 4.6 says explicitly that their comparison with Scarlett et al. 2017 is informal. A web search returned only scalar-feedback kernel lower bounds. The exact statements of Scarlett, Bogunovic, Cevher 2017 are **UNVERIFIED** here (taken from Kayal's Remark 4.6: $\Omega(\epsilon^{-(2+d/\nu)})$ for Matérn).

**Can this give a comparison-count lower bound growing with $d$ for design-only PBO (T2b)?** `[OURS]`

- Ben Yahmed et al. contributes no technique for this.
- The natural route is the Scarlett-style needle-in-a-haystack/Fano construction, redone with comparison observations: take $M\asymp\epsilon^{-d/\nu}$ disjoint bumps of height $2\epsilon$ in a Matérn ball in $d$ dimensions. A comparison $(x,x')$ under BT has KL divergence at most $c\,(\Delta_j(z)-\Delta_0(z))^2\le c'\epsilon^2$ between hypothesis $j$ and the null, and is non-zero only if $x$ or $x'$ lies in bump $j$, so each comparison touches at most two bumps. Fano then gives $N=\Omega(\epsilon^{-(2+d/\nu)})$ up to logs. This sidesteps the Gaussian-vs-Gumbel issue Kayal flag, because the KL is computed for the Bernoulli comparison directly. The dependence on $d$ is in the exponent.
- Cleanest separating family: $m=1$, $g$ monotone and known up to a simple class, $a\equiv0$ or low-dimensional, $h$ a $d$-dimensional needle function. Design-only PBO needs $\Omega(\epsilon^{-(2+d/\nu)})$ comparisons; our method pays that in simulations and needs comparisons depending only on $m$ and $d_a$.
- For a linear-kernel version, the cited $\Omega(d\sqrt T)$ would give growth linear in $d$, once verified.
- Risk: the lower bound is for sample complexity in the minimax sense over the RKHS ball; state it for simple regret with constant $\kappa$ (small $B$) to avoid curvature issues.

---

## 9. ASSESSMENT

Everything in this section is `[OURS]`: derivation sketches, not results from the literature.

### 9.1 The lemma the crux needs: kernel-logistic estimation with an uncertain offset

Design comparison $i$ at $z_i$: $y_i\sim\mathrm{Bern}\big(\mu(o^\star_i+\theta^{\star\top}\phi_i)\big)$, $\phi_i=\mathbb k_a(z_i,\cdot)$, $\|\theta^\star\|\le B_a$. Estimator with plug-in offsets $\hat o_i$, $|\hat o_i-o^\star_i|\le w_i$:
```latex
\hat\theta_t=\arg\min_\theta\sum_{i\le t}\ell\big(y_i,\mu(\hat o_i+\theta^\top\phi_i)\big)+\tfrac\lambda2\|\theta\|^2 .
```
Following Kayal App. C with $g_t(\theta)=\sum_i\mu(\hat o_i+\theta^\top\phi_i)\phi_i+\lambda\theta$:
```latex
g_t(\hat\theta_t)-g_t(\theta^\star)=\sum_i\varepsilon_i\phi_i+\sum_ib_i\phi_i-\lambda\theta^\star,\qquad
\varepsilon_i=y_i-\mu(o^\star_i+\theta^{\star\top}\phi_i),\quad b_i=\mu(o^\star_i+\theta^{\star\top}\phi_i)-\mu(\hat o_i+\theta^{\star\top}\phi_i),\quad|b_i|\le\tfrac14w_i .
```
The noise $\varepsilon_i$ is defined with the **true** offset, so it is a martingale difference whatever the plug-in is. The only new term is the deterministic one, bounded exactly as in Bogunovic–Krause Lemma 2 with $G_t\succeq\kappa_U^{-1}V_t$:
```latex
\big|\phi(z)^\top G_t^{-1}\Phi_t^\top b\big|\le\kappa_U\|\phi(z)\|_{V_t^{-1}}\|\Phi_t^\top b\|_{V_t^{-1}}\le\sqrt{\tfrac{\kappa_U}{\lambda}}\ \|b\|_2\ \sigma_t(z)\le\tfrac14\sqrt{\tfrac{\kappa_U}{\lambda}}\Big(\sum_{i\le t}w_i^2\Big)^{1/2}\sigma_t(z).
```
Resulting width on the logit scale (fixed design, fixed $z$; Kayal's $\beta/L$ plus the new term):
```latex
|\Delta_{\hat a}(z)-\Delta_a(z)|\le\Big(B_a+\tfrac12\sqrt{\tfrac{2\kappa_U}{\lambda}\log\tfrac2\delta}+\tfrac14\sqrt{\tfrac{\kappa_U}{\lambda}}\,\|w_{1:t}\|_2\Big)\sigma^a_t(z).
```
Points to check when writing this up:

- $\kappa_U$ is the curvature constant over the range of the **full** logit $\hat o+\Delta_a$, i.e. it is set by $2(B_g+B_a)+\max w$, not by $a$ alone.
- $G_t\succeq\kappa_U^{-1}V_t$ needs the fitted logit bounded, i.e. a norm-constrained or projected estimator (Pásztor et al. use a projected $\theta^P_t$).
- The stochastic term inherits the gap noted in Sec. 1.4.
- The offset $\hat o$ may be refit at any time; $w_i$ is then the *current* band at the past pair $z_i$.

Consequence with max-variance sampling in a batch of $N$ pairs and a uniform band $w\le\epsilon_{\rm off}$: $\sigma^a_N(z)\le C_r\sqrt{\gamma^a_N/N}$, so the new term is
```latex
\tfrac14C_r\sqrt{\tfrac{\kappa_r}{\lambda}}\ \epsilon_{\rm off}\sqrt{\gamma^a_N}\ =:\ c_\kappa\,\epsilon_{\rm off}\sqrt{\gamma^a_N},\qquad C_r=\sqrt{\tfrac{8}{\log(1+4(\lambda\kappa_r)^{-1})}},
```
a **non-vanishing floor**, the logistic analogue of Bogunovic–Krause's $\epsilon\sqrt{(2+\lambda^{-1})\gamma}$. For large $\lambda\kappa_r$, $c_\kappa\approx\kappa_r/(2\sqrt2)$.

### 9.2 (a) Adaptive or two-phase?

Three levels of adaptivity, with different answers.

1. **Two-phase (A1): closes.** Phase 1 learns $h$ (C&G Thm 2, union over $m$) and $g$; this fixes $\hat o$ and a band $w$. Conditional on phase-1 data, phase 2 is MR-LPF on $\mathbb k_a$ with a fixed deterministic offset perturbation. Jobs: C&G Thm 2 for $h$; grey-box Lemma 7.1 (structure) for the band of $g\circ h$; Kayal Thm 4.7 + Sec. 9.1 for $a$; Bogunovic–Krause proof of Thm 2 (episode-end width, elimination with inflated width) for the round analysis; Kayal Eqs. (20)–(21), (27)–(28), Lemma B.2 for the rest. The only new proof is Sec. 9.1.

2. **Round-adaptive (batched) three-action algorithm: should close at the same rate.** The information flow is one-directional: $\hat o$ depends on simulation and outcome-comparison data only, never on design labels. Kayal's independence hypothesis concerns only the design pairs versus the *same round's* design labels. So in each round $r$: (i) simulate and ask outcome comparisons until the band on $\mathcal M_r\times\mathcal M_r$ is at most $\epsilon_r$; (ii) ask $N_r$ max-variance design comparisons on $\mathcal M_r$; (iii) fit $a$ with the current $\hat o$ and eliminate with the inflated width. Simulations and outcome queries may depend on earlier rounds' design labels through $\mathcal M_r$ without breaking anything. Union bound over $R=O(\log\log T)$ rounds. This is adaptive between rounds, which is all MR-LPF itself is.

3. **Fully sequential PM-PBO as specified (per-step cost-weighted choice, optimistic pair $(x_t,\hat x_t)$): does not close at Kayal's rate.** Pairs chosen from label-dependent optimistic scores violate Theorem 4.7's hypothesis. It should close at the weaker Pásztor rate: Pásztor Thm 2 / Cor. 5 is anytime and uniform, and the bias term of Sec. 9.1 is deterministic, so it adds to the gradient-space bound (their Lemma 8) and passes through Lemma 12 unchanged. Price: $\beta_a\sim\sqrt{\kappa_U(\gamma^a+\log(1/\delta))}$, i.e. an extra $\sqrt{\gamma^a}$ and global $\kappa_U$ in the leading term (their $C_3=(8+2\kappa)$). Alternative: Xu's likelihood-ratio set with radius $\beta_1+2\sum w$ (Sec. 2.5), giving $N_D^{-1/4}$.

**Where the real gap is.** Not the confidence set; the **amplification**. In every route the offset error at the queried design pairs must be of order $N_D^{-1/2}$ to cost nothing, equivalently the band enters the final bound multiplied by $\sqrt{\gamma^a}$. An adaptive algorithm therefore needs a gating rule: ask a design comparison only when $\sum_{i\le n_D}w_i^2$ (current bands at past design pairs) is below a constant; otherwise simulate or ask an outcome comparison at the past pair with the largest band. The cost-per-uncertainty rule in the proposal does not enforce this.

**Recommended route.** Prove the two-phase theorem first (level 1), state the round-adaptive algorithm as the main algorithm (level 2) with the same lemma applied per round, and present fully sequential PM-PBO as the practical variant with either the Pásztor-rate guarantee or none.

### 9.3 (b) Likely shape of the three-term bound

**Kayal-style analysis (two-phase or round-adaptive), utility units, after burn-in:**
```latex
U(x^\star)-U(\hat x)\ \lesssim\ \underbrace{\big(1+c_\kappa\sqrt{\gamma^a_{N_D}}\big)}_{\text{amplification}}\Big[L\,\beta_h\sqrt{\tfrac{m\,\gamma^x_{N_S}}{N_S}}+\beta_g\sqrt{\tfrac{\gamma^y_{N_O}}{N_O}}\Big]+\beta_a\sqrt{\tfrac{R\,\gamma^a_{N_D}}{N_D}} .
```
- Exponents: $-\tfrac12$ in all three sample sizes.
- $\beta_h=B_h+R_{\rm noise}\sqrt{2(\gamma^x+1+\ln(m/\delta))}$ (C&G; adaptive, no discretization), so the simulation term is $\sim L\sqrt m\,\gamma^x/\sqrt{N_S}$; or $\sqrt{\log(|\mathcal X_{\rm net}|/\delta)}$ in place of $\sqrt{\gamma^x}$ with non-adaptive max-variance simulation and a fixed-design bound.
- $\beta_a=B_a+\sqrt{(\kappa_r/\lambda)\log(2R\,|\text{net}|/\delta)}$ with $\kappa_r=6$ for $r\ge2$. Global $\kappa_U$ appears only in the burn-in $T_0$ and in the phase-1 accuracy requirement $c_{\kappa_U}\epsilon_{\rm off}\sqrt{\gamma^a_{N_1}}\lesssim\tfrac18$ needed for the $[\tfrac14,\tfrac34]$ argument.
- $\beta_g$: Kayal's $\kappa$-removal works by restricting later comparisons to near-ties. Outcome comparisons spread over $\mathcal Y$ in an exploration phase do not have that property, so expect $\beta_g\sim B_g+\sqrt{(\kappa_g/\lambda)\log(\cdot)}$ with **global** $\kappa_g\approx e^{2B_g}$, unless outcome queries are confined to the outcome image of the active set.
- Converting Kayal's probability-gap guarantee to utility gap costs a factor $\le16/3$ inside $\mathcal M_r$ after burn-in, and up to $\kappa$ before.
- The proposal's target is additive. This bound is not: the first two terms carry $\sqrt{\gamma^a_{N_D}}$. Human effort for accuracy $\varepsilon$: $N_D\sim\beta_a^2\gamma^a/\varepsilon^2$ and $N_O\sim\beta_g^2\gamma^y\gamma^a/\varepsilon^2$ — a **product** of the two complexities, still free of $d$. For SE kernels the factor is polylogarithmic; for Matérn it is polynomial.
- Whether the amplification is necessary is open. Evidence for: Lattimore et al.'s $\epsilon\sqrt d$ lower bound for unstructured linear misspecification. Evidence against: our offset error is a smooth function known up to a computable band. Bogunovic–Krause's lower bound shows only $\Omega(\epsilon T)$.
- T3 recovery: $m=0$ gives Kayal's Corollary 4.4. $a=0$ removes the last term and the amplification (no design comparisons).

**Pásztor-style (fully sequential):** same structure with $\beta_a\sim\sqrt{\kappa_U(\gamma^a+\log(1/\delta))}$ and a $\kappa_U$ prefactor, i.e. design term $\sim\kappa_U^{3/2}\gamma^a/\sqrt{N_D}$.

**Xu-style:** widths $\propto\kappa\,(t\log\mathcal N)^{1/4}\sigma_t$, so preference terms decay as $N_O^{-1/4}$ and $N_D^{-1/4}$:
```latex
U(x^\star)-U(\hat x)\lesssim L\beta_h\sqrt{\tfrac{m\gamma^x_{N_S}}{N_S}}+\kappa_g\Big(\tfrac{\log\mathcal N_g}{N_O}\Big)^{1/4}\sqrt{\gamma^{y,ff'}_{N_O}}+\kappa_U\Big(\tfrac{\log\mathcal N_a}{N_D}\Big)^{1/4}\sqrt{\gamma^{a,ff'}_{N_D}}+\kappa_U\sqrt{\tfrac{\gamma^a_{N_D}}{N_D}\textstyle\sum_iw_i},
```
with $\kappa$ in every leading preference term, covering numbers of RKHS balls instead of $\log|\mathcal X|$, and the additive-kernel information gain $\gamma^{ff'}$. Fully adaptive and continuous-domain, but sample complexity $\varepsilon^{-4}$ instead of $\varepsilon^{-2}$.

**GINOP-style:** $\gamma^a\sqrt{1/N_D}$ with $\kappa$ lower-order, fully adaptive; tolerates only $\sum_iw_i=O(\gamma^a)$, the strictest offset requirement of the three.

### 9.4 (c) Conflicts between the proposal and what these papers need

1. **Finite design set vs compact $\mathcal X\subset\mathbb R^d$ with large $d$.** Kayal's multiplier has $\log|\mathcal X|$. A net of $\mathcal X$ puts $d\log(1/\eta)$ inside $\beta_a^2$, so $N_D$ would grow linearly with $d$ — against the headline claim. It is avoidable only if the union bound is taken over a net of the $d_a$ coordinates that $k_a$ acts on, which requires those coordinates to be **known** (a kernel defined on a known low-dimensional feature map). If the active subspace of $a$ is unknown, use the uniform Pásztor bound and pay $\sqrt{\gamma^a}$ instead.
2. **Independence.** Kayal Thm 4.7 needs design pairs independent of the labels used in the fit. The per-step three-action rule with optimistic pair $(x_t,\hat x_t)$ violates this. Batched rounds are required for the near-optimal rate (Sec. 9.2).
3. **Additive target shape.** The $\sqrt{\gamma^a}$ amplification (Sec. 9.3) contradicts "bound regret by the sum of the three widths". C1 survives qualitatively ($d$-free human effort) but as a product $\gamma^y\gamma^a$, not a sum.
4. **$\kappa$ is governed by the range of $U$**, i.e. $B_g+B_a$, for the design-comparison model, not by $a$. And Kayal's "$\kappa$-free" bound holds only for $T\ge T_0(\kappa)$, with $T_0$ polynomial in $\kappa$. Planned budgets (100–200 comparisons) are below any reasonable $T_0$ unless utilities are scaled so that $\kappa$ is small. The theory and the experiments will be in different regimes; say so.
5. **Regret units.** Kayal: preference-probability gap. Xu, Ben Yahmed, proposal: utility gap. "Follow Kayal's regret definitions" and "$r=U(x^\star)-U(\hat x)$" are not the same; a conversion constant is needed.
6. **Pair kernels.** Kayal/Pásztor use the dueling kernel $k(x_1,x_2)+k(x_1',x_2')-k(x_1,x_2')-k(x_1',x_2)$ with regularizer $\lambda\kappa$ in $\sigma$ and $\Gamma$. Xu use the additive kernel $k(x,\bar x)+k(x',\bar x')$ with radius $2B$. Information gains are not interchangeable between the two templates.
7. **Grey-box assumptions.** Xu et al. assume each black box is scalar-observed with sub-Gaussian noise at chosen inputs and Lipschitz in the **1-norm**. Our outer function is comparison-observed. Lemma 7.1 is a template for the algebra only. The proposal's $\sqrt m$ needs 2-norm Lipschitz; with 1-norm it is $m$.
8. **Noise-free cascaded bandits** assume noise-free observations of all intermediate outputs; not our setting. MCBO needs Lipschitz posterior mean/std and gives $\beta^N$.
9. **$g$ must be controlled at predicted outcomes.** Outcome comparisons at unsimulated vectors are fine, but $g$'s band must hold uniformly over $\mathcal Y$ (or a net), and predicted vectors must stay in $\mathcal Y$.
10. **BOPE's model is probit**, with constant-rate errors in its main experiments. "Bradley–Terry, as in prior work (… BOPE)" should be reworded. BOPE venue: AISTATS 2022.
11. **Astudillo & Frazier 2020** use a parametric utility with a prior and random attribute-pair queries; describe accordingly.
12. **Kayal Matérn discrepancy** not found in the arXiv or PMLR versions (Sec. 1.8).
13. **Kayal's proof of Theorem 4.7** has an apparent gap in the stochastic term, and Lemma B.1 has sign/union typos (Sec. 1.4). Decide whether to cite the theorem as a black box or re-prove.
14. **Xu's Lemma 3.5 constant** is printed with an inverted prefactor (Sec. 2.3).
15. **Ben Yahmed et al.** contains no lower bound; the proposal's "possible lower-bound techniques for our separation result" should point to a Scarlett-style Fano construction instead (Sec. 8).

### 9.5 Open items for the proof-writer

- Prove Sec. 9.1 rigorously, including the projected estimator and the stochastic-term step.
- Decide the known-active-coordinates assumption for $k_a$ (conflict 1).
- Decide whether to chase a sharper argument removing the $\sqrt{\gamma^a}$ amplification, or to state the product form and discuss it.
- Verify before citing: Scarlett et al. 2017 (exact lower bounds), Li–Zhao–Gu 2024 ($\Omega(d\sqrt T)$), Bakhtiari et al. 2025 (Prop. 22, Thm 2), Vakili et al. 2021 (information-gain rates), Whitehouse et al. 2023 (Cor. 1), Lattimore et al. 2020 rendered numbering, POP-BO oral status, grey-box paper venue.
