# Referee checks (note 09): information-gain inequalities and recomputed constants. Tiny runs.
import numpy as np
rng = np.random.default_rng(1)
def rbf(A, B, ell=0.5): 
    d2 = ((A[:, None, :] - B[None, :, :])**2).sum(-1); return np.exp(-d2/(2*ell**2))
def lin(A, B): return A @ B.T
def mat52(A, B, ell=0.5):
    r = np.sqrt(((A[:, None, :] - B[None, :, :])**2).sum(-1))/ell
    return (1+np.sqrt(5)*r+5*r*r/3)*np.exp(-np.sqrt(5)*r)
def ld(M, tau): return np.linalg.slogdet(np.eye(len(M)) + M/tau)[1]
worst1 = -np.inf; worst2 = -np.inf; worst3 = -np.inf; ntest = 0
for trial in range(3000):
    n = rng.integers(1, 25); p = rng.integers(1, 4); q = rng.integers(1, 4)
    tau = float(np.exp(rng.uniform(-4, 3)))
    ky = [rbf, lin, mat52][trial % 3]; ka = [mat52, rbf, lin][(trial//3) % 3]
    scale = rng.choice([0.05, 0.3, 1.0])
    P = rng.uniform(-1, 1, (n, p))*scale/np.sqrt(p); Q = rng.uniform(-1, 1, (n, p))*scale/np.sqrt(p)
    if rng.random() < 0.3: Q[: n//2] = P[: n//2] + 1e-3*rng.normal(size=(n//2, p))  # near-ties
    if rng.random() < 0.3: P[n//2:] = P[0]; Q[n//2:] = Q[0]                        # repeats
    Z = np.vstack([P, Q]); K2 = ky(Z, Z); D = np.hstack([np.eye(n), -np.eye(n)])
    Kd = D @ K2 @ D.T
    # Lemma 2.3: logdet(I + Kd/tau) <= logdet(I_2n + 2 K2/tau)
    worst1 = max(worst1, ld(Kd, tau) - ld(2*K2, tau))
    # Lemma 2.4: mixed features; the first nO are outcome duels (a-part zero)
    nO = rng.integers(0, n+1)
    XA = rng.uniform(-1, 1, (n, q))/np.sqrt(q); XB = rng.uniform(-1, 1, (n, q))/np.sqrt(q)
    Za = np.vstack([XA, XB]); Ba = D @ ka(Za, Za) @ D.T
    mask = np.zeros(n); mask[nO:] = 1; Ba = Ba*np.outer(mask, mask)
    lhs = ld(Kd + Ba, tau); rhs = ld(Kd, tau) + ld(Ba[nO:, nO:], tau)
    worst2 = max(worst2, lhs - rhs)
    # Lemma A.6(b) decomposition: logdet V_n - logdet V_nO = logdet(I + K_post/tau), two branches
    # work in explicit finite-dim features for the linear/linear case only
    ntest += 1
print(f"[IG] {ntest} random instances: max(LHS-RHS) Lemma dueling-ig = {worst1:.3e} (<=0 required); "
      f"Lemma mixed-ig = {worst2:.3e} (<=0 required)")

# tightness of Lemma dueling-ig: how much is lost by (tau,n)->(tau/2,2n)? linear kernel, p dims
for p in [2, 5]:
    for n in [50, 500, 5000]:
        tau = 4.0
        A = rng.normal(size=(n, p)); A /= np.maximum(1, np.linalg.norm(A, axis=1))[:, None]
        Bm = -A   # antipodal pairs: dueling feature 2a, the most informative duels
        Z = np.vstack([A, Bm]); D = np.hstack([np.eye(n), -np.eye(n)])
        G = 0.5*np.linalg.slogdet(np.eye(p) + (2*A).T @ (2*A)/tau)[1]
        g = 0.5*np.linalg.slogdet(np.eye(p) + 2*Z.T @ Z/tau)[1]
        print(f"   linear p={p} n={n}: dueling IG (antipodal) {G:.3f} <= gamma_(tau/2)(2n)-type bound {g:.3f}")

# ---- constants ----
kap = lambda s: 2 + np.exp(s) + np.exp(-s)
print(f"[const] kappa(0)={kap(0):.4f} kappa(1)={kap(1):.4f} kappa(1.25)={kap(1.25):.4f} kappa(1.3)={kap(1.3):.4f} "
      f"kappa(5)={kap(5):.1f}")
u = np.linspace(-10, 10, 2000001); mu = 1/(1+np.exp(-u)); mdd = mu*(1-mu)*(1-2*mu)
print(f"[const] sup|mu''| = {np.abs(mdd).max():.6f} vs 1/(6 sqrt3) = {1/(6*np.sqrt(3)):.6f}; 1/(12 sqrt3)={1/(12*np.sqrt(3)):.5f} <= 1/20")
c = lambda a, tau: a/np.log(1+a/tau)
for tau in [0.1, 1, 4, 5.94, 6, 50]:
    assert c(8, tau) <= tau+4+1e-12 and c(4, tau) <= tau+2+1e-12 and 1 <= c(4, tau)/tau <= 1+2/tau+1e-12
print(f"[const] c_8(4)={c(8,4):.3f} c_8(5.94)={c(8,5.94):.3f} c_8(6)={c(8,6):.3f} (<10: {c(8,6)<10}); c_4(6)={c(4,6):.3f}; "
      f"Kayal C^2=8/log(1+4/6)={8/np.log(1+4/6):.3f} = 2 c_4(6) = {2*c(4,6):.3f}")
# Kayal-vs-T1' multiplier claim: (kappa_R/2) log(8R|X|^2/delta) <= 6 log(2R|X|/delta)
bad = 0
for R in [2, 3, 5]:
    for X in [2, 10, 1000]:
        for dl in [0.999, 0.1, 1e-3]:
            bad += (5.94/2*np.log(8*R*X*X/dl) > 6*np.log(2*R*X/dl))
print(f"[const] T3(b) multiplier inequality violated in {bad} of 27 grid points")
# Kayal Thm 4.1 multiplier vs union over ORDERED pairs with Thm 4.7's beta: 
# need 0.5*sqrt(2 kap/lam * log(2 R X^2/delta)) <= sqrt(kap/lam * log(2 R X/delta))  <=> delta <= 2R
bad = 0
for R in [1, 2, 5]:
    for X in [2, 10, 1000]:
        for dl in [0.999, 0.1, 1e-3]:
            bad += (0.5*np.sqrt(2*np.log(2*R*X*X/dl)) > np.sqrt(np.log(2*R*X/dl)) + 1e-12)
print(f"[const] Kayal Thm4.1 multiplier too small for a union over R|X|^2 ordered pairs in {bad} of 27 grid points (0 => alleged flaw (3) is NOT a flaw)")

# ---- how large is the burn-in / C1(a)? linear kernels, dimension p_tot = m + d_a ----
def Glin(n, p, tau):      # Gamma^k_tau(n) <= gamma_{tau/2}(2n) <= (p/2) log(1 + 2n/(p tau/2))
    return 0.5*p*np.log(1 + 4*n/(p*tau))
def burnin(Bg, Ba, m, da, lam=1.0, delta=0.1, R=2):
    B = np.hypot(Bg, Ba); k1 = kap(2*(Bg+Ba)); tau = k1*lam; n = 10.0
    for _ in range(200):
        G1 = Glin(n, m, tau) + Glin(n, da, tau)
        beta = 2*B + np.sqrt(k1/lam)*np.sqrt(2*np.log(2*R/delta) + 2*G1)   # nO_1 = 0
        n_new = 32*c(8, tau)*beta**2*G1
        if abs(n_new-n) < 1e-6*n: break
        n = n_new
    wmax = 1/(2*(2+np.sqrt(2*k1*c(8, tau)*G1/lam)))
    return n, k1, wmax
def c1a(B, m, da, eps, delta=0.1):
    n = 10.0
    for _ in range(200):
        G = Glin(n, m, 4.0) + Glin(n, da, 4.0)
        n_new = 320/eps**2*(2*B+np.sqrt(12*np.log(4/delta)+12*G))**2*G
        if abs(n_new-n) < 1e-6*n: break
        n = n_new
    return n, G
print("[burn-in] Prop 4.2 round-1 length nD_1 (lambda=1, delta=0.1, R=2, linear k_y (m) and k_a (d_a)):")
for (Bg, Ba) in [(0.05, 0.05), (0.25, 0.25), (0.5, 0.5), (1.25, 1.25)]:
    for (m, da) in [(1, 1), (2, 2), (3, 6)]:
        n, k1, wmax = burnin(Bg, Ba, m, da)
        print(f"   Bg=Ba={Bg:<5} m={m} d_a={da}: kappa_1={k1:9.2f}  nD_1 >= {n:12.3e}   and need wbar+ <= {wmax:.2e}")
print("[C1(a)] refinement-round ND for accuracy eps (B=0.35):")
for eps in [1.0, 0.5, 0.1]:
    n, G = c1a(0.35, 2, 2, eps); print(f"   m=d_a=2 eps={eps}: ND >= {n:.3e} (G={G:.1f})")
