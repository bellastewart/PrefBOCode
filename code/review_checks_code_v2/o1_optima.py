"""Try to beat every cached optimum / reference number in the snapshot's pmpbo/data (copy), with an independent search.
Lifted tasks are searched in an exact 8-dim reduction: x_j (j<4) = v_j, all other variables of group j = r_j  ->
z_j = A_jj v_j + (1-A_jj) r_j, U = g(h0(z)) + a(v); any feasible (z, v) of the full problem is of this form.
Also recomputes: best-corner regret (block-exhaustive over groups), and the RANGE of the 'BOPE floor' over the set of
maximisers of g(h(x)) of a lifted task (the cached floor is one arbitrary member of that set)."""
import os, sys, json, re, time, itertools, warnings
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy"))
warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(1)
from dataclasses import replace
from scipy.optimize import minimize, differential_evolution
from pmpbo.task import Task, TaskConfig
from pmpbo.problems import sobol

opt = json.load(open(os.path.join(HERE, "snapshot_copy/pmpbo/data/optima.json")))
refs = json.load(open(os.path.join(HERE, "snapshot_copy/pmpbo/data/refs.json")))
only = sys.argv[1] if len(sys.argv) > 1 else None
OUT = os.path.join(HERE, "o1_optima.jsonl")
done = {json.loads(l)["key"] for l in open(OUT)} if os.path.exists(OUT) else set()

def parse(key):
    parts = key.split("|"); h = json.loads(parts[0]); kw = dict(h); kw["a_coords"] = tuple(kw["a_coords"])
    for p in parts[1:]:
        k, v = p.split("=")
        if k == "lam": kw["lam"] = float(v)
        if k == "pad": kw["pad_d"] = None if v == "None" else int(v)
        if k == "lift": kw["lift_d"], kw["lift_seed"] = (int(t) for t in v.split(","))
    return TaskConfig(**kw)

def box_max(F, dim, seed, n_sobol=2**16, starts=48, de=True, extra=None):
    """maximise batched torch F over [0,1]^dim"""
    X = sobol(n_sobol, dim, seed)
    C = torch.tensor(list(itertools.product([0.0, 1.0], repeat=dim)), dtype=torch.double) if dim <= 12 else torch.empty(0, dim, dtype=torch.double)
    X = torch.cat([X, C] + ([extra] if extra is not None else []))
    with torch.no_grad(): v = torch.cat([F(c) for c in X.split(16384)])
    order = v.argsort(descending=True); bx, bu = X[order[0]].numpy().copy(), v[order[0]].item()
    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True); u = F(x[None])[0]; (g,) = torch.autograd.grad(u, x); return -u.item(), -g.numpy()
    for i in order[:starts]:
        r = minimize(fun, X[i].numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * dim, options={"maxiter": 2000, "ftol": 1e-15, "gtol": 1e-11})
        xr = np.clip(r.x, 0, 1)
        with torch.no_grad(): ur = F(torch.tensor(xr)[None]).item()
        if ur > bu: bx, bu = xr, ur
    if de:
        def fb(Z):
            with torch.no_grad(): return -F(torch.tensor(Z.T)).numpy()
        r = differential_evolution(fb, [(0, 1)] * dim, seed=seed % 2**31, popsize=40, maxiter=300, tol=1e-12, vectorized=True, updating="deferred", polish=False)
        r2 = minimize(fun, r.x, jac=True, method="L-BFGS-B", bounds=[(0, 1)] * dim, options={"maxiter": 2000, "ftol": 1e-15, "gtol": 1e-11})
        xr = np.clip(r2.x, 0, 1)
        with torch.no_grad(): ur = F(torch.tensor(xr)[None]).item()
        if ur > bu: bx, bu = xr, ur
    return bx, bu

