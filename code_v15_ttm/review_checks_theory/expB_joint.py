# Exp B (T4/T1): linear-Gaussian surrogate of the joint model F(y,x,s)=g(y)+s a(x), kernel k_y + s s' k_a.
# Stage 1: N_O outcome duels (max variance over Y-grid pairs). Stage 2: N_D design duels (max JOINT posterior variance
# over arm pairs).  Report max joint posterior variance over arm pairs and compare with
#   (i)  additive prediction  c1*Gamma_a(N_D)/N_D + max sigma_y^2 (after stage 1)
#   (ii) design-only (N_O = 0)
#   (iii) plug-in: a-only smoother Lebesgue constant and Cauchy-Schwarz factor
import numpy as np
rng = np.random.default_rng(0)
def matern52(a, b, ls):
    d = np.abs(a[:, None]-b[None, :])/ls
    return (1+np.sqrt(5)*d+5*d*d/3)*np.exp(-np.sqrt(5)*d)
tau = 1.0; ls_y, ls_a = 0.05, 0.05
ny, narm = 60, 160
ygrid = np.linspace(0, 1, ny)
h_arm = rng.uniform(0, 1, narm); xa_arm = rng.uniform(0, 1, narm)   # h(x) and x_A unrelated (x is high-dimensional)
ypts = np.concatenate([ygrid, h_arm])
Ky = matern52(ypts, ypts, ls_y)
Ka = np.zeros((ny+narm, ny+narm)); Ka[ny:, ny:] = matern52(xa_arm, xa_arm, ls_a)
def pairs(idx):
    I, J = np.triu_indices(len(idx), 1); return idx[I], idx[J]
PO = pairs(np.arange(ny)); PD = pairs(np.arange(ny, ny+narm))
def pvar(S, P): return S[P[0], P[0]] + S[P[1], P[1]] - 2*S[P[0], P[1]]
def update(S, i, j):
    c = S[:, i]-S[:, j]; v = c[i]-c[j]
    return S - np.outer(c, c)/(v+tau)
def greedy(S, P, N, rec=None):
    for _ in range(N):
        v = pvar(S, P); k = int(np.argmax(v)); i, j = P[0][k], P[1][k]
        if rec is not None: rec.append((i, j))
        S = update(S, i, j)
    return S
def gain(Kfull, rec):
    D = np.zeros((len(rec), Kfull.shape[0]))
    for r, (i, j) in enumerate(rec): D[r, i] = 1; D[r, j] = -1
    return 0.5*np.linalg.slogdet(np.eye(len(rec)) + D @ Kfull @ D.T/tau)[1], D
print("N_O   N_D | max joint var (arm pairs) | max sig_y^2 after stage1 | Gam_a(N_D)/N_D | Gam_y(N_O)/N_O | design-only joint var (same N_D) | a-only: Lambda_L1, C-S factor, sqrt(Gam_a)")
for N_D in [50, 200, 800]:
    for ratio in [0, 1, 4]:
        N_O = ratio*N_D
        S = Ky + Ka
        recO = []; S1 = greedy(S, PO, N_O, recO) if N_O > 0 else S
        sy2 = pvar(S1 - Ka, PD).max()         # posterior var of g-duels at arm pairs (a-part untouched by outcome duels)
        recD = []; S2 = greedy(S1, PD, N_D, recD)
        vj = pvar(S2, PD).max()
        Ga, Da = gain(Ka, recD); Gy = gain(Ky, recO)[0] if N_O > 0 else float('nan')
        # plug-in a-only smoother on the same design duels
        Kd = Da @ Ka @ Da.T
        I, J = PD; Dall = np.zeros((len(I), ny+narm)); Dall[np.arange(len(I)), I] = 1; Dall[np.arange(len(I)), J] = -1
        kz = Da @ Ka @ Dall.T
        W = np.linalg.solve(Kd + tau*np.eye(N_D), kz)
        Lam = np.abs(W).sum(0).max()
        siga2 = (np.einsum('ij,ij->j', Dall.T, Ka @ Dall.T) - np.einsum('ij,ij->j', kz, W))
        cs = np.sqrt(N_D*np.maximum(siga2, 0).max()/tau)
        print(f"{N_O:5d} {N_D:5d} | {vj:8.4f} | {sy2:8.4f} | {Ga/N_D:8.4f} | {Gy/max(N_O,1):8.4f} | {'(this row)' if N_O==0 else ''} | {Lam:6.2f} {cs:6.2f} {np.sqrt(Ga):6.2f}")
