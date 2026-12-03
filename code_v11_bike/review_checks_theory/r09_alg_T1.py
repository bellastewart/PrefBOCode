# Referee check (note 09): simulate Algorithm 1 (option U) on a small finite instance with linear
# k_y (m=2) and linear k_a (d_a=2); features live in R^4 so everything is explicit.
# hhat = Pi_Y(h + eta) with ||eta(x)|| <= eps_h (errors-in-variables), wbar = 2 L eps_h.
# Checks, per replication: noise event Omega_0; uniform width (c_r) over ALL pairs of Xc;
# x* never eliminated; final regret <= 2 beta_R sbar_R + 2 wbar; Lemma A.6 deterministic bounds.
import numpy as np, sys, time
from scipy.special import expit
from scipy.optimize import minimize
kap = lambda s: 2 + np.exp(s) + np.exp(-s)
c_a = lambda a, tau: a/np.log(1 + a/tau)

def greedy(cands, n, Vinv, tau):
    """max-variance sampling of n features from rows of cands; returns counts, Vinv, sum of selected variances"""
    cnt = np.zeros(len(cands), int); tot = 0.0
    for _ in range(n):
        var = tau*np.einsum('id,de,ie->i', cands, Vinv, cands)
        j = int(np.argmax(var)); tot += var[j]; cnt[j] += 1
        v = Vinv @ cands[j]; Vinv = Vinv - np.outer(v, v)/(1 + cands[j] @ v)
    return cnt, Vinv, tot

def fit(F, n, s, lam, Bg, Ba, slog):
    """constrained regularised logistic MLE: ||th_g||<=Bg, ||th_a||<=Ba, |F th|<=slog (None: no logit constraint)"""
    def loss(th):
        z = F @ th; return np.sum(n*np.logaddexp(0, z) - s*z) + 0.5*lam*th @ th
    def grad(th):
        z = F @ th; return F.T @ (n*expit(z) - s) + lam*th
    th = np.zeros(F.shape[1])
    for _ in range(100):                                   # Newton, unconstrained
        z = F @ th; g = grad(th); W = n*expit(z)*(1-expit(z))
        H = (F*W[:, None]).T @ F + lam*np.eye(len(th)); step = np.linalg.solve(H, g); th = th - step
        if np.abs(step).max() < 1e-12: break
    feas = (np.linalg.norm(th[:2]) <= Bg and np.linalg.norm(th[2:]) <= Ba and
            (slog is None or np.abs(F @ th).max() <= slog))
    if feas: return th, True
    cons = [{'type': 'ineq', 'fun': lambda t: Bg**2 - t[:2] @ t[:2]},
            {'type': 'ineq', 'fun': lambda t: Ba**2 - t[2:] @ t[2:]}]
    if slog is not None:
        cons += [{'type': 'ineq', 'fun': lambda t: slog - F @ t}, {'type': 'ineq', 'fun': lambda t: slog + F @ t}]
    x0 = th.copy(); x0[:2] *= min(1, 0.999*Bg/np.linalg.norm(x0[:2])); x0[2:] *= min(1, 0.999*Ba/np.linalg.norm(x0[2:]))
    sc = n.sum()                                           # rescale objective for SLSQP conditioning
    res = minimize(lambda t: loss(t)/sc, x0, jac=lambda t: grad(t)/sc, constraints=cons, method='SLSQP',
                   options={'ftol': 1e-15, 'maxiter': 500})
    return res.x, False

