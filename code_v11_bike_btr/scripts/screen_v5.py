#!/usr/bin/env python
"""Suite screening (notes/18). For each candidate (problem, g, a, a_coords, lift_d) it
  1. finds the lambda at which the cost of ignoring a (regret, under U, of the cached maximiser of g(h)) equals
     TARGET noise scales (bisection with an own quick optimiser; lambda rounded to 3 significant digits), and
  2. computes, with the PACKAGE's own cached optimum / reference numbers at that rounded lambda (the numbers the runs
     will carry in their logs), the screening columns, plus the range of the cost over the set of near-maximisers of
     g(h) (g(h) >= max - NEAR_TOL * s; SLSQP in both directions from several starts) and an independent check of u_opt.
Nothing in the snapshot's package is modified; only its data/ caches are written (by its own functions).

    python screen.py --problems RE37 RE33 --out screening/rows_x.json [--coords 0,1,2] [--lift-ds 0 10 20] [--lams 1]
"""
import argparse, json, os, sys, time, warnings
warnings.filterwarnings("ignore")
SNAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, SNAP)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, torch
torch.set_num_threads(1)
from scipy.optimize import minimize
from dataclasses import replace
from pmpbo.problems import sobol, get_problem
from pmpbo.scoring import get_optimum, get_refs
from pmpbo.task import Task, TaskConfig
from pmpbo.util import code_version

TARGET, TOL, NEAR_TOL = 10.0, 0.2, 0.1
LAM_LO, LAM_HI = 0.05, 20.0
GS = ["chebyshev", "target_then_min", "priority"]


def r3(x):
    return float(f"{x:.3g}")


def polish(f, x0, D, sign=1.0, grad=True):
    """maximise sign*f from x0 by L-BFGS-B in the cube; returns (x, f(x))."""
    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=grad)
        u = f(x.unsqueeze(0)).squeeze(0)
        if grad:
            (g,) = torch.autograd.grad(u, x)
            return -sign * u.item(), -sign * g.numpy()
        return -sign * u.item()
    res = minimize(fun, np.asarray(x0, dtype=float), jac=grad, method="L-BFGS-B", bounds=[(0, 1)] * D, options={"maxiter": 300 if grad else 40})
    x = np.clip(res.x, 0, 1)
    with torch.no_grad():
        return x, float(f(torch.tensor(x).unsqueeze(0)))


def starts_for(t0, n):
    """design sample in the task's cube: Sobol, plus (lifted) group-constant embeddings of native Sobol points."""
    X = sobol(n, t0.D, 11)
    if t0.A is not None:
        grp = (t0.A > 0).double().argmax(0)
        Z = sobol(n, t0.d_native, 12)
        X = torch.cat([X, Z[:, grp]])
        # a-variables free, rest of each group compensating is found by the polish
    return X