for key in sorted(opt):
    if '"CTS1"' in key or key in done or (only and only not in key): continue
    t0 = time.time(); cfg = parse(key); assert cfg.key() == key, (cfg.key(), key)
    task = Task(cfg); c = opt[key]; rec = {"key": key, "cached_u_opt": c["u_opt"], "s": task.s}
    if task.A is None:
        d0 = task.d_native
        def F(Xn):
            if task.D > d0: Xn = torch.cat([Xn, torch.full((*Xn.shape[:-1], task.D - d0), 0.5, dtype=Xn.dtype)], -1)
            return task.U(Xn)
        bx, bu = box_max(F, d0, 987654321)
        rec.update(my_u_opt=bu, my_x=bx.tolist())
    else:
        nat = Task(replace(cfg, lift_d=None)); A = task.A; d0, D = task.d_native, task.D
        ajj = torch.diagonal(A[:, :d0]).clone(); grp = (A > 0).double().argmax(0)
        def split(W): return W[..., :d0], W[..., d0:]   # v, r
        def F(W):
            v, r = split(W); z = ajj * v + (1 - ajj) * r
            return nat.g(nat.h(z)) + nat.a(v)
        def lift(w):
            w = torch.as_tensor(w); v, r = split(w); x = r[grp].clone(); x[:d0] = v; return x
        # extra starts: cached optimum mapped to the reduction
        xc = torch.tensor(c["x_opt_native"], dtype=torch.double); zc = A @ xc; vc = xc[:d0]; rc = ((zc - ajj * vc) / (1 - ajj)).clamp(0, 1)
        bx, bu = box_max(F, 2 * d0, 987654321, extra=torch.cat([vc, rc])[None])
        with torch.no_grad(): ufull = task.U(lift(bx)[None]).item()
        rec.update(my_u_opt=bu, my_u_full_check=ufull, my_x=lift(bx).tolist(), u_upper=c.get("u_upper"))
        # ---- BOPE-floor range over argmax g(h): z = z0 fixed, v free subject to feasibility
        z0x, g0 = box_max(lambda Z: nat.g(nat.h(Z)), d0, 1234567, n_sobol=2**15, de=False)
        z0 = torch.tensor(z0x); lo = ((z0 - (1 - ajj)) / ajj).clamp(0, 1); hi = (z0 / ajj).clamp(0, 1)
        V = lo + (hi - lo) * sobol(2**15, d0, 99)
        with torch.no_grad(): av = nat.a(V)
        rec.update(g0=g0, floor_best_member=bu - (g0 + av.max().item()), floor_worst_member=bu - (g0 + av.min().item()), floor_mean_member=bu - (g0 + av.mean().item()),
                   v_feasible_width=(hi - lo).tolist())
        # ---- best corner, block-exhaustive over groups (exact per block), many restarts
        groups = [[j] + [i for i in range(d0, D) if grp[i] == j] for j in range(d0)]
        gen = torch.Generator().manual_seed(5)
        def Ux(X):
            with torch.no_grad(): return task.U(X)
        best_c = -1e9
        V0 = (torch.rand(4096, D, generator=gen) < 0.5).double(); u0 = Ux(V0)
        for x in V0[u0.topk(24).indices]:
            x = x.clone(); cur = Ux(x[None]).item()
            for sweep in range(6):
                imp = False
                for gidx in groups:
                    combos = torch.tensor(list(itertools.product([0.0, 1.0], repeat=len(gidx))), dtype=torch.double)
                    Xc = x.repeat(len(combos), 1); Xc[:, gidx] = combos; uc = Ux(Xc); j = int(uc.argmax())
                    if uc[j].item() > cur + 1e-14: x, cur, imp = Xc[j].clone(), uc[j].item(), True
                if not imp: break
            best_c = max(best_c, cur)
        rec["my_best_corner_regret_vs_cached_uopt"] = c["u_opt"] - best_c
    r = refs.get(key)
    if r: rec.update(cached_best_corner=r["best_corner_regret"], cached_corner_exact=r["best_corner_exact"], cached_bope_floor=r["bope_floor"])
    rec["improve_over_cached"] = rec["my_u_opt"] - c["u_opt"]; rec["improve_in_s"] = rec["improve_over_cached"] / task.s; rec["sec"] = time.time() - t0
    open(OUT, "a").write(json.dumps(rec) + "\n")
    print(f"{rec['improve_in_s']:+.4f} s  {rec['improve_over_cached']:+.3e}  {key[:200]}", flush=True)
