# Exp A: is the sqrt(gamma) misspecification amplification (Cauchy-Schwarz, Bogunovic-Krause Lemma 2) attained?
# Compare, for max-variance designs, the exact worst-case bias factor  Lambda = max_z ||(K+tau I)^{-1} k(z)||_1
# (worst case over |m_i|<=eps is eps*Lambda) with the C-S bound sqrt(N)*sigma_N(z)/sqrt(tau).
import numpy as np
def matern52(X, Y, ls):
    d = np.sqrt(((X[:,None,:]-Y[None,:,:])**2).sum(-1))/ls
    return (1+np.sqrt(5)*d+5*d*d/3)*np.exp(-np.sqrt(5)*d)
def se(X, Y, ls):
    d2 = ((X[:,None,:]-Y[None,:,:])**2).sum(-1)/ls**2
    return np.exp(-0.5*d2)
def run(name, kern, X, tau, Ns, duel=False):
    if duel:   # candidates are pairs (i<j), features phi(x_i)-phi(x_j)
        n = len(X); I, J = np.triu_indices(n, 1)
        Kp = kern(X, X)
        D = np.zeros((len(I), n)); D[np.arange(len(I)), I] = 1; D[np.arange(len(I)), J] = -1
        Kc = D @ Kp @ D.T
    else:
        Kc = kern(X, X)
    var = np.diag(Kc).copy(); C = Kc.copy(); idx = []
    out = []
    for N in range(1, max(Ns)+1):
        i = int(np.argmax(var)); idx.append(i)
        c = C[:, i].copy(); C -= np.outer(c, c)/(C[i, i]+tau); var = np.diag(C).copy()
        if N in Ns:
            Kd = Kc[np.ix_(idx, idx)]
            W = np.linalg.solve(Kd + tau*np.eye(N), Kc[idx, :])     # N x ncand, column = weights for candidate z
            Lam = np.abs(W).sum(0).max()
            cs = (np.sqrt(N)*np.sqrt(np.maximum(var, 0))/np.sqrt(tau)).max()
            gam = 0.5*np.linalg.slogdet(np.eye(N)+Kd/tau)[1]
            out.append((N, gam, Lam, cs))
    print(f"\n{name}, tau={tau}, duel={duel}:   N   gamma_N  sqrt(gamma)  Lambda(L1, exact worst case)  C-S bound")
    for N, g, L, c in out: print(f"   {N:5d}  {g:7.2f}  {np.sqrt(g):6.2f}   {L:8.3f}   {c:8.3f}")
g1 = np.linspace(0, 1, 400)[:, None]
for tau in [1.0, 0.1]:
    run("1-D Matern-5/2 ls=0.05", lambda A, B: matern52(A, B, 0.05), g1, tau, [25, 100, 400, 1600])
    run("1-D SE ls=0.05", lambda A, B: se(A, B, 0.05), g1, tau, [25, 100, 400, 1600])
gg = np.stack(np.meshgrid(np.linspace(0,1,25), np.linspace(0,1,25)), -1).reshape(-1, 2)
run("2-D Matern-5/2 ls=0.1", lambda A, B: matern52(A, B, 0.1), gg, 1.0, [25, 100, 400, 1600])
g30 = np.linspace(0, 1, 40)[:, None]
run("1-D Matern-5/2 ls=0.05 DUELING pairs", lambda A, B: matern52(A, B, 0.05), g30, 1.0, [25, 100, 400, 1600], duel=True)
# random-feature (JL-type) geometry, Lattimore-style: k arms with random unit features in R^d
rng = np.random.default_rng(1)
for d in [10, 40, 160]:
    Phi = rng.standard_normal((2000, d)); Phi /= np.linalg.norm(Phi, axis=1, keepdims=True)
    run(f"random unit features d={d}, k=2000 (linear kernel)", lambda A, B: A @ B.T, Phi, 0.01, [4*d, 16*d])