def run(seed_inst, nrep, Bg, Ba, eps_h, nO1, nD1, nO2, nD2, nX=10, lam=1.0, delta=0.1, R=2, verbose=True):
    rng = np.random.default_rng(seed_inst)
    X = rng.normal(size=(nX, 2)); X /= np.maximum(1, np.linalg.norm(X, axis=1))[:, None]/rng.uniform(0.3, 1, nX)[:, None]
    X /= np.maximum(1, np.linalg.norm(X, axis=1))[:, None]
    Hm = rng.normal(size=(2, 2)); Hm /= np.linalg.norm(Hm, 2)*1.05         # h(x)=Hm x, h(X) in unit ball Y
    h = X @ Hm.T
    eta = rng.normal(size=(nX, 2)); eta *= eps_h/np.linalg.norm(eta, axis=1)[:, None]
    hh = h + eta; hh /= np.maximum(1, np.linalg.norm(hh, axis=1))[:, None]  # projection onto Y (convex, c_Y=1)
    assert np.linalg.norm(hh - h, axis=1).max() <= eps_h + 1e-12
    tg = rng.normal(size=2); tg *= 0.9*Bg/np.linalg.norm(tg); ta = rng.normal(size=2); ta *= 0.9*Ba/np.linalg.norm(ta)
    th_star = np.concatenate([tg, ta]); L = Bg; wbar = 2*L*eps_h; B = np.hypot(Bg, Ba)
    U = h @ tg + X @ ta; xs = int(np.argmax(U))
    I, J = np.meshgrid(np.arange(nX), np.arange(nX), indexing='ij'); I = I.ravel(); J = J.ravel()
    PsiD = np.hstack([hh[I] - hh[J], X[I] - X[J]])           # learner's design features psihat(x,x')
    PsiO = np.hstack([hh[I] - hh[J], np.zeros((nX*nX, 2))])  # outcome features on predicted profiles
    pD = expit(U[I] - U[J]); pO = expit((hh[I] - hh[J]) @ tg) # true response probabilities
    e = (U[I] - U[J]) - PsiD @ th_star; assert np.abs(e).max() <= wbar + 1e-12
    cache = {}
    def design(r, act):
        key = (r, tuple(act))
        if key in cache: return cache[key]
        s_r = 2*(Bg+Ba) if r == 1 else 1 + wbar + 2*min(Bg, Ba)*(nO2 > 0)
        k_r = kap(s_r) if r == 1 else kap(s_r + 0.25); tau = k_r*lam
        nO, nD = (nO1, nD1) if r == 1 else (nO2, nD2)
        m = np.isin(I, act) & np.isin(J, act); idx = np.where(m)[0]
        Vinv = np.eye(4)/tau
        cO, Vinv, totO = greedy(PsiO[idx], nO, Vinv, tau)
        sO2 = (tau*np.einsum('id,de,ie->i', PsiO[idx], Vinv, PsiO[idx])).max() if nO > 0 else np.inf
        ldO = -np.linalg.slogdet(Vinv*tau)[1]
        cD, Vinv, totD = greedy(PsiD[idx], nD, Vinv, tau)
        ld = -np.linalg.slogdet(Vinv*tau)[1]; Gam = 0.5*ld
        sig = np.sqrt(np.maximum(tau*np.einsum('id,de,ie->i', PsiD, Vinv, PsiD), 0))
        sbar = sig[idx].max()
        beta = 2*B + np.sqrt(k_r/lam)*(np.sqrt(2*np.log(2*R/delta) + 2*Gam) + 0.5*wbar*np.sqrt(nD))
        # deterministic checks of Lemma A.2 / A.6 (elliptical potential, max-variance)
        assert totD <= c_a(8, tau)*(ld - ldO) + 1e-8 and sbar**2 <= totD/nD + 1e-12
        if nO > 0: assert totO <= c_a(4, tau)*ldO + 1e-8 and sO2 <= totO/nO + 1e-12
        assert sbar**2 <= c_a(8, tau)/nD*(ld - ldO) + 1e-12
        F = np.vstack([PsiO[idx][cO > 0], PsiD[idx][cD > 0]]); n = np.concatenate([cO[cO > 0], cD[cD > 0]]).astype(float)
        p = np.concatenate([pO[idx][cO > 0], pD[idx][cD > 0]])
        out = dict(s=s_r, k=k_r, tau=tau, Vinv=Vinv, Gam=Gam, sig=sig, sbar=sbar, beta=beta, F=F, n=n, p=p, idx=idx, nD=nD)
        cache[key] = out; return out
    d1 = design(1, np.arange(nX)); BI = 2*d1['beta']*d1['sbar'] + 2*wbar
    if verbose:
        print(f"  instance {seed_inst}: kappa_1={d1['k']:.2f} beta_1={d1['beta']:.2f} sbar_1={d1['sbar']:.4f} Gam_1={d1['Gam']:.2f} "
              f"wbar={wbar:.4f}  BI lhs={BI:.3f} ({'holds' if BI <= 1 else 'FAILS'})")
    rngr = np.random.default_rng(10_000 + seed_inst)
    st = dict(om0=[0, 0], cov=[0, 0], xstar=0, regok=0, ratio=[[], []], feas=[0, 0], m2=[], reg=[], bound=[], nrun=0, om0all=0)
    for rep in range(nrep):
        act = np.arange(nX); okall = True; om = True
        for r in (1, 2):
            D = design(r, act)
            s = rngr.binomial(D['n'].astype(int), D['p']).astype(float)
            th, feas = fit(D['F'], D['n'], s, lam, Bg, Ba, None if r == 1 else D['s'])
            st['feas'][r-1] += feas
            noise = D['F'].T @ (s - D['n']*D['p'])
            om0 = np.sqrt(noise @ D['Vinv'] @ noise) <= 0.5*np.sqrt(2*np.log(2*R/delta) + 2*D['Gam'])
            st['om0'][r-1] += om0; om &= bool(om0)
            err = np.abs(PsiD @ (th - th_star)); ratio = np.max(err[D['sig'] > 0]/(D['beta']*D['sig'][D['sig'] > 0]))
            st['ratio'][r-1].append(ratio); st['cov'][r-1] += ratio <= 1
            # elimination on the logit scale
            sc = (PsiD @ th + D['beta']*D['sig'] + wbar).reshape(nX, nX)
            keep = [x for x in act if np.all(sc[x, act] >= 0)]
            act = np.array(keep); okall &= xs in act
            if r == 1: st['m2'].append(len(act))
            if r == 2:
                reg = U[xs] - U[act].min() if len(act) else np.nan; bd = 2*D['beta']*D['sbar'] + 2*wbar
                st['reg'].append(reg); st['bound'].append(bd); st['regok'] += reg <= bd
            if not okall: break
        st['xstar'] += okall; st['om0all'] += om; st['nrun'] += 1
    if verbose:
        n = st['nrun']
        print(f"    reps={n}: P(Omega_0) r1={st['om0'][0]/n:.3f} r2={st['om0'][1]/n:.3f} (each >= {1-delta/(2*R):.3f} required); "
              f"uniform width valid on all pairs: r1={st['cov'][0]/n:.3f} r2={st['cov'][1]/n:.3f}")
        print(f"    max_pairs err/(beta*sigma): r1 mean {np.mean(st['ratio'][0]):.3f} max {np.max(st['ratio'][0]):.3f}; "
              f"r2 mean {np.mean(st['ratio'][1]):.3f} max {np.max(st['ratio'][1]):.3f}   (<=1 required on Omega_0)")
        print(f"    x* survived all rounds: {st['xstar']}/{n}; regret<=bound: {st['regok']}/{n}; |M_2| mean {np.mean(st['m2']):.1f} of {nX}; "
              f"regret max {np.nanmax(st['reg']):.4f} vs bound {np.mean(st['bound']):.3f}; unconstrained MLE feasible r1 {st['feas'][0]}/{n} r2 {st['feas'][1]}/{n}")
    return st, BI

if __name__ == "__main__":
    t0 = time.time()
    print("== A. burn-in satisfied (large rounds), design-only refinement round")
    for inst in range(4):
        run(inst, 300, Bg=0.3, Ba=0.3, eps_h=0.002, nO1=0, nD1=120000, nO2=0, nD2=60000)
    print("== B. mixed rounds (outcome + design in both rounds), larger misspecification")
    for inst in range(3):
        run(100+inst, 300, Bg=0.3, Ba=0.3, eps_h=0.004, nO1=40000, nD1=100000, nO2=30000, nD2=40000)
    print("== C. NO burn-in (short rounds; theorem silent): do widths/elimination still hold empirically?")
    for inst in range(3):
        run(200+inst, 300, Bg=0.3, Ba=0.3, eps_h=0.01, nO1=20, nD1=60, nO2=0, nD2=100)
    print("== D. NO burn-in, large norms (kappa_1 large) — same")
    for inst in range(2):
        run(300+inst, 300, Bg=1.5, Ba=1.5, eps_h=0.01, nO1=20, nD1=60, nO2=0, nD2=100)
    print(f"total time {time.time()-t0:.0f}s")
