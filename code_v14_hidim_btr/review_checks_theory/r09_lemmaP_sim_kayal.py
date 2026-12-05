# Referee checks (note 09): (1) new Lemma A.5 (pointwise, unconstrained MLE, logit misspecification)
# on random instances; (2) simulation band Lemma A.3; (3) Kayal et al. Thm 4.7 as stated: counterexample
# at small lambda, re-derived independently (exact MLE, exact binomial sampling).
import numpy as np
from scipy.special import expit
from scipy.optimize import brentq
from scipy.stats import norm
kap = lambda s: 2 + np.exp(s) + np.exp(-s)

def newton(F, n, s, lam):
    th = np.zeros(F.shape[1])
    for _ in range(200):
        z = F @ th; g = F.T @ (n*expit(z) - s) + lam*th
        H = (F*(n*expit(z)*(1-expit(z)))[:, None]).T @ F + lam*np.eye(len(th))
        st = np.linalg.solve(H, g); th -= st
        if np.abs(st).max() < 1e-13: break
    return th

def lemmaP(seed, d, K, nper, s, wmax, lam=1.0, d0=0.0125, d1=1e-3, nrep=400, npsi=40):
    rng = np.random.default_rng(seed)
    F = rng.normal(size=(K, d)); F *= (np.sqrt(8)*rng.uniform(0.2, 1, K)/np.linalg.norm(F, axis=1))[:, None]
    th = rng.normal(size=d); u = F @ th; th *= s/np.abs(u).max(); u = F @ th; B = np.linalg.norm(th)
    n = np.full(K, float(nper)); N = n.sum()
    e = rng.uniform(-wmax, wmax, K)                      # logit misspecification, |e_i| <= w_i = wmax
    p = expit(u + e); b = p - expit(u); w2 = wmax*np.sqrt(N)
    kappa = kap(s + 0.25); tau = kappa*lam
    V = tau*np.eye(d) + (F*n[:, None]).T @ F; Vinv = np.linalg.inv(V)
    Gam = 0.5*(np.linalg.slogdet(V)[1] - d*np.log(tau))
    rho = 0.5*np.sqrt(2*np.log(1/d0) + 2*Gam) + 0.25*w2 + B*np.sqrt(lam/kappa)
    sig = lambda P: np.sqrt(tau*np.einsum('id,de,ie->i', P, Vinv, P))
    smax = sig(F).max(); loc = 2*np.sqrt(kappa/lam)*rho*smax
    H = lam*np.eye(d) + (F*(n*expit(u)*(1-expit(u)))[:, None]).T @ F; Hinv = np.linalg.inv(H)
    Psi = rng.normal(size=(npsi, d)); Psi[:K//2] = F[:K//2] - F[K//2:2*(K//2)][:len(F[:K//2])] if K >= 2 else Psi[:K//2]
    sp = sig(Psi)
    mult = B + np.sqrt(kappa/lam)*(np.sqrt(0.5*np.log(2/d1)) + 0.25*w2) + kappa**2*rho**2/(20*lam)*smax
    mult1 = B + np.sqrt(kappa/lam)*(np.sqrt(0.5*np.log(2/d1)) + 0.25*w2)          # without second-order term
    res = dict(om0=0, a1=0, a2=0, so=0, cov=0, cov1=0, tot=0, r=[], so_ratio=[])
    for _ in range(nrep):
        sc = rng.binomial(n.astype(int), p).astype(float)
        that = newton(F, n, sc, lam); D = that - th
        noise = F.T @ (sc - n*p); xi = noise + F.T @ (n*b) - lam*th
        om0 = np.sqrt(noise @ Vinv @ noise) <= 0.5*np.sqrt(2*np.log(1/d0) + 2*Gam)
        res['om0'] += om0
        if not om0: continue
        res['a1'] += np.sqrt(D @ V @ D) <= kappa*rho + 1e-9
        res['a2'] += np.abs(F @ D).max() <= np.sqrt(kappa/lam)*rho*smax + 1e-12
        so = np.abs(Psi @ D - Psi @ Hinv @ xi); bd = kappa**2*rho**2/(20*lam)*smax*sp
        res['so'] += np.all(so <= bd + 1e-12); res['so_ratio'].append((so/bd).max())
        r = np.abs(Psi @ D)/sp
        res['cov'] += np.sum(r <= mult); res['cov1'] += np.sum(r <= mult1); res['tot'] += npsi; res['r'].append(r.max())
    k = res['om0']
    print(f"  d={d} K={K} N={int(N)} s={s} wbar*sqrt(N)={w2:.2f}: LOC lhs={loc:.3f} ({'ok' if loc<=0.25 else 'VIOLATED'}); P(Om0)={k/nrep:.3f}; "
          f"on Om0: (a) ||D||_V<=kappa*rho {res['a1']}/{k}, max|D_i| bound {res['a2']}/{k}; 2nd-order identity bound {res['so']}/{k} "
          f"(max ratio {np.max(res['so_ratio']):.2e}); (b) coverage {res['cov']/max(res['tot'],1):.5f} (need >= {1-d1}); "
          f"max |<D,psi>|/sigma = {np.max(res['r']):.2f} vs multiplier {mult:.2f} (first-order part {mult1:.2f})")

print("== 1. Lemma A.5 (lem:P) on random instances")
for i, (d, K, nper, s, w) in enumerate([(3, 12, 20000, 1.05, 0.0), (3, 12, 20000, 1.05, 2e-3), (5, 30, 20000, 1.05, 1e-3),
                                        (4, 20, 40000, 2.0, 1e-3), (6, 40, 30000, 0.5, 0.0), (3, 12, 300, 1.05, 0.0)]):
    lemmaP(i, d, K, nper, s, w)

print("== 2. Lemma A.3 (simulation band), RBF k_x on [0,1], max-variance design, m=2")
def band(seed, NS, lamS, sigS, Bh, delta=0.1, nrep=2000, ell=0.15):
    rng = np.random.default_rng(seed); grid = np.linspace(0, 1, 301)[:, None]
    k = lambda A, Bm: np.exp(-(A - Bm.T)**2/(2*ell**2))
    C = rng.uniform(0, 1, (8, 1)); Kc = k(C, C); hs = []
    for j in range(2):
        al = rng.normal(size=8); al *= Bh/np.sqrt(al @ Kc @ al); hs.append(al)       # ||h_j||_k = Bh exactly
    Xs = []; var = np.ones(len(grid))
    for t in range(NS):
        j = int(np.argmax(var)); Xs.append(grid[j])
        Xa = np.array(Xs); Ki = np.linalg.inv(k(Xa, Xa) + lamS*np.eye(len(Xa))); kg = k(grid, Xa)
        var = 1 - np.einsum('ij,jk,ik->i', kg, Ki, kg)
    sig = np.sqrt(np.maximum(var, 0)); gam = 0.5*np.linalg.slogdet(np.eye(NS) + k(Xa, Xa)/lamS)[1]
    beta = Bh + sigS/np.sqrt(lamS)*np.sqrt(2*np.log(2*2/delta) + 2*gam)
    assert sig.max()**2 <= 2*gam/(NS*np.log(1 + 1/lamS)) + 1e-12
    A = kg @ Ki; ok = 0; rmax = []
    for _ in range(nrep):
        good = True; rm = 0
        for al in hs:
            z = k(Xa, C) @ al + sigS*rng.normal(size=NS); r = np.abs(A @ z - k(grid, C) @ al)/(beta*sig); rm = max(rm, r.max())
        ok += rm <= 1; rmax.append(rm)
    print(f"  NS={NS} lamS={lamS} sigS={sigS} Bh={Bh}: beta_h={beta:.2f} sigbar={sig.max():.3f} (bound {np.sqrt(2*gam/(NS*np.log(1+1/lamS))):.3f}); "
          f"band holds uniformly in {ok/nrep:.4f} of runs (need >= {1-delta/2}); max ratio {np.max(rmax):.2f}")
for a in [(0, 20, 1.0, 0.1, 1.0), (1, 60, 0.1, 0.3, 1.0), (2, 40, 0.01, 0.05, 2.0), (3, 30, 1.0, 1.0, 0.0)]:
    band(*a)

print("== 3. Kayal et al. Thm 4.7 as stated (fixed design, unconstrained MLE, kappa and L from the true f)")
# f = 0 => kappa = 4, L = 1/4, any B >= 0 admissible; linear kernel on R^m; arms +-e_j/2 so each duel feature is e_j
# (k<=1); every duel asked once.  Test duel (x,-x), x = (r/2) 1/sqrt(m): feature (r/sqrt m) 1.
rng = np.random.default_rng(7); m = 400; nrep = 400000
print("  lam    M(lam)  B    delta   beta*sigma   P(|mu(h_t)-1/2| > beta*sigma)   normal approx")
for lam in [1.0, 0.3, 0.1, 0.03, 0.01, 1e-3]:
    M = brentq(lambda M: expit(-M) - lam*M, 0, 1e7)      # per-coordinate MLE is +-M: lam*M = 1 - mu(M)
    for B in [0.0, 0.5]:
        for r in [0.2]:
            sig = r*np.sqrt(4*lam/(1 + 4*lam))           # sigma_t(z)^2 = r^2 (1 - 1/(1+lam*kappa))
            S = 2*rng.binomial(m, 0.5, nrep) - m; ht = r/np.sqrt(m)*M*S
            for delta in [0.1, 0.01]:
                beta = 0.25*(B + 0.5*np.sqrt(2*4/lam*np.log(2/delta)))
                viol = np.mean(np.abs(expit(ht) - 0.5) > beta*sig)
                # normal approx on logit scale: |h_t| ~ r M |Z|, threshold on prob scale ~ r M |Z|/4
                na = 2*norm.sf(4*beta*sig/(r*M))
                print(f"  {lam:<6g} {M:<7.3f} {B:<4g} {delta:<7g} {beta*sig:<12.4f} {viol:<10.5f}{'  <-- exceeds delta' if viol > delta else '':<20s} {na:.5f}")
