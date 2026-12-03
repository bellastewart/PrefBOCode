# Referee check, round 2 (note 11): Algorithm 1 with OPTION (A) end to end -- the data-dependent rule that
# picks, from features only, between (unconstrained fit, pointwise multiplier beta^P) and (constrained fit,
# uniform multiplier beta^U).  Same 4-dim linear toy as r09_alg_T1.py (m = d_a = 2), revised constants
# (log(4R/delta) in rho_r, log(8R|Xc|^2/delta) in beta^P, zeta_r).
import numpy as np, time
from scipy.special import expit
from r09_alg_T1 import greedy, fit, kap, c_a

def run(seed, nrep, Bg, Ba, eps_h, nO, nD, nX=10, lam=1.0, delta=0.1, d1_test=0.1, verbose=True):
    R = len(nD); rng = np.random.default_rng(seed)
    X = rng.normal(size=(nX, 2)); X /= np.maximum(1, np.linalg.norm(X, axis=1))[:, None]/rng.uniform(0.3, 1, nX)[:, None]
    X /= np.maximum(1, np.linalg.norm(X, axis=1))[:, None]
    Hm = rng.normal(size=(2, 2)); Hm /= np.linalg.norm(Hm, 2)*1.05; h = X @ Hm.T
    eta = rng.normal(size=(nX, 2)); eta *= eps_h/np.linalg.norm(eta, axis=1)[:, None]
    hh = h + eta; hh /= np.maximum(1, np.linalg.norm(hh, axis=1))[:, None]
    tg = rng.normal(size=2); tg *= 0.9*Bg/np.linalg.norm(tg); ta = rng.normal(size=2); ta *= 0.9*Ba/np.linalg.norm(ta)
    th_star = np.concatenate([tg, ta]); L = Bg; wbar = 2*L*eps_h; B = np.hypot(Bg, Ba)
    U = h @ tg + X @ ta; xs = int(np.argmax(U))
    I, J = np.meshgrid(np.arange(nX), np.arange(nX), indexing='ij'); I = I.ravel(); J = J.ravel()
    PsiD = np.hstack([hh[I] - hh[J], X[I] - X[J]]); PsiO = np.hstack([hh[I] - hh[J], np.zeros((nX*nX, 2))])
    pD = expit(U[I] - U[J]); pO = expit((hh[I] - hh[J]) @ tg)
    assert np.abs((U[I] - U[J]) - PsiD @ th_star).max() <= wbar + 1e-12
    cache = {}
    def design(r, act):
        key = (r, tuple(act))
        if key in cache: return cache[key]
        s_r = 2*(Bg+Ba) if r == 1 else 1 + wbar + 2*min(Bg, Ba)*(nO[r-1] > 0)
        k_r = kap(s_r) if r == 1 else kap(s_r + 0.25); tau = k_r*lam
        idx = np.where(np.isin(I, act) & np.isin(J, act))[0]
        Vinv = np.eye(4)/tau
        cO, Vinv, _ = greedy(PsiO[idx], nO[r-1], Vinv, tau); cD, Vinv, _ = greedy(PsiD[idx], nD[r-1], Vinv, tau)
        Gam = -0.5*np.linalg.slogdet(Vinv*tau)[1]
        sig = np.sqrt(np.maximum(tau*np.einsum('id,de,ie->i', PsiD, Vinv, PsiD), 0)); sbar = sig[idx].max()
        F = np.vstack([PsiO[idx][cO > 0], PsiD[idx][cD > 0]]); n = np.concatenate([cO[cO > 0], cD[cD > 0]]).astype(float)
        p = np.concatenate([pO[idx][cO > 0], pD[idx][cD > 0]])
        smax = np.sqrt(tau*np.einsum('id,de,ie->i', F, Vinv, F)).max()
        # ---- everything below is computed from FEATURES ONLY (no labels) ----
        rho = 0.5*np.sqrt(2*np.log(4*R/delta) + 2*Gam) + 0.25*wbar*np.sqrt(nD[r-1]) + B*np.sqrt(lam/k_r)
        bU = 2*np.sqrt(k_r/lam)*rho
        zeta = k_r**1.5*rho**2/(20*np.sqrt(lam))*smax
        bP = B + np.sqrt(k_r/lam)*(np.sqrt(0.5*np.log(8*R*nX**2/delta)) + 0.25*wbar*np.sqrt(nD[r-1]) + zeta)
        bP1 = B + np.sqrt(k_r/lam)*(np.sqrt(0.5*np.log(2/d1_test)) + 0.25*wbar*np.sqrt(nD[r-1]) + zeta)  # single-pair level
        LOC = 2*np.sqrt(k_r/lam)*rho*smax
        useP = (r >= 2) and (LOC <= 0.25) and (bP <= bU)
        if LOC <= 0.25: assert zeta <= k_r*rho/160 + 1e-12
        out = dict(s=s_r, k=k_r, Vinv=Vinv, Gam=Gam, sig=sig, sbar=sbar, F=F, n=n, p=p, idx=idx, rho=rho, bU=bU, bP=bP,
                   bP1=bP1, zeta=zeta, LOC=LOC, useP=useP, beta=bP if useP else bU)
        cache[key] = out; return out
    d1 = design(1, np.arange(nX)); BI = 2*d1['beta']*d1['sbar'] + 2*wbar
    rngr = np.random.default_rng(50_000 + seed)
    st = dict(xstar=0, x2=0, regok=0, noBIok=0, nonempty=0, ratio=[[] for _ in range(R)], cov=np.zeros(R), useP=np.zeros(R),
              om0=np.zeros(R), reg=[], bound=[], viol1=0, tot1=0, info=None, ran=np.zeros(R))
    pairviol = np.zeros(nX*nX); paircnt = np.zeros(nX*nX)
    for rep in range(nrep):
        act = np.arange(nX); ok = True
        for r in range(1, R+1):
            D = design(r, act); st['ran'][r-1] += 1; st['useP'][r-1] += D['useP']
            if r == R and st['info'] is None: st['info'] = (D['LOC'], D['zeta'], D['bP'], D['bU'], D['rho'], D['k'])
            s = rngr.binomial(D['n'].astype(int), D['p']).astype(float)
            if D['useP']: th, _ = fit(D['F'], D['n'], s, lam, 1e9, 1e9, None)             # unconstrained
            else:         th, _ = fit(D['F'], D['n'], s, lam, Bg, Ba, None if r == 1 else D['s'])
            noise = D['F'].T @ (s - D['n']*D['p'])
            st['om0'][r-1] += np.sqrt(noise @ D['Vinv'] @ noise) <= 0.5*np.sqrt(2*np.log(4*R/delta) + 2*D['Gam'])
            inM = np.isin(I, act) & np.isin(J, act) & (D['sig'] > 0)
            err = np.abs(PsiD @ (th - th_star)); ratio = (err[inM]/(D['beta']*D['sig'][inM])).max() if inM.any() else 0.0
            st['ratio'][r-1].append(ratio); st['cov'][r-1] += ratio <= 1
            if D['useP'] and r == R:                     # single-pair coverage at level d1_test (Lemma A.5(b) alone)
                v = err[inM] > D['bP1']*D['sig'][inM]; st['viol1'] += v.sum(); st['tot1'] += inM.sum()
                pairviol[inM] += v; paircnt[inM] += 1
            sc = (PsiD @ th + D['beta']*D['sig'] + wbar).reshape(nX, nX)
            act = np.array([x for x in act if np.all(sc[x, act] >= 0)])
            if r == 1: st['x2'] += xs in act
            ok &= xs in act
            if len(act) == 0: break
        st['nonempty'] += len(act) > 0; st['xstar'] += ok
        if len(act):
            reg = U[xs] - U[act].min(); st['reg'].append(reg)
            st['noBIok'] += reg <= 2*d1['beta']*d1['sbar'] + 2*wbar
            bd = 2*D['beta']*D['sbar'] + 2*wbar; st['bound'].append(bd); st['regok'] += reg <= bd
    if verbose:
        n = nrep; LOC, zeta, bP, bU, rho, k = st['info']
        worst_pair = (pairviol[paircnt >= 100]/paircnt[paircnt >= 100]).max() if (paircnt >= 100).any() else float('nan')
        print(f"  inst {seed}: R={R} nO={nO} nD={nD} wbar={wbar:.4f}  BI lhs={BI:.3f} ({'holds' if BI<=1 else 'FAILS'}); "
              f"last round: kappa={k:.2f} rho={rho:.2f} LOC lhs={LOC:.3f} zeta={zeta:.3f} (kappa*rho/160={k*rho/160:.3f}) beta^P={bP:.2f} beta^U={bU:.2f}")
        print(f"    P-branch chosen per round: {np.round(st['useP']/np.maximum(st['ran'],1),2)}; P(Omega_0) per round {np.round(st['om0']/np.maximum(st['ran'],1),3)}; "
              f"(c_r) valid on all active pairs per round {np.round(st['cov']/np.maximum(st['ran'],1),4)}; worst err/(beta sigma) per round "
              f"{[round(float(np.max(x)),3) if len(x) else None for x in st['ratio']]}")
        print(f"    M_(R+1) nonempty {st['nonempty']}/{n}; x* in M_2 {st['x2']}/{n}; x* in M_(R+1) {st['xstar']}/{n}; "
              f"regret<=2beta_1 sbar_1+2wbar {st['noBIok']}/{n}; regret<=2beta_R sbar_R+2wbar {st['regok']}/{n} "
              f"(max regret {np.max(st['reg']):.4f}, mean bound {np.mean(st['bound']):.3f})")
        if st['tot1']:
            print(f"    single-pair test of Lemma A.5(b) at delta_1={d1_test}: violation freq {st['viol1']/st['tot1']:.4f} overall, "
                  f"worst pair {worst_pair:.4f} (must be <= {d1_test} + delta/(4R))")
    return st

