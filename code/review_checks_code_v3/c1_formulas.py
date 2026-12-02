"""Check 1a: BOCoDe CRE23/24/31/32 objectives, constraint signs and bounds against the PUBLISHED reproblems code
(Tanabe & Ishibuchi; reproblem.py downloaded from github.com/ryojitanabe/reproblems, path given as argv[2]).
Published code returns violations max(0, -g) with g >= 0 feasible; BOCoDe returns c = -g (c <= 0 feasible).
usage: python -I c1_formulas.py <snapshot copy dir> <reproblem_published.py>"""
import sys, importlib.util
sys.path.insert(0, sys.argv[1])
import numpy as np, torch
spec = importlib.util.spec_from_file_location("reproblem_published", sys.argv[2]); ref = importlib.util.module_from_spec(spec); spec.loader.exec_module(ref)
from pmpbo.problems import get_problem, sobol, FEAS_TOL
for name in ["CRE23", "CRE24", "CRE31", "CRE32"]:
    p = get_problem(name); r = getattr(ref, name)()
    assert np.allclose(p.lb.numpy(), r.lbound) and np.allclose(p.ub.numpy(), r.ubound), "bounds differ"
    X = sobol(4000, p.d, 123)
    vals, C = p.raw_all(X)
    raw = (p.lb + (p.ub - p.lb) * X).numpy()
    F = np.zeros((len(X), r.n_objectives)); G = np.zeros((len(X), r.n_constraints))
    for i, x in enumerate(raw):
        f, g = r.evaluate(x.copy()); F[i], G[i] = f, g
    df = np.abs(-vals.numpy() - F).max(0) / (np.abs(F).max(0) + 1e-300)
    viol_b = np.clip(C.numpy(), 0, None)
    dg = np.abs(viol_b - G).max(0) / (np.abs(G).max(0) + 1e-300)
    feas_b = (C.numpy() <= 0).all(1); feas_r = (G == 0).all(1)
    print(f"{name}: d={p.d} m={r.n_objectives} k={r.n_constraints} | max rel diff objectives {df.max():.2e} | max rel diff violations {dg.max():.2e} | "
          f"feasibility agrees on {int((feas_b == feas_r).sum())}/{len(X)} | feasible {feas_b.mean():.4f}")
    # feasible fraction on an independent large uniform sample, and with the FEAS_TOL on normalised constraints
    g = torch.Generator().manual_seed(7); n = 2**20
    Xr = torch.rand(n, p.d, generator=g, dtype=torch.double)
    with torch.no_grad():
        Cn = torch.cat([p.constraints(c) for c in Xr.split(65536)])
    f0 = (Cn <= 0).all(-1).double().mean().item(); f1 = (Cn <= FEAS_TOL).all(-1).double().mean().item()
    se = (f0 * (1 - f0) / n) ** 0.5
    print(f"   feasible fraction, 2^20 uniform: {100*f0:.3f} % (SE {100*se:.3f}); with FEAS_TOL {100*f1:.3f} %; per-constraint satisfied: {np.round((Cn<=0).double().mean(0).numpy(),3).tolist()}")
    print(f"   con_scale: {[float('%.4g'%v) for v in p.con_scale.tolist()]}; normalised c range: min {Cn.min(0).values.numpy().round(2).tolist()} max {Cn.max(0).values.numpy().round(2).tolist()}")
