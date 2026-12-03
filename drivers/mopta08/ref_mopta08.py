"""notes/68a step 3: heavy, method-free best-known reference for U on a screened MOPTA08 cell.
The true optimum of U cannot be certified (black box, 124 d, 68 nonlinear constraints inside h). This script computes
a best-known value u_ref with an explicit convergence check. Everything below was fixed before it was first run:
  starts: (R) 6 independent uniform-random designs (numpy seed 6801)          -- the convergence check uses these;
          (T) the 3 best of a fresh 2^13 Sobol sample (torch Sobol seed 6802);
          (P) the package's cached optimiser x_opt of this task (scoring.get_optimum).
  local search per start: L-BFGS-B on U with FD-autograd gradients (maxiter 700, maxcor 30, ftol 1e-15, gtol 1e-10),
          then one L-BFGS-B restart (maxiter 700) from its end point (fresh curvature memory).
  derivative-free check: CMA-ES (pycma 4.6.0) from the best end point, sigma0 = 0.02, popsize 32, 60,000 evaluations,
          bounds [0, 1]; guards against FD / line-search artefacts.
  order: P, R0..R5, T0..T2, CMA (resumable by label).
  convergence criterion: at least 3 of the 6 (R) starts end within 0.1 s of u_ref, and the package u_opt is within
          0.1 s of u_ref. u_ref = the best U over every design evaluated by this script and the package u_opt.
usage: python -B ref_mopta08.py WORKCOPY SCREEN_ROWS.json CELL OUT.json [--only R|T|P|CMA ...]"""
import json, os, sys, time
W = os.path.abspath(sys.argv[1]); ROWS = sys.argv[2]; CELL = sys.argv[3]; OUTF = os.path.abspath(sys.argv[4])
ONLY = sys.argv[sys.argv.index("--only") + 1:] if "--only" in sys.argv else ["R", "T", "P", "CMA"]
os.chdir(W); sys.path.insert(0, W)
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, torch
from scipy.optimize import minimize


def main():
    from pmpbo import mopta08_bin as MB
    from pmpbo.problems import sobol
    from pmpbo.scoring import get_optimum
    from pmpbo.task import Task, TaskConfig
    from pmpbo.util import code_version
    rows = [r for r in json.load(open(ROWS)) if r.get("cell") == CELL and r.get("lam") is not None]
    passed = [r for r in rows if r.get("prereg_pass")]
    # notes/68a s4: cell A failed only the "cached optimum not beaten" check; the reference search is run on the
    # first-choice row (lambda matched) so the lead can decide on the rule; the row's pass status is recorded.
    row = passed[-1] if passed else rows[0]
    t = Task(TaskConfig(problem="MOPTA08", g="chebyshev", a="bump", a_coords=tuple(row["a_coords"]), held_back=None, lam=row["lam"]))
    assert t.cfg.key() == row["key"], "task key differs from the screening row"
    s, D = t.s, t.D
    opt = get_optimum(t); u_pkg = opt["u_opt"]
    T0 = time.time()
    res = json.load(open(OUTF)) if os.path.exists(OUTF) else {"cell": CELL, "key": row["key"], "s": s, "u_pkg": u_pkg, "code_version": code_version(), "starts": [],
                                                    "screen_prereg_pass": row.get("prereg_pass"), "screen_fails": row.get("fails"), "a_coords": row["a_coords"], "lam": row["lam"]}
    best = {"u": u_pkg, "x": list(opt["x_opt_native"]), "from": "package"}
    for st in res["starts"]:
        if st["u"] > best["u"]:
            best = {"u": st["u"], "x": st["x"], "from": st["label"]}

    def U(x):
        with torch.no_grad():
            return float(t.U(torch.as_tensor(x, dtype=torch.double).reshape(1, -1)))

    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        u = t.U(x.unsqueeze(0)).squeeze(0)
        (g,) = torch.autograd.grad(u, x)
        return -u.item(), -g.numpy()

    def lbfgs(x0, label):
        tt, c0 = time.time(), MB.n_calls(); nit = 0
        x = np.clip(np.asarray(x0, dtype=float), 0, 1)
        for _ in range(2):
            r = minimize(fun, x, jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * D,
                         options={"maxiter": 700, "maxcor": 30, "ftol": 1e-15, "gtol": 1e-10})
            x = np.clip(r.x, 0, 1); nit += r.nit
        u = U(x)
        st = {"label": label, "u": u, "gap_s": None, "x": x.tolist(), "nit": nit, "msg": str(r.message), "wall_s": time.time() - tt,
              "calls": MB.n_calls() - c0, "u_start": U(x0)}
        res["starts"].append(st)
        print(json.dumps({k: v for k, v in st.items() if k != "x"}), flush=True)
        if u > best["u"]:
            best.update(u=u, x=x.tolist(), frm=label)
        json.dump(res, open(OUTF, "w"), indent=1)

    done = {st["label"] for st in res["starts"]}
    if "P" in ONLY and "P" not in done:
        lbfgs(np.array(opt["x_opt_native"]), "P")
    if "R" in ONLY:
        R = np.random.default_rng(6801).random((6, D))
        for i, x0 in enumerate(R):
            if f"R{i}" not in done:
                lbfgs(x0, f"R{i}")
    if "T" in ONLY:
        Xs = sobol(2**13, D, 6802)
        with torch.no_grad():
            Us = t.U(Xs)
        for i, j in enumerate(Us.topk(3).indices.tolist()):
            if f"T{i}" not in done:
                lbfgs(Xs[j].numpy(), f"T{i}")
    if "CMA" in ONLY and "CMA" not in done:
        import cma
        tt, c0 = time.time(), MB.n_calls()
        es = cma.CMAEvolutionStrategy(np.array(best["x"]), 0.02, {"bounds": [0, 1], "popsize": 32, "maxfevals": 60000, "seed": 6803, "verbose": -9})
        while not es.stop():
            P = es.ask()
            with torch.no_grad():
                f = (-t.U(torch.as_tensor(np.array(P), dtype=torch.double))).tolist()
            es.tell(P, f)
        xb = np.clip(es.result.xbest, 0, 1); u = U(xb)
        st = {"label": "CMA", "u": u, "x": xb.tolist(), "nit": int(es.result.iterations), "msg": str(es.stop()), "wall_s": time.time() - tt,
              "calls": MB.n_calls() - c0, "u_start": best["u"]}
        res["starts"].append(st); print(json.dumps({k: v for k, v in st.items() if k != "x"}), flush=True)
        if u > best["u"]:
            best.update(u=u, x=xb.tolist(), frm="CMA")
    u_ref = max([u_pkg] + [st["u"] for st in res["starts"]])
    for st in res["starts"]:
        st["gap_s"] = (u_ref - st["u"]) / s
    nR = sum(1 for st in res["starts"] if st["label"].startswith("R") and st["gap_s"] <= 0.1)
    res.update(u_ref=u_ref, x_ref=max(res["starts"], key=lambda st: st["u"])["x"] if res["starts"] and max(st["u"] for st in res["starts"]) >= u_pkg else opt["x_opt_native"],
               pkg_gap_s=(u_ref - u_pkg) / s, n_R_within_0p1s=nR,
               converged=bool(nR >= 3 and (u_ref - u_pkg) / s <= 0.1), wall_s_this_call=time.time() - T0)
    json.dump(res, open(OUTF, "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ("starts", "x_ref")}), flush=True)


if __name__ == "__main__":
    main()
