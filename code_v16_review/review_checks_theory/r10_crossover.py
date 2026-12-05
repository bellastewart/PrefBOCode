"""r10: at which eps does the proved simulator-free lower bound (Thm sep(ii)) exceed the proved
three-query human-effort upper bound (Thm sep(iii))?  d=4, nu=5/2, ell=1 (C_phi=473.5), B_h=B_a=1,
ell_a=1 (SE kappa_a), d_a=1, delta=0.1; Theta_lin (m=1, B_g=1) and general g (m=1, L=1, B_g=1)."""
import numpy as np
kap = lambda D: 2 + 2*np.cosh(D)
C, d, nu, Bh, Ba, Bg, la, da, delta, L, m = 473.5, 4, 2.5, 1.0, 1.0, 1.0, 1.0, 1, 0.1, 1.0, 1
def lower(eps):
    w = (2*C*eps/Bh)**(1/nu)
    return np.floor(1/(2*w))**d/(8*eps**2) if w <= .25 else 0.0
def upper(eps, lin):
    NA = np.ceil(np.sqrt(da)*10*Ba/(2*la*eps))**da
    ND = (NA-1)*np.ceil(50*kap(2*Bg+2*Ba)**2/eps**2*np.log(6*NA/delta))
    if lin: NO = m*np.ceil(112.5*m*m*kap(2*Bh)**2/eps**2*np.log(6*m/delta))
    else:
        NY = np.ceil(Bh*np.sqrt(m)*60*L/eps)**m
        NO = (NY-1)*np.ceil(1800*kap(2*Bg)**2/eps**2*np.log(6*NY/delta))
    return NO+ND
for lin in (True, False):
    print("Theta_lin" if lin else "general g (m=1)")
    for k in (5, 10, 15, 20, 25, 30, 35, 40):
        e = 10.0**(-k)
        print(f"  eps=1e-{k}: lower(sim-free N_D)={lower(e):.2e}  upper(three-query N_O+N_D)={upper(e,lin):.2e}  lower>upper: {lower(e)>upper(e,lin)}")
print("exponents: sim-free 2+d/nu =", 2+d/nu, "; three-query 2+max(m,d_a) =", 2+max(m,da), "; a comparison of exponents needs d/nu > max(m,d_a) (d/nu > d_a on Theta_lin)")
