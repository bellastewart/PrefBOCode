#!/usr/bin/env python
"""Task-level reference numbers for the baselines of notes/21 (computed from the HIDDEN functions only; no method run).

For each of the 24 frozen breadth tasks (suite/frozen_breadth.json), in units of the task's noise scale s:

  cost      existing BOPE floor (regret of the cached maximiser of g(h)) and best-corner regret (from the package's refs)
  r1        "Pareto floor": U* - max U over the non-dominated subset of a dense Sobol sample of the design space
            (2^15 and 2^17 points + the cached optima). The non-dominated subset of a finite sample is a THICKENED
            front (it thins as n grows), so this estimate is, if anything, favourable to mobo_then_pick.
  r1_sobol  the same for the non-dominated subset of the N Sobol designs sobol(N, d, seed), seeds 0-19, for
            N = N_default = 2(d+1) + 50 and N = N_generous (see GENEROUS): what "random designs, then keep the front" gives.
  R1        random_then_pick floor: U* - max U over ALL N Sobol designs (the designs the method will actually use),
            seeds 0-19.
  r2        "top-k floor" of bope_then_pick: U* - max U over the k best designs by TRUE g(h), diversified exactly as
            B2 does it (greedy in decreasing g(h), a design is accepted when its sup-norm distance to every accepted
            design is >= SEP), k in {5, 10, 20}, SEP = 0.1 (the B2 setting) and 0.05 / 0.2 for sensitivity.
  r3        regret under U of the proxy's own optimum, for the proxies of residual_two_phase / fixed_weight_mobo:
            equal-weight linear, equal-weight augmented Chebyshev, and the true g (= BOPE floor, recomputed here
            on the dense sample as a check of the cached number).

    python reference_numbers.py [--recompute]   first pass  ->  reference_numbers.{json,csv,md}
    python reference_refine.py                  second pass (dominance-tested r1, r2 from the method's own pool); see there
    python stage1_fronts.py ...                 r1 of the fronts the stage-1 code produces; merged by either script
"""
import json, os, sys, warnings

warnings.filterwarnings("ignore")
SNAP = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines"
sys.path.insert(0, SNAP)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, torch

torch.set_num_threads(1)
from botorch.utils.multi_objective.pareto import is_non_dominated
from scipy.optimize import minimize
from pmpbo.problems import sobol
from pmpbo.scoring import get_optimum, get_refs
from pmpbo.task import Task, TaskConfig

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = "/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"
SEEDS = range(20)
GENEROUS = 4  # N_generous = GENEROUS * N_default (the rule of notes/21)
SEP = 0.1
DENSE_SEED = 777


def n_default(d, budget=100):
    return 2 * (d + 1) + budget // 2


def p_linear(Y):
    return Y.mean(-1)


def p_chebyshev(Y, rho=0.05):
    """equal-weight augmented Chebyshev with ideal point 1 on the normalised (larger-is-better) outcomes"""
    wl = (1.0 - Y) / Y.shape[-1]
    return -(wl.max(-1).values + rho * wl.sum(-1))


def greedy_topk(score, X, k, sep):
    """indices of the k best rows by score such that accepted rows are pairwise >= sep apart in sup norm"""
    order = score.argsort(descending=True)
    alive = torch.ones(len(X), dtype=torch.bool)
    out = []
    for i in order.tolist():
        if not alive[i]:
            continue
        out.append(i)
        if len(out) == k:
            break
        alive &= (X - X[i]).abs().max(-1).values >= sep
    return out


def polish_max(fn, x0, D, grad):
    def f(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=grad)
        v = fn(x.unsqueeze(0)).squeeze(0)
        if grad:
            (g,) = torch.autograd.grad(v, x)
            return -v.item(), -g.numpy()
        return -v.item()

    res = minimize(f, x0.numpy(), jac=grad, method="L-BFGS-B", bounds=[(0, 1)] * D, options={"maxiter": 200 if grad else 30})
    return torch.tensor(np.clip(res.x, 0, 1), dtype=torch.double)


