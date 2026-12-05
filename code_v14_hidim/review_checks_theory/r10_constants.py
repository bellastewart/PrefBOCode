"""r10: recompute constants of the revised setting_and_identifiability.tex.
 (1) C_phi(p,nu,ell) by radial Fourier quadrature (+ spatial cross-check for p=1, nu=1/2, 3/2)
 (2) Lambda_phi = Lip(phi)
 (3) eps_max, M at eps_max, value of the lower bound there
 (4) sample-size constants of Prop. naive / Remark naive-rates(2) / Prop. amp
 (5) KL bound (u-v)^2/8
 (6) Matern kernel metric exponent for nu<1 (d_k ~ r^nu)
"""
import numpy as np
from scipy import special, integrate

def phi(r):
    out = np.zeros_like(r)
    m = r < 1
    out[m] = np.exp(1 - 1 / (1 - r[m] ** 2))
    return out

# Gauss-Legendre nodes on [0,1]
xg, wg = np.polynomial.legendre.leggauss(1200)
rg = 0.5 * (xg + 1); wr = 0.5 * wg
phig = phi(rg)

def phihat(s, p):
    """radial FT in R^p, convention exp(-2 pi i <xi,x>)"""
    s = np.atleast_1d(s).astype(float)
    mu = p / 2 - 1
    out = np.empty_like(s)
    for i, si in enumerate(s):
        if si < 1e-12:
            # volume integral
            out[i] = 2 * np.pi ** (p / 2) / special.gamma(p / 2) * np.sum(wr * phig * rg ** (p - 1))
        else:
            out[i] = 2 * np.pi * si ** (-mu) * np.sum(wr * phig * special.jv(mu, 2 * np.pi * si * rg) * rg ** (p / 2))
    return out

def Cphi(p, nu, ell, smax=60.0, n=6000):
    alpha2 = 2 * nu / ell ** 2
    cM = 2 ** p * np.pi ** (p / 2) * special.gamma(nu + p / 2) * (2 * nu) ** nu / (special.gamma(nu) * ell ** (2 * nu))
    area = 2 * np.pi ** (p / 2) / special.gamma(p / 2)
    xs, ws = np.polynomial.legendre.leggauss(n)
    s = 0.5 * smax * (xs + 1); w = 0.5 * smax * ws
    ph = phihat(s, p)
    integrand = ph ** 2 * (alpha2 + 4 * np.pi ** 2 * s ** 2) ** (nu + p / 2) * area * s ** (p - 1)
    tail = np.sum((w * integrand)[s > 0.8 * smax]) / np.sum(w * integrand)
    return np.sqrt(np.sum(w * integrand) / cM), tail

print("== (1) C_phi ==")
# spatial cross-check p=1: nu=1/2: ||f||^2 = (1/cM) int (alpha^2 f^2 + f'^2); nu=3/2: (1/cM) int (alpha^2 f - f'')^2
def spatial_p1(nu, ell):
    alpha2 = 2 * nu / ell ** 2
    cM = 2 * np.sqrt(np.pi) * special.gamma(nu + .5) * (2 * nu) ** nu / (special.gamma(nu) * ell ** (2 * nu))
    f = lambda x: np.exp(1 - 1 / (1 - x * x))
    f1 = lambda x: f(x) * (-2 * x / (1 - x * x) ** 2)
    f2 = lambda x: f(x) * ((2 * x / (1 - x * x) ** 2) ** 2 - (2 * (1 - x * x) ** 2 + 8 * x * x * (1 - x * x)) / (1 - x * x) ** 4)
    a = 1 - 1e-9
    if nu == 0.5:
        I = integrate.quad(lambda x: alpha2 * f(x) ** 2 + f1(x) ** 2, -a, a, limit=400)[0]
    else:
        I = integrate.quad(lambda x: (alpha2 * f(x) - f2(x)) ** 2, -a, a, limit=400)[0]
    return np.sqrt(I / cM)
for nu in (0.5, 1.5):
    c, t = Cphi(1, nu, 1.0)
    print(f"p=1 nu={nu}: Fourier C={c:.4f} C^2={c*c:.4f} (tail frac {t:.1e}); spatial C={spatial_p1(nu,1.0):.4f}")
tab = {}
for (p, nu, ell) in [(1, 1.5, 1), (1, 2.5, 1), (2, 2.5, 1), (2, 1.5, 1), (3, 2.5, 1), (4, 1.5, 1), (4, 2.5, 1), (4, 2.5, .25), (1, 0.5, 1), (2, 0.5, 1), (3, 0.5, 1), (3, 2.0, 1)]:
    c, t = Cphi(p, nu, ell)
    c2, t2 = Cphi(p, nu, ell, smax=90.0, n=9000)
    tab[(p, nu, ell)] = c2
    print(f"p={p} nu={nu} ell={ell}: C_phi={c:.4g} (smax=90: {c2:.4g}; tail {t:.1e})  eps_max/B = 4^-nu/(2C) = {4**(-nu)/(2*c2):.3e}")

print("== (2) Lambda_phi ==")
r = np.linspace(0, 1 - 1e-6, 2_000_001)
d = np.abs(phi(r) * (-2 * r / (1 - r ** 2) ** 2))
print("Lip(phi) =", d.max(), "at r =", r[d.argmax()])
Lam = d.max()

