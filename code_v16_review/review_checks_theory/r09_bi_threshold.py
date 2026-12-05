# Referee check (note 09): smallest round-1 length at which the DATA-DEPENDENT burn-in (BI) holds
# on the 4-dimensional linear toy instance of r09_alg_T1.py (Bg=Ba=B, m=d_a=2, 10 candidates).
from r09_alg_T1 import run
for B in [0.05, 0.3, 1.0]:
    for n1 in [200, 1000, 3000, 10000, 30000, 100000]:
        _, BI = run(0, 0, Bg=B, Ba=B, eps_h=0.0, nO1=0, nD1=n1, nO2=0, nD2=1, verbose=False)
        print(f"Bg=Ba={B:<5} nD_1={n1:<7} BI lhs = 2*beta_1*sbar_1 = {BI:8.3f} {'<= 1 holds' if BI <= 1 else ''}")