def one_task(t):
    cfg = TaskConfig(problem=t["problem"], g=t["g"], a=t["a"], a_coords=tuple(t["a_coords"] or (0, 1)), lam=t["lam"])
    task = Task(cfg)
    assert cfg.key() == t["key"], (cfg.key(), t["key"])
    D, m, s = task.D, task.m, task.s
    u_opt, refs = get_optimum(task)["u_opt"], get_refs(task)
    assert abs(u_opt - t["u_opt"]) < 1e-12
    row = dict(problem=t["problem"], g=t["g"], a=t["a"], d=D, m=m, lam=t["lam"], s=s, short=t["short"],
               bope_floor=refs["bope_floor"] / s, best_corner=refs["best_corner_regret"] / s,
               N_default=n_default(D), N_generous=GENEROUS * n_default(D))
    x_opt = torch.tensor(get_optimum(task)["x_opt_native"], dtype=torch.double)
    from dataclasses import replace
    x_g = torch.tensor(get_optimum(Task(replace(cfg, lam=0.0)))["x_opt_native"], dtype=torch.double)
    reg = lambda U: (u_opt - float(U)) / s  # noqa: E731

    # ---- dense sample
    for logn in (15, 17):
        X = torch.cat([sobol(2**logn, D, DENSE_SEED), x_opt[None], x_g[None]])
        with torch.no_grad():
            H = torch.cat([task.h(c) for c in X.split(16384)])
            U = torch.cat([task.U(c) for c in X.split(16384)])
            G = task.g(H)
        nd = is_non_dominated(H)
        row[f"r1_true_2e{logn}"] = reg(U[nd].max())
        row[f"front_frac_2e{logn}"] = float(nd.double().mean())
    row["dense_best"] = reg(U.max())  # sanity: must be >= 0 and small
    # how much of the front is within 1 s / 3 s of the optimum (does a noisy engineer have room to land well?)
    Und = (u_opt - U[nd]) / s
    row["front_share_lt1"], row["front_share_lt3"] = float((Und < 1).double().mean()), float((Und < 3).double().mean())

    # ---- r2: top-k by true g(h), diversified
    for sep in (0.05, 0.1, 0.2):
        idx = greedy_topk(G, X, 20, sep)
        for k in (5, 10, 20):
            row[f"r2_k{k}_sep{sep:g}"] = reg(U[idx[:k]].max())
    row["r2_k1"] = reg(U[G.argmax()])

    # ---- r3: proxies' own optima
    grad = task.prob.differentiable
    for name, p in (("lin", p_linear), ("cheb", p_chebyshev), ("trueg", task.g)):
        P = p(H)
        best = X[P.topk(4).indices]
        cands = [x for x in best]
        if name != "cheb":  # the max in the Chebyshev scalarisation is not smooth; keep the dense-sample argmax
            cands += [polish_max(lambda Z: p(task.h(Z)), x, D, grad) for x in best]
        C = torch.stack(cands)
        with torch.no_grad():
            pc = p(task.h(C))
            # set-valued argmax: report the regret of the argmax and the range over candidates within 1e-6 of it
            top = pc >= pc.max() - 1e-9
            row[f"r3_{name}"] = reg(task.U(C[pc.argmax()][None]))
            # near-maximisers of the proxy in the dense sample (within 0.1 s of the proxy's max in proxy units, for trueg
            # this is the suite's own 'near-maximiser' set): range of the regret
            if name == "trueg":
                near = G >= G.max() - 0.1 * s
                row["r3_trueg_near_min"], row["r3_trueg_near_max"] = reg(U[near].max()), reg(U[near].min())

    # ---- Sobol designs the methods will use
    for tag, N in (("def", row["N_default"]), ("gen", row["N_generous"])):
        best_all, best_nd, n_nd = [], [], []
        for seed in SEEDS:
            Xs = sobol(N, D, seed)
            with torch.no_grad():
                Hs, Us = task.h(Xs), task.U(Xs)
            nds = is_non_dominated(Hs)
            best_all.append(reg(Us.max()))
            best_nd.append(reg(Us[nds].max()))
            n_nd.append(int(nds.sum()))
        row[f"R1_{tag}_mean"], row[f"R1_{tag}_med"], row[f"R1_{tag}_max"] = float(np.mean(best_all)), float(np.median(best_all)), float(np.max(best_all))
        row[f"r1_sobol_{tag}_mean"], row[f"r1_sobol_{tag}_med"] = float(np.mean(best_nd)), float(np.median(best_nd))
        row[f"n_front_sobol_{tag}"] = float(np.mean(n_nd))
    return row


