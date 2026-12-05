# Referee check, round 2 (note 11): with the simulation budget (hence wbar) FIXED, does zeta_R -> 0 as the
# last round grows?  Same toy as r11_optionA.py; one replication per setting, we only read feature-only quantities.
from r11_optionA import run
print("wbar    N_D(last)   LOC lhs   zeta_R   beta^P   beta^U   P-branch chosen")
for eps_h in [0.0, 0.01, 0.03]:
    for n2 in [10000, 40000, 160000, 640000]:
        st = run(0, 1, 0.3, 0.3, eps_h, nO=[0, 0], nD=[120000, n2], verbose=False)
        LOC, zeta, bP, bU, rho, k = st['info']
        print(f"{2*0.3*eps_h:<7.4f} {n2:<11d} {LOC:<9.3f} {zeta:<8.3f} {bP:<8.2f} {bU:<8.2f} {bool(st['useP'][1])}")
