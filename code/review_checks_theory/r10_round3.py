"""r10 round 3: (1) crossover values of rem:sep-caveats(2); (2) lem:matern-metric(a): sup d_k(r)/r^beta finite and
below the proved constant (p=1,2); (3) lem:cube sanity: f(x)=x on [0,1] has finite Matern RKHS norm on the interval
(f^T K^-1 f converges as the grid is refined), nu=3/2 and 5/2."""
import numpy as np
from scipy import special, optimize
kap = lambda D: 2 + 2*np.cosh(D)
C, d, nu = 473.5, 4, 2.5
lower = lambda e: (1/(2*(2*C*e)**(1/nu)))**d/(8*e*e)
def upper(e, lin):
    NA = 5/e; ND = NA*50*kap(4)**2/e**2*np.log(6*NA/0.1)
    NO = 112.5*kap(2)**2/e**2*np.log(60) if lin else (60/e)*1800*kap(2)**2/e**2*np.log(6*60/e/0.1)
    return NO + ND
for lin in (True, False):
    f = lambda t: np.log(lower(10**t)) - np.log(upper(10**t, lin))
    t = optimize.brentq(f, -40, -6)
    print("crossover eps (%s): %.2e" % ("Theta_lin" if lin else "general g", 10**t))
print("lower-bound coefficient 1/(2^d (2C)^(d/nu) 8) = 1/%.3g" % (2**d*(2*C)**(d/nu)*8))

def matern(r, nu, ell=1.0):
    z = np.sqrt(2*nu)*r/ell
    return np.where(z < 1e-300, 1.0, 2**(1-nu)/special.gamma(nu)*z**nu*special.kv(nu, np.maximum(z, 1e-300)))
for p in (1, 2):
    for nu_ in (0.3, 0.5, 0.75, 1.5, 2.5):
        beta = min(nu_, 1.0); r = np.logspace(-8 if nu_ < 1 else -3, 2, 4001)
        ratio = np.sqrt(np.maximum(0, 2*(1 - matern(r, nu_))))/r**beta
        cM = 2**p*np.pi**(p/2)*special.gamma(nu_+p/2)*(2*nu_)**nu_/special.gamma(nu_)
        cp = cM*(4*np.pi**2)**(-(nu_+p/2)); om = 2*np.pi**(p/2)/special.gamma(p/2)
        if nu_ > 1: Cb = np.sqrt(4*np.pi**2*(1 + cp*om/(2*nu_-2)))
        else: Cb = max(2.0, np.sqrt(2*(2*np.pi**2 + cp*om*(np.pi**2/(1-nu_) + 1/nu_))))
        print(f"p={p} nu={nu_}: sup_r d_k/r^beta = {ratio.max():.4f} <= proved C_k = {Cb:.3f}: {ratio.max() <= Cb}")

for nu_ in (1.5, 2.5):
    out = []
    for n in (50, 100, 200, 400):
        x = np.linspace(0, 1, n); K = matern(np.abs(x[:, None]-x[None, :]), nu_)
        w, V = np.linalg.eigh(K); c = V.T @ x; keep = w > 1e-11*w.max()
        out.append(np.sqrt((c[keep]**2/w[keep]).sum()))
    print(f"lem:cube sanity, d=1, nu={nu_}: ||x|_[0,1]||_k estimates on grids 50..400: {np.round(out, 4)}")