print("== (3) regime of Thm sep(ii), nu=5/2, ell=1, d=4, B_h=1 ==")
C = tab[(4, 2.5, 1)]
emax = 4 ** (-2.5) / (2 * C)
w = (2 * C * emax) ** (1 / 2.5)
M = int(np.floor(1 / (2 * w) + 1e-12)) ** 4
print(f"C_phi={C:.1f} eps_max={emax:.3e} w={w:.4f} M={M}  bound M/(8 eps^2)={M/(8*emax**2):.3e}")
for f in (0.5, 0.1, 0.01):
    e = emax * f; w = (2 * C * e) ** (1 / 2.5); M = int(np.floor(1 / (2 * w))) ** 4
    print(f"  eps={f}*eps_max: w={w:.4f}, M={M}, M>=4^-d(B/(2C eps))^(d/nu)={4.0**-4*(1/(2*C*e))**(4/2.5):.1f}, bound={M/(8*e*e):.3e}")

print("== (4) sample-size constants ==")
kap = lambda D: 2 + 2 * np.cosh(D)
sig = lambda u: 1 / (1 + np.exp(-u))
for D in (0.5, 1, 2, 4):
    assert abs(kap(D) - 1 / (sig(D) * sig(-D))) < 1e-9 * kap(D)
print("kappa(D)=1/(sigma(D)sigma(-D)) ok; kappa(1)=%.3f kappa(2)=%.3f kappa(4)=%.2f kappa(6)=%.1f" % (kap(1), kap(2), kap(4), kap(6)))
# n_O: need 2 (N-1) exp(-2 n t^2) <= delta/3 with t = eps/(60 kappa): n >= 1/(2t^2) log(6(N-1)/delta)
print("n_O coefficient 1/(2 t_O^2) eps^2/kappa^2 =", 60 ** 2 / 2, "(paper 1800)")
print("n_D coefficient =", 10 ** 2 / 2, "(paper 50)")
print("n_S coeff (a): 2*(60)^2 =", 2 * 60 ** 2, "(paper 7200);  (b): 2*40^2 =", 2 * 40 ** 2, "(paper 3200)")
print("linear-g coeff: (15)^2/2 =", 15 ** 2 / 2, "(paper 112.5)")
print("error budget (a): E1 = 1/60+1/60+2/60 =", 4 / 60, "; E = 3*E1 + 1/10 + 1/10 =", 3 * 4 / 60 + .2, "; regret = 1/5 + 2E =", .2 + 2 * (3 * 4 / 60 + .2))
print("error budget (b): 4/40 + 2/20 + 2/10 =", 4 / 40 + 2 / 20 + 2 / 10, "; regret = 1/5 + 2/5 + 2/10 =", .2 + .4 + .2)
print("Prop amp(a): |p-1/2| = tanh(B)/2:", [abs(sig(2 * B) - .5 - np.tanh(B) / 2) for B in (.1, 1, 3)])

print("== (5) KL(Ber(sig u)||Ber(sig v)) <= (u-v)^2/8 ==")
rng = np.random.default_rng(0)
u = rng.uniform(-12, 12, 10 ** 6); v = rng.uniform(-12, 12, 10 ** 6)
A = lambda t: np.logaddexp(0, t)
kl = A(v) - A(u) - sig(u) * (v - u)
print("max KL - (u-v)^2/8 =", (kl - (u - v) ** 2 / 8).max(), " min KL =", kl.min())

print("== (6) Matern kernel metric: d_k(r) ~ r^min(nu,1) ==")
def matern(r, nu, ell=1.0):
    z = np.sqrt(2 * nu) * r / ell
    return np.where(z == 0, 1.0, 2 ** (1 - nu) / special.gamma(nu) * z ** nu * special.kv(nu, z))
for nu in (0.3, 0.5, 0.75, 1.0, 1.5, 2.5):
    rr = np.array([1e-2, 1e-3, 1e-4])
    dk = np.sqrt(2 * (1 - matern(rr, nu)))
    slopes = np.diff(np.log(dk)) / np.diff(np.log(rr))
    print(f"nu={nu}: local exponent of d_k in r: {slopes}")

print("== (7) cost-ratio constant of Sec roleO(a) (m=1, nu_y<=1, B_g=B_h=L=1, rho=1) ==")
# three-query N_O ~ N_Y(eps/(60L)) * 1800 kappa(2B_g)^2 /eps^2 * log ; lower bound M/(8 eps^2), M ~ rho L/(4 * 2 Lam eps) (per dim)
NY_coef = 60.0  # N_Y(eta) <= B_h sqrt(m)/eta = 60 L B_h /eps
M_coef = 1 / (8 * Lam)  # M >= rho/(4w), w = 2 Lam eps / L
ratio = (NY_coef * 1800 * kap(2) ** 2) / (M_coef / 8)
print(f"N_O(three-query)/[lower bound on N_D({{S,D}})] ~ {ratio:.3e} * log(6 N_Y/delta)   (so c_O/c_D must be below ~{1/ratio:.1e}/log)")
