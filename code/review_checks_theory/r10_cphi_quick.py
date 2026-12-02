"""r10: quick vectorised C_phi(p,nu,ell) (radial Fourier quadrature); cross-check of r10_constants.py"""
import numpy as np
from scipy import special
def Cphi(p, nu, ell, smax=50.0, ns=2500, nr=500):
    xg, wg = np.polynomial.legendre.leggauss(nr); r = .5*(xg+1); wr = .5*wg
    ph = np.exp(1 - 1/(1 - r*r))
    xs, ws = np.polynomial.legendre.leggauss(ns); s = .5*smax*(xs+1); w = .5*smax*ws
    mu = p/2 - 1
    fh = 2*np.pi*s**(-mu) * (special.jv(mu, 2*np.pi*np.outer(s, r)) * (wr*ph*r**(p/2))[None, :]).sum(1)
    alpha2 = 2*nu/ell**2
    cM = 2**p*np.pi**(p/2)*special.gamma(nu+p/2)*(2*nu)**nu/(special.gamma(nu)*ell**(2*nu))
    area = 2*np.pi**(p/2)/special.gamma(p/2)
    integrand = fh**2*(alpha2+4*np.pi**2*s**2)**(nu+p/2)*area*s**(p-1)
    return np.sqrt((w*integrand).sum()/cM), (w*integrand)[s > .8*smax].sum()/(w*integrand).sum()
for (p, nu, ell) in [(1,.5,1),(1,1.5,1),(1,2.5,1),(2,1.5,1),(2,2.5,1),(3,1.5,1),(3,2.5,1),(4,1.5,1),(4,2.5,1),(4,2.5,.25),(2,.5,1),(3,2.0,1),(1,2.0,1),(2,2.0,1)]:
    c, t = Cphi(p, nu, ell); c2, _ = Cphi(p, nu, ell, smax=80.0, ns=4000, nr=700)
    print(f"p={p} nu={nu} ell={ell}: C_phi={c:.5g} (finer: {c2:.5g}, tail {t:.1e}); eps_max/B=4^-nu/(2C)={4**(-nu)/(2*c2):.3e}", flush=True)
