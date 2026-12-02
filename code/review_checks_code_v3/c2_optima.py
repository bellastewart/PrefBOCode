"""Check 1b: try to beat the cached feasible optima with independent optimisers.
usage: python c2_optima.py <snapshot copy dir> <task name ...>
Methods: (A) 2^21 uniform random; (B) my own feasibility-rule differential evolution (Deb's rules, no penalty weight),
3 seeds; (C) SLSQP multistart (autograd) from 150 random feasible / near-feasible points; (D) COBYLA from the best few;
(E) Gaussian pattern polish; CRE24 only: (F) exact enumeration over the 12 integer values of the rounded variable
(SLSQP on the smooth 7-d problem with x3 confined to one rounding cell)."""
import sys, json, time, warnings
sys.path.insert(0, sys.argv[1]); warnings.filterwarnings("ignore")
import numpy as np, torch
from scipy.optimize import minimize
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import get_optimum
from pmpbo.problems import FEAS_TOL
torch.set_num_threads(1)
TASKS = {
 "CRE23": dict(problem="CRE23", a="bump", a_coords=(0,1,2,3), held_back=None, lam=1.0, constrained=True),
 "CRE31": dict(problem="CRE31", a="held_back", lam=4.0, constrained=True),
 "CRE32": dict(problem="CRE32", a="bump", a_coords=(0,1,2,3), held_back=None, lam=1.0, constrained=True),
 "CRE24": dict(problem="CRE24", a="bump", a_coords=(0,1,2,3), held_back=None, lam=2.0, constrained=True),
}
out = {}
for name in sys.argv[2:]:
    t0 = time.time()
    task = Task(TaskConfig(**TASKS[name])); d = task.D; s = task.s
    o = get_optimum(task); u_c = o["u_opt"]
    def UC(X):
        with torch.no_grad():
            X = torch.as_tensor(X, dtype=torch.double).reshape(-1, d)
            return task.U(X).numpy(), task.constraints(X).numpy()
    def feasU(X):
        u, c = UC(X); return np.where((c <= FEAS_TOL).all(1), u, -np.inf)
    best = {"u": -np.inf, "x": None, "by": None}
    def offer(x, by):
        x = np.clip(np.asarray(x, float), 0, 1); u = feasU(x)[0]
        if u > best["u"]: best.update(u=float(u), x=x.copy(), by=by)
        return u
    res = {}
    # (A) random
    g = np.random.default_rng(11); bu = -np.inf; nfe = 0; N = 0
    for _ in range(32):
        X = g.random((65536, d)); u = feasU(X); N += len(X); nfe += np.isfinite(u).sum()
        if u.max() > bu: bu = u.max(); bx = X[u.argmax()]
    offer(bx, "random"); res["A_random_2^21"] = bu; res["feasible_fraction"] = nfe / N
    # (B) feasibility-rule DE (rand/1/bin), vectorised
    def de(seed, NP=300, gens=1500, F=0.6, CR=0.9, lo=None, hi=None):
        r = np.random.default_rng(seed); lo_ = np.zeros(d) if lo is None else lo; hi_ = np.ones(d) if hi is None else hi
        P = lo_ + (hi_ - lo_) * r.random((NP, d)); u, c = UC(P); v = np.clip(c, 0, None).sum(1); v[(c <= FEAS_TOL).all(1)] = 0
        for _ in range(gens):
            a, b, cc = (P[r.permutation(NP)] for _ in range(3))
            M = np.clip(a + F * (b - cc), lo_, hi_); mask = r.random((NP, d)) < CR; mask[np.arange(NP), r.integers(0, d, NP)] = True
            T = np.where(mask, M, P); ut, ct = UC(T); vt = np.clip(ct, 0, None).sum(1); vt[(ct <= FEAS_TOL).all(1)] = 0
            better = ((vt == 0) & (v == 0) & (ut >= u)) | ((vt == 0) & (v > 0)) | ((vt > 0) & (v > 0) & (vt <= v))
            P[better], u[better], v[better] = T[better], ut[better], vt[better]
        ok = v == 0
        return (P[ok][u[ok].argmax()], u[ok].max()) if ok.any() else (None, -np.inf)
    des = []
    for sd in (1, 2, 3):
        x, u = de(sd); des.append(float(u))
        if x is not None: offer(x, f"DE seed {sd}")
    res["B_DE_feasrule"] = des
    # (C) SLSQP multistart
    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True); u = task.U(x[None])[0]; (gr,) = torch.autograd.grad(u, x); return -u.item(), -gr.numpy()
    def con(z):
        with torch.no_grad(): return -task.constraints(torch.tensor(z)[None])[0].numpy()
    def cjac(z):
        return -torch.autograd.functional.jacobian(lambda q: task.constraints(q[None])[0], torch.tensor(z)).numpy()
    def slsqp(x0, bounds=None, by="SLSQP"):
        try:
            r = minimize(fun, x0, jac=True, method="SLSQP", bounds=bounds or [(0, 1)] * d, constraints=[{"type": "ineq", "fun": con, "jac": cjac}], options={"maxiter": 300, "ftol": 1e-14})
            return offer(r.x, by)
        except Exception: return -np.inf
    X = g.random((400000, d)); u, c = UC(X); v = np.clip(c, 0, None).sum(1); fz = (c <= FEAS_TOL).all(1)
    starts = list(X[fz][np.argsort(-u[fz])[:40]]) + list(X[fz][g.permutation(fz.sum())[:60]]) + list(X[np.argsort(v + 1e9 * fz)[:20]]) + list(X[np.argsort(-(u - 5 * u.std() * v))[:30]])
    fin = np.array([slsqp(x0) for x0 in starts]); res["C_SLSQP_best"] = float(fin.max()); res["C_SLSQP_n"] = len(fin)
    res["C_SLSQP_within_1e-6_of_best"] = int((np.abs(fin - best["u"]) < 1e-6).sum()); res["C_SLSQP_distinct_local_values_in_s"] = sorted({round((best["u"] - f) / s, 2) for f in fin if np.isfinite(f)})[:12]
    # (D) COBYLA from best
    xb0 = best["x"].copy()
    for scale in (0.05, 0.01):
        for k in range(4):
            x0 = np.clip(xb0 + scale * g.standard_normal(d) * (k > 0), 0, 1)
            cons = [{"type": "ineq", "fun": con}] + [{"type": "ineq", "fun": (lambda z, i=i: z[i])} for i in range(d)] + [{"type": "ineq", "fun": (lambda z, i=i: 1 - z[i])} for i in range(d)]
            try:
                r = minimize(lambda z: -float(UC(np.clip(z, 0, 1))[0][0]), x0, method="COBYLA", constraints=cons, options={"maxiter": 3000, "rhobeg": scale, "tol": 1e-12})
                offer(r.x, "COBYLA")
            except Exception: pass
    # (E) polish
    before = best["u"]
    for sd in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 1e-4, 1e-5, 1e-6):
        for _ in range(10):
            P = np.clip(best["x"] + sd * g.standard_normal((4096, d)) * (g.random((4096, d)) < 0.6), 0, 1); u = feasU(P)
            if u.max() > best["u"]: best.update(u=float(u.max()), x=P[u.argmax()].copy(), by="polish")
        slsqp(best["x"], by="polish+SLSQP")
    res["E_polish_gain_s"] = (best["u"] - before) / s
    if name == "CRE24":
        # (F) enumerate rounding cells of x3 = 17 + 11 u3 (torch.round: half to even)
        cells = {}
        for k in range(17, 29):
            lo, hi = max(0.0, (k - 0.5 - 17) / 11), min(1.0, (k + 0.5 - 17) / 11); eps = 1e-12
            bnds = [(0, 1)] * d; bnds[2] = (lo + eps, hi - eps)
            lo_v, hi_v = np.zeros(d), np.ones(d); lo_v[2], hi_v[2] = lo + eps, hi - eps
            cb = -np.inf; cx = None
            Xc = g.random((300000, d)); Xc[:, 2] = lo + (hi - lo) * Xc[:, 2]; uc_ = feasU(Xc); nf = int(np.isfinite(uc_).sum())
            st = list(Xc[np.argsort(-uc_)[:25]]) if nf else []
            xd, ud = de(100 + k, NP=150, gens=500, lo=lo_v, hi=hi_v)
            if xd is not None: st.append(xd)
            for x0 in st:
                try:
                    r = minimize(fun, x0, jac=True, method="SLSQP", bounds=bnds, constraints=[{"type": "ineq", "fun": con, "jac": cjac}], options={"maxiter": 300, "ftol": 1e-14})
                    x = np.clip(r.x, [b[0] for b in bnds], [b[1] for b in bnds]); u = feasU(x)[0]
                    if u > cb: cb, cx = float(u), x.copy()
                except Exception: pass
            if cx is not None:
                for sd in (1e-2, 1e-3, 1e-4, 1e-5):  # polish inside the cell
                    for _ in range(6):
                        P = np.clip(cx + sd * g.standard_normal((4096, d)), lo_v, hi_v); u = feasU(P)
                        if u.max() > cb: cb, cx = float(u.max()), P[u.argmax()].copy()
                offer(cx, f"cell x3={k}")
            cells[k] = {"feasible_random": nf, "u_cell_opt": cb, "below_cached_s": (u_c - cb) / s, "x": None if cx is None else [round(float(a), 6) for a in cx]}
            print(f"   cell x3={k}: u3 in [{lo:.5f},{hi:.5f}] feasible random {nf}/300000, cell optimum {cb:.6f} = cached {'-' if cb<=u_c else '+'}{abs(u_c-cb)/s:.3f} s, x={cells[k]['x']}", flush=True)
        res["F_cells"] = cells
    res.update(cached_u_opt=u_c, cached_x=o["x_opt_native"], best_u=best["u"], best_x=[float(a) for a in best["x"]], best_by=best["by"], improvement_s=(best["u"] - u_c) / s, s=s,
               cached_feasible=bool(np.isfinite(feasU(np.array(o["x_opt_native"]))[0])), cached_recomputed=float(UC(np.array(o["x_opt_native"]))[0][0]))
    with torch.no_grad():
        cb_ = task.constraints(torch.tensor(best["x"])[None])[0]
    res["active_at_best(|c|<1e-4)"] = [int(j) for j in (cb_.abs() < 1e-4).nonzero().flatten()]; res["n_coords_on_boundary"] = int(((best["x"] < 1e-6) | (best["x"] > 1 - 1e-6)).sum())
    res["u_box_cached"] = o["u_box"]; res["pen_delta_s"] = task.pen_delta / s
    print(f"{name}: cached {u_c:.8f} | random {res['A_random_2^21']:.6f} | DE {['%.8f'%v for v in des]} | SLSQP best {res['C_SLSQP_best']:.8f} ({res['C_SLSQP_within_1e-6_of_best']}/{len(fin)} at best; local values below best [s]: {res['C_SLSQP_distinct_local_values_in_s']}) | "
          f"BEST {best['u']:.8f} by {best['by']} => improvement over cached {res['improvement_s']:+.5f} s | x_best {np.round(best['x'],5).tolist()} | active {res['active_at_best(|c|<1e-4)']} | on-boundary coords {res['n_coords_on_boundary']}/{d} | {time.time()-t0:.0f}s", flush=True)
    out[name] = res
    json.dump(out, open(__file__.replace(".py", f"_{'_'.join(sys.argv[2:])}.json"), "w"), indent=1, default=float)
