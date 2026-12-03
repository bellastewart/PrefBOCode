"""r10: (A) the needles of Lemma packing lie in the class (RKHS-norm AND Lipschitz constraint), p=1,
        nu=1/2 (exact norm: k=exp(-|x|/ell), ||f||^2 = (ell/2) int f'^2 + (1/(2 ell)) int f^2) and nu=3/2
        (||f||^2 = (1/cM) int (alpha^2 f - f'')^2); exponent of M in eps with and without L.
    (B) finite-armed sanity check of the needle lemma bound M/(8 eps^2) against a concrete learner that
        probes two needles per query (the case |J(q)|=2)."""
import numpy as np
from scipy import integrate, special

f0 = lambda x: np.where(np.abs(x) < 1, np.exp(1 - 1 / np.maximum(1 - x * x, 1e-300)), 0.0)
f1 = lambda x: f0(x) * (-2 * x / np.maximum(1 - x * x, 1e-300) ** 2)
def f2(x):
    q = np.maximum(1 - x * x, 1e-300)
    return f0(x) * ((2 * x / q ** 2) ** 2 - (2 * q ** 2 + 8 * x * x * q) / q ** 4)
xs = np.linspace(-1 + 1e-7, 1 - 1e-7, 400001)
Lam = np.abs(f1(xs)).max()

def norm_scaled(nu, ell, w, height):
    """exact H_k(R) norm of height*phi(x/w)"""
    a = 1 - 1e-9
    if nu == 0.5:
        I1 = integrate.quad(lambda x: f1(x) ** 2, -a, a, limit=300)[0] / w  # int (d/dx phi(x/w))^2
        I0 = integrate.quad(lambda x: f0(x) ** 2, -a, a, limit=300)[0] * w
        return height * np.sqrt(ell / 2 * I1 + I0 / (2 * ell))
    alpha2 = 3 / ell ** 2
    cM = 2 * np.sqrt(np.pi) * special.gamma(2.0) * 3 ** 1.5 / (special.gamma(1.5) * ell ** 3)
    I = integrate.quad(lambda x: (alpha2 * f0(x) - f2(x) / w ** 2) ** 2, -a, a, limit=300)[0] * w
    return height * np.sqrt(I / cM)

print("Lambda_phi =", Lam)
B, L, ell = 1.0, 1.0, 1.0
for nu in (0.5, 1.5):
    C = norm_scaled(nu, ell, 1.0, 1.0)
    print(f"--- nu={nu}: C_phi(1,{nu},1) = {C:.4f}")
    prev = None
    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        w_norm = (2 * C * eps / B) ** (1 / nu); w_lip = 2 * Lam * eps / L
        w = max(w_norm, w_lip)
        nrm = norm_scaled(nu, ell, w, 2 * eps); lip = 2 * eps * Lam / w
        M = int(np.floor(1 / (2 * w))) if w <= .25 else 0
        M_noL = int(np.floor(1 / (2 * w_norm))) if w_norm <= .25 else 0
        print(f"eps={eps:.0e}: w_norm={w_norm:.3e} w_lip={w_lip:.3e} -> w={w:.3e}; ||f_j||={nrm:.4f} (<=B={B}) Lip={lip:.4f} (<=L={L}); "
              f"Lip at w_norm alone = {2*eps*Lam/w_norm:.3g}; M={M}, M without Lipschitz={M_noL}")

print("--- (B) finite-armed needle game: M arms, arm j has utility 2 eps under theta_j, others 0")
rng = np.random.default_rng(1)
sig = lambda u: 1 / (1 + np.exp(-u))
def success(M, eps, n, reps=4000):
    # learner: duel arms (2i, 2i+1) n times each (each query probes two needles); recommend the arm on the
    # winning side of the pair with the largest |phat - 1/2|.  By symmetry take j = 0.
    p = np.full(M // 2, 0.5); p[0] = sig(2 * eps)
    ph = rng.binomial(n, p, size=(reps, M // 2)) / n
    i = np.abs(ph - .5).argmax(1)
    return np.mean((i == 0) & (ph[:, 0] > .5))
for M, eps in ((16, 0.2), (64, 0.2), (64, 0.1), (256, 0.1)):
    lo, hi = 1, 10 ** 6
    while hi - lo > max(1, lo // 50):
        mid = (lo + hi) // 2
        if success(M, eps, mid) >= 0.75: hi = mid
        else: lo = mid
    N = (M // 2) * hi
    print(f"M={M} eps={eps}: smallest total #duels with success>=3/4 (this learner) ~ {N}; lower bound M/(8 eps^2) = {M/(8*eps*eps):.0f}; ratio {N/(M/(8*eps*eps)):.1f}")