def screen_one(problem, g, a, coords, lift_d, lam_fixed=None, n=2**15):
    row = dict(problem=problem, g=g, a=a, a_coords=list(coords) if a == "bump" else None, lift_d=lift_d)
    mk = lambda lam: TaskConfig(problem=problem, g=g, a=a, a_coords=tuple(coords), lam=lam, lift_d=lift_d)
    t0 = Task(mk(0.0))
    grad = t0.prob.differentiable
    D, s = t0.D, t0.s
    row.update(d=D, d_native=t0.d_native, m=t0.m, m_total=t0.prob.m_total, s=s, std_g=t0.std_g, c_a=t0.c_a, differentiable=grad,
               d_a=(len(coords) if a == "bump" else None))
    x1 = torch.full((1, t0.d_native), 0.37, dtype=torch.double)
    tt = time.time(); [t0.prob.raw(x1) for _ in range(20)]; row["eval_ms_single"] = (time.time() - tt) / 20 * 1e3
    X = starts_for(t0, n)
    with torch.no_grad():
        h, araw = t0._h_a(X)
        gh, A = t0.g(h), t0.c_a * araw
    tt = time.time()
    with torch.no_grad():
        t0.h(X[:4096])
    row["eval_ms_batch4096"] = (time.time() - tt) * 1e3
    o0 = get_optimum(t0)
    x0 = torch.tensor(o0["x_opt_native"], dtype=torch.double)
    if t0.A is None and D > t0.d_native:
        x0 = torch.cat([x0, torch.full((D - t0.d_native,), 0.5, dtype=torch.double)])
    gmax = o0["u_opt"]
    with torch.no_grad():
        h0, ar0 = t0._h_a(x0.unsqueeze(0))
        gh0, A0 = float(t0.g(h0)), float(t0.c_a * ar0)
    row["gh_max"] = gmax

    def umax(lam, npol=2):
        U = gh + lam * A
        tl = Task(mk(lam))
        best = float(U.max())
        for i in U.topk(npol).indices:
            best = max(best, polish(tl.U, X[i].numpy(), D, grad=grad)[1])
        return best

    cost = lambda lam: (umax(lam) - (gh0 + lam * A0)) / s
    if lam_fixed is None:
        chi = cost(LAM_HI)
        if chi < TARGET:
            row.update(lam=None, matched=False, why=f"cost at lambda={LAM_HI:g} is {chi:.2f} s < {TARGET:g} s")
            return row
        lo, hi = LAM_LO, LAM_HI
        if cost(lo) > TARGET:
            row.update(lam=None, matched=False, why=f"cost at lambda={LAM_LO:g} already > {TARGET:g} s")
            return row
        for _ in range(11):
            mid = (lo * hi) ** 0.5
            lo, hi = (mid, hi) if cost(mid) < TARGET else (lo, mid)
        lam = r3((lo * hi) ** 0.5)
    else:
        lam = lam_fixed
    row["lam"] = lam
    # ---- official numbers at the rounded lambda (package caches; what the runs will log)
    t = Task(mk(lam))
    o, r = get_optimum(t), get_refs(t)
    u_opt = o["u_opt"]
    Xs = sobol(4096, D, 7)
    with torch.no_grad():
        Us = t.U(Xs)
    perm = torch.randperm(len(Us), generator=torch.Generator().manual_seed(0))
    xo = torch.tensor(o["x_opt_native"])
    with torch.no_grad():  # v5: regret of the cube centre (review notes/22: a native task where the centre ties all methods)
        row["centre_s"] = (u_opt - float(t.U(torch.full((1, D), 0.5, dtype=torch.double)))) / s
    row.update(key=t.cfg.key(), short=t.cfg.short(), u_opt=u_opt, sdU_s=Us.std().item() / s,
               err_random=torch.sigmoid(-(Us - Us[perm]).abs() / s).mean().item(),
               cost_s=r["bope_floor"] / s, corner_s=r["best_corner_regret"] / s, corner_exact=r["best_corner_exact"],
               n_boundary=int(((xo < 1e-3) | (xo > 1 - 1e-3)).sum()), boundary_share=float(((xo < 1e-3) | (xo > 1 - 1e-3)).double().mean()))
    # independent optimum check
    mine = umax(lam, npol=8)
    row["uopt_check_s"] = (mine - u_opt) / s  # > 0: the cached optimum was beaten
    # ---- cost range over near-maximisers of g(h)
    thr = gmax - NEAR_TOL * s
    ghf = lambda x: t0.g(t0.h(x))
    def con(z):
        with torch.no_grad():
            return float(ghf(torch.tensor(z).unsqueeze(0))) - thr
    def conj(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        (gr,) = torch.autograd.grad(ghf(x.unsqueeze(0)).squeeze(0), x)
        return gr.numpy()
    st = [x0.numpy()] + [polish(ghf, X[i].numpy(), D, grad=grad)[0] for i in gh.topk(6).indices]
    vals = []
    with torch.no_grad():
        near = gh >= thr
        if bool(near.any()):
            vals += (gh[near] + lam * A[near]).tolist()
    for z0 in st:
        if con(z0) < -1e-9:
            continue
        vals.append(float(t.U(torch.tensor(z0).unsqueeze(0))))
        for sign in (1.0, -1.0):
            def fun(z):
                x = torch.tensor(z, dtype=torch.double, requires_grad=grad)
                u = t.U(x.unsqueeze(0)).squeeze(0)
                if grad:
                    (gr,) = torch.autograd.grad(u, x)
                    return -sign * u.item(), -sign * gr.numpy()
                return -sign * u.item()
            try:
                res = minimize(fun, z0, jac=grad, method="SLSQP", bounds=[(0, 1)] * D,
                               constraints=[{"type": "ineq", "fun": con, **({"jac": conj} if grad else {})}], options={"maxiter": 200, "ftol": 1e-12})
                z = np.clip(res.x, 0, 1)
                if con(z) >= -1e-3 * s:
                    vals.append(float(t.U(torch.tensor(z).unsqueeze(0))))
            except Exception:  # noqa: BLE001
                pass
    row.update(cost_min_s=(u_opt - max(vals)) / s, cost_max_s=(u_opt - min(vals)) / s, n_near_starts=len(st))
    ok_cost = abs(row["cost_s"] - TARGET) <= TOL * TARGET if lam_fixed is None else row["cost_s"] >= 3
    checks = {"cost matched (10 s ± 20%)" if lam_fixed is None else "cost >= 3 s": ok_cost, "min cost over near-maximisers >= 3 s": row["cost_min_s"] >= 3,
              "best corner >= 3 s" if r["best_corner_exact"] else "best corner (bound) >= 4 s": row["corner_s"] >= (3 if r["best_corner_exact"] else 4),
              "2 <= sd(U)/s <= 30": 2 <= row["sdU_s"] <= 30, "cube centre >= 3 s": row["centre_s"] >= 3, "cached optimum not beaten (> 0.01 s)": row["uopt_check_s"] <= 0.01}
    row["matched"] = lam_fixed is None
    row["fails"] = [k for k, v in checks.items() if not v]
    row["pass"] = not row["fails"]
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--problems", nargs="+", required=True)
    ap.add_argument("--gs", nargs="+", default=GS)
    ap.add_argument("--kinds", nargs="+", default=["held_back", "bump"])
    ap.add_argument("--coords", nargs="+", default=["0,1,2"], help="bump coordinate sets, e.g. 0,1,2 1 0,1")
    ap.add_argument("--lift-ds", type=int, nargs="*", default=[0])
    ap.add_argument("--lams", type=float, nargs="*", default=[], help="additional fixed lambdas (not matched)")
    ap.add_argument("--no-match", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = []
    for p in a.problems:
        try:
            prob = get_problem(p)
        except Exception as e:  # noqa: BLE001
            rows.append(dict(problem=p, error=f"{type(e).__name__}: {e}"[:300], **{"pass": False})); continue
        for kind in a.kinds:
            if kind == "held_back" and prob.m_total < 3:
                continue
            for cs in (a.coords if kind == "bump" else ["0,1"]):  # held_back: CLI default a_coords (0, 1) is part of the task key
                coords = tuple(int(c) for c in cs.split(","))
                if kind == "bump" and max(coords) >= prob.d:
                    continue
                for g in a.gs:
                    for ld in a.lift_ds:
                        for lf in ([] if a.no_match else [None]) + list(a.lams):
                            tt = time.time()
                            try:
                                row = screen_one(p, g, kind, coords, ld or None, lf)
                            except Exception as e:  # noqa: BLE001
                                import traceback; traceback.print_exc()
                                row = dict(problem=p, g=g, a=kind, a_coords=list(coords), lift_d=ld or None, error=f"{type(e).__name__}: {e}"[:300])
                                row["pass"] = False
                            row["screen_wall_s"] = time.time() - tt
                            row["code_version"] = code_version()
                            rows.append(row)
                            print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items() if k in
                                              ("problem", "g", "a", "a_coords", "lift_d", "d", "m", "lam", "cost_s", "cost_min_s", "cost_max_s", "corner_s", "centre_s", "sdU_s", "uopt_check_s", "pass", "fails", "why", "error", "screen_wall_s")}), flush=True)
                            json.dump(rows, open(a.out, "w"), indent=1)
    json.dump(rows, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