if __name__ == "__main__":
    t0 = time.time()
    print("== A. long rounds (BI and LOC hold): P-branch expected in round 2; design-only refinement")
    for i in range(4): run(i, 400, 0.3, 0.3, 0.002, nO=[0, 0], nD=[120000, 60000])
    print("== B. mixed outcome+design rounds, larger misspecification")
    for i in range(3): run(100+i, 400, 0.3, 0.3, 0.004, nO=[40000, 30000], nD=[100000, 40000])
    print("== C. three rounds, middle round too short for LOC (branch switches between rounds)")
    for i in range(3): run(200+i, 400, 0.3, 0.3, 0.002, nO=[0, 0, 0], nD=[120000, 3000, 80000])
    print("== D. no burn-in, short rounds (theorem part (ii) only): nonemptiness, x* in M_2, no-burn-in bound")
    for i in range(3): run(300+i, 400, 0.3, 0.3, 0.01, nO=[20, 0], nD=[60, 100])
    for i in range(2): run(310+i, 400, 1.5, 1.5, 0.01, nO=[20, 0], nD=[60, 100])
    print("== E. many near-ties: 30 candidates in a small cluster (stress the pointwise union over |Xc|^2 pairs)")
    for i in range(2): run(400+i, 300, 0.3, 0.3, 0.002, nO=[0, 0], nD=[150000, 80000], nX=30)
    print(f"total {time.time()-t0:.0f}s")
