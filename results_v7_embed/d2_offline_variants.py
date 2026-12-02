"""Offline (dev logs only, no method runs): fit candidate embedding models on logged duels and score the posterior mean
against the true U on test designs. RE37 L50, duels of pbo_v3_knownS (v5_R3_dev) seeds 0-4, at 40 and 100 duels.
V1 = round-1 kernel (sphere prior on directions, MAP); V2 = Gaussian prior on W entries (Garnett et al. 2014), MAP;
V3 = active subspace of the ARD model (top-r eigenvectors of the mean outer product of posterior-mean gradients), fixed,
     ARD lengthscales on the projections; ARD = pbo_v3_knownS kernel; ORACLE = true A fixed."""
import json, sys, glob, torch, time
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed_dev")
from pmpbo import embed as E, laplace as LP, models as M
from pmpbo.task import Task, TaskConfig
from pmpbo.problems import sobol
torch.set_num_threads(8)
cfg = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=3.12, lift_d=50)
T = Task(cfg); A = T.A; D = 50; S = [0, 1, 2]
grp = (A > 0).double().argmax(0)
Xt = torch.cat([sobol(512, D, 424242), sobol(512, 4, 424243)[:, grp]])
with torch.no_grad():
    Ut = T.U(Xt) / T.s
def corr(a, b):
    a, b = a - a.mean(), b - b.mean(); return float(a @ b / (a.norm() * b.norm()))
def score(fn):
    with torch.no_grad():
        mu = fn(Xt)
    return round(corr(mu[:512], Ut[:512]), 3), round(corr(mu[512:], Ut[512:]), 3)

class GaussKern(E.EmbedKern):
    """V2: W free (r x D), W_ij ~ N(0, sig2), sig2 = 24 / (r D) (prior draw has E||W dx||^2 = 4 = ARD prior mode's)."""
    def __init__(s, D, r, S=None, seed=0):
        super().__init__(D, r=r, S=S, seed=seed); s.sig2 = 24.0 / (r * D); s.V0 = s.V0 * s.sig2 ** 0.5
        s.i_V = slice(s.i_lse.start, s.i_lse.start + r * D); s.i_lse = slice(s.i_lse.start, s.i_lse.start); s.n_par = s.n_base = s.a0 = s.i_V.stop
    def default_theta(s, V=None):
        th = torch.tensor(s._head(), dtype=torch.double)
        th[s.i_lsS] = th[s.i_lsS].clamp(*LP.LS_BOUNDS)
        return torch.cat([th, (s.V0 if V is None else V).reshape(-1)])
    def random_theta(s, gen):
        return s.default_theta(torch.randn(s.r, s.D, generator=gen, dtype=torch.double) * s.sig2 ** 0.5)
    def bounds(s):
        b = [LP.S2_BOUNDS] + ([LP.RHO_BOUNDS] + [LP.LS_BOUNDS] * len(s.S) if s.S is not None else [])
        return b + [(-1e2, 1e2)] * (s.r * s.D)
    def log_prior(s, th):
        lp = -0.5 * ((th[0] - LP.S2_PRIOR[0]) / LP.S2_PRIOR[1]) ** 2
        if s.S is not None:
            lp = lp - 0.5 * ((th[1] - LP.RHO_PRIOR[0]) / LP.RHO_PRIOR[1]) ** 2
            ls = th[s.i_lsS]; lp = lp - (ls + 0.5 * ((ls - s.loc_S) / LP.LS_PRIOR_SCALE) ** 2).sum()
        return lp - 0.5 * (th[s.i_V] ** 2).sum() / s.sig2
    def W(s, th):
        return th[s.i_V].view(s.r, s.D)

for f in sorted(glob.glob("/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/*L50*pbo_v3_knownS__b100__s[0-4].json")):
    d = json.load(open(f)); q = [x for x in d["queries"] if x["type"] == "D"]
    for n in (40, 100):
        qq = q[:n]
        Xw = torch.tensor([x["x1"] if x["label"] == 1 else x["x2"] for x in qq], dtype=torch.double)
        Xl = torch.tensor([x["x2"] if x["label"] == 1 else x["x1"] for x in qq], dtype=torch.double)
        out = {}
        ard = LP.PairModel(LP.Kern("joint", m=D, D=D, a_dims=S), M.aug_design(Xw, Xw), M.aug_design(Xl, Xl)).fit()
        fa = lambda X: ard.mean(M.aug_design(X, X))
        out["ARD"] = score(fa)
        out["ORACLE"] = score(E.EmbedPairModel(E.EmbedKern(D, P=A, S=S), Xw, Xl).fit().mean)
        # active subspace of the ARD model
        Xg = torch.cat([Xw, Xl, sobol(512, D, 99)]).requires_grad_(True)
        (G,) = torch.autograd.grad(fa(Xg).sum(), Xg)
        C = G.T @ G / len(G); ev, evec = torch.linalg.eigh(C)
        for r in (4, 10):
            P = evec[:, -r:].flip(-1).T.contiguous()
            kp = E.EmbedKern(D, P=P, S=S)
            sh = E.subspace_diag(E.EmbedKern(D, P=P, S=S), kp.default_theta(), A, S)["share_A"]
            out[f"V3_r{r}"] = score(E.EmbedPairModel(kp, Xw, Xl).fit().mean) + (round(sh, 3),)
            k1 = E.EmbedKern(D, r=r, S=S, seed=d["seed"]); m1 = E.EmbedPairModel(k1, Xw, Xl, n_random=1, start_seed=5).fit()
            out[f"V1_r{r}"] = score(m1.mean) + (round(E.subspace_diag(k1, m1.theta, A, S)["share_A"], 3),)
            k2 = GaussKern(D, r, S=S, seed=d["seed"]); m2 = E.EmbedPairModel(k2, Xw, Xl, n_random=1, start_seed=5).fit()
            M2 = k2.W(m2.theta); Q, _ = torch.linalg.qr(A.T); MM = M2.T @ M2
            out[f"V2_r{r}"] = score(m2.mean) + (round(float(torch.trace(Q.T @ MM @ Q) / torch.trace(MM)), 3),)
        print("seed", d["seed"], "n", n, out, flush=True)
