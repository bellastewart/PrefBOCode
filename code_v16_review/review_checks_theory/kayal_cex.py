# Counterexample test for Kayal et al. Thm 4.7 as stated (fixed design, unconstrained regularized MLE,
# kappa defined from the TRUE f only).  f = 0 (so kappa = 4, L = 1/4), linear kernel, orthogonal design:
# m pairs z_j with dueling features e_j, each queried once. Test pair z with feature c*1, c*sqrt(m)=r.
import numpy as np
from scipy.optimize import brentq
from scipy.special import expit
rng = np.random.default_rng(0)
def M_of(lam):  # MLE logit for a single observation y=1 with ridge lam: mu(-M) = lam*M
    return brentq(lambda M: expit(-M) - lam*M, 0, 1e6)
m = 400; kappa = 4.0; L = 0.25; nrep = 200000
print("lam   B     r     delta  beta*sigma  P(violate)   M(lam)")
for lam in [1.0, 0.1, 0.03, 0.01, 1e-3, 1e-4]:
    M = M_of(lam)
    for B in [0.0, 0.1]:
        for r in [0.1, 0.2]:
            c = r/np.sqrt(m)
            sig = np.sqrt(c*c*m*(1 - 1/(1+lam*kappa)))
            S = 2*rng.binomial(m, 0.5, size=nrep) - m       # sum of signs
            h = c*M*S
            for delta in [0.3, 0.1, 0.01]:
                beta = L*(B + 0.5*np.sqrt(2*kappa/lam*np.log(2/delta)))
                viol = np.mean(np.abs(expit(h)-0.5) > beta*sig)
                print(f"{lam:<6g}{B:<6g}{r:<6g}{delta:<7g}{beta*sig:<12.4f}{viol:<12.4f} {M:.2f}" + ("  <-- VIOLATION" if viol > delta else ""))