def cls(v):
    return "<1" if v < 1 else ("1-3" if v < 3 else ">=3")


def attach_stage1(rows, path=None):
    """floors of the fronts actually produced by the stage-1 code of mobo_then_pick (stage1_fronts.py; no human involved)"""
    path = path or os.path.join(HERE, "stage1_fronts.json")
    if not os.path.exists(path):
        return
    st = json.load(open(path))
    for r in rows:
        for tag in ("def", "gen"):
            v = [e["floor_s"] for e in st if e["short"] == r["short"] and e["tag"] == tag]
            nf = [e["n_front"] for e in st if e["short"] == r["short"] and e["tag"] == tag]
            if v:
                r[f"r1_mobo_{tag}_mean"], r[f"r1_mobo_{tag}_n"], r[f"n_front_mobo_{tag}"] = float(np.mean(v)), len(v), float(np.mean(nf))


COLS = [("BOPE floor", "bope_floor"), ("corner", "best_corner"), ("x* dominated by (outcome units)", "xopt_dom_margin"), ("r1 sample front 2^17 (optimistic)", "r1_true_2e17"), ("r1 projected front (upper bound)", "r1_proj"),
        ("r1 MOBO N_def", "r1_mobo_def_mean"), ("r1 MOBO N_gen", "r1_mobo_gen_mean"), ("r1 Sobol-front N_def", "r1_sobol_def_mean"),
        ("r1 Sobol-front N_gen", "r1_sobol_gen_mean"), ("R1 best-of-N_def", "R1_def_mean"), ("R1 best-of-N_gen", "R1_gen_mean"),
        ("r2 k=5", "r2_k5_sep0.1"), ("r2 k=10", "r2_k10_sep0.1"), ("r2 k=20", "r2_k20_sep0.1"), ("r3 lin", "r3_lin"), ("r3 cheb", "r3_cheb"), ("r3 true g", "r3_trueg")]


def render(rows):
    json.dump(rows, open(os.path.join(HERE, "reference_numbers.json"), "w"), indent=1)
    keys = list(rows[0].keys())
    for r in rows:
        keys += [k for k in r if k not in keys]
    with open(os.path.join(HERE, "reference_numbers.csv"), "w") as f:
        f.write(",".join(keys) + "\n")
        for r in rows:
            f.write(",".join(str(r.get(k, "")) for k in keys) + "\n")

    def f1(r, k):
        v = r.get(k)
        if v is None:
            return "–"
        return f"{v:.3f}" if k == "xopt_dom_margin" else f"{v:.1f}"

    L = ["Regret in noise scales s (except the x* column: the largest amount by which some design improves EVERY measured outcome over the optimum x* of U, in normalised outcome units; 0 = x* is on the front).", "",
         "| # | task | d | m | N_def / N_gen | " + " | ".join(c[0] for c in COLS) + " |", "|" + " --- |" * (5 + len(COLS))]
    for i, r in enumerate(rows, 1):
        L.append(f"| {i} | {r['problem']} {r['g']} {'held-back' if r['a'] == 'held_back' else 'bump'} | {r['d']} | {r['m']} | {r['N_default']} / {r['N_generous']} | "
                 + " | ".join(f1(r, c[1]) for c in COLS) + " |")
    L += ["", "Counts over the 24 tasks (floor < 1 s / 1–3 s / ≥ 3 s):", ""]
    L += ["| reference | < 1 s | 1–3 s | ≥ 3 s |", "| --- | --- | --- | --- |"]
    for lab, k in COLS:
        if k == "xopt_dom_margin":
            continue
        v = [cls(r[k]) for r in rows if r.get(k) is not None]
        if v:
            L.append(f"| {lab} | {v.count('<1')} | {v.count('1-3')} | {v.count('>=3')} |" + (f" ({len(v)} tasks)" if len(v) < 24 else ""))
    open(os.path.join(HERE, "reference_numbers.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


def main():
    path = os.path.join(HERE, "reference_numbers.json")
    if os.path.exists(path) and "--recompute" not in sys.argv:
        rows = json.load(open(path))  # first pass is cached; reference_refine.py adds the second pass
    else:
        rows = [one_task(t) for t in json.load(open(FROZEN))["tasks"]]
    attach_stage1(rows)
    render(rows)


if __name__ == "__main__":
    main()
