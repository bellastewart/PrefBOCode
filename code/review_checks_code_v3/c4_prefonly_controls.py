"""Check 2/3: what can be learned WITHOUT any model, (i) from the penalised human alone and (ii) from the simulator's
feasibility bit alone? Model-free controls, 300 seeds each, budget 60 duels (the pmpbo Human, same noise).
usage: python c4_prefonly_controls.py <snapshot copy> [pen_margin]

Preference-only (no simulator):
  koth_random   : winner-stays against a fresh uniform random design each duel; recommend the current winner.
  koth_local(σ) : winner-stays; challenger = winner + N(0, σ²) on every coordinate (clamped) w.p. 0.7, uniform random w.p. 0.3.
Simulator feasibility bit only + preferences (no constraint GP, no outcome model):
  simfeas_koth(n): rejection-sample uniform designs with the simulator until 61 feasible ones are found or n simulations are
                 spent (n = the simulation cap of ours = 2(d+1)+30, and n = 2000); winner-stays among the feasible ones;
                 if none is feasible recommend the least-violating simulated design.
Also printed: informativeness of the human about feasibility (pairs of uniformly random infeasible designs)."""
import sys, warnings, json
sys.path.insert(0, sys.argv[1]); warnings.filterwarnings("ignore")
import numpy as np, torch
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
margin = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
TASKS = {
 "CRE23": dict(problem="CRE23", a="bump", a_coords=(0,1,2,3), held_back=None, lam=1.0, constrained=True),
 "CRE31": dict(problem="CRE31", a="held_back", lam=4.0, constrained=True),
 "CRE32": dict(problem="CRE32", a="bump", a_coords=(0,1,2,3), held_back=None, lam=1.0, constrained=True),
 "CRE24": dict(problem="CRE24", a="bump", a_coords=(0,1,2,3), held_back=None, lam=2.0, constrained=True),
}
NSEED, B = 300, 60
out = {}
for name, kw in TASKS.items():
    task = Task(TaskConfig(**kw, pen_margin=margin)); d, s = task.D, task.s
    from pmpbo.scoring import get_optimum
    u_opt = get_optimum(task)["u_opt"]
    def Uc(X):
        with torch.no_grad(): return task.U_c(torch.as_tensor(X, dtype=torch.double).reshape(-1, d)).numpy()
    def feas(X):
        with torch.no_grad(): return task.feasible(torch.as_tensor(X, dtype=torch.double).reshape(-1, d)).numpy()
    def viol(X):
        with torch.no_grad(): return task.violation(torch.as_tensor(X, dtype=torch.double).reshape(-1, d)).numpy()
    # ---- informativeness of the human on infeasible pairs
    g = np.random.default_rng(0); X = g.random((200000, d)); f = feas(X); u = Uc(X); v = viol(X)
    Xi, ui, vi = X[~f], u[~f], v[~f]; n = len(Xi) // 2
    du = (ui[:n] - ui[n:2*n]) / s; dv = vi[:n] - vi[n:2*n]; p = 1 / (1 + np.exp(-np.clip(du, -50, 50)))
    ent = -(p * np.log2(np.clip(p, 1e-300, 1)) + (1 - p) * np.log2(np.clip(1 - p, 1e-300, 1)))
    p_less_viol = np.where(dv < 0, p, 1 - p)  # P(human prefers the design with the SMALLER violation)
    with torch.no_grad(): Ui = task.U(torch.tensor(Xi)).numpy()
    dU = (Ui[:n] - Ui[n:2*n]) / s; p_plain = 1 / (1 + np.exp(-np.clip(dU, -50, 50)))
    info = {"pen_delta_s": task.pen_delta / s, "sd_U_feasible_s": float(u[f].std() / s), "sd_Uc_all_s": float(u.std() / s), "sd_Uc_infeasible_s": float(ui.std() / s),
            "infeasible_pairs: P(answer nearly deterministic, p<0.02 or >0.98)": float(((p < 0.02) | (p > 0.98)).mean()), "infeasible_pairs: mean entropy bits": float(ent.mean()),
            "infeasible_pairs: P(human prefers smaller violation)": float(p_less_viol.mean()), "same under u_only human": float(np.where(dv < 0, p_plain, 1 - p_plain).mean()),
            "mixed pair: P(human prefers the feasible design)": float((1 / (1 + np.exp(-np.clip((u[f][:5000, None] - ui[None, :2000]) / s, -50, 50)))).mean()),
            "spearman(U_c, -violation) on infeasible": float(np.corrcoef(np.argsort(np.argsort(ui)), np.argsort(np.argsort(-vi)))[0, 1]),
            "best infeasible U_c regret_s": float((u_opt - ui.max()) / s), "median regret of a random feasible design_s": float(np.median(u_opt - u[f]) / s), "median regret of a random infeasible design_s": float(np.median(u_opt - ui) / s)}
    print(f"\n## {name} (pen_margin {margin:g}): feasible {100*f.mean():.2f} %"); [print(f"   {k}: {v_:.3f}") for k, v_ in info.items()]
    def duel(rng, ua, ub):  # True if a wins
        return rng.random() < 1 / (1 + np.exp(-np.clip((ua - ub) / s, -500, 500)))
    res = {}
    def run(strategy, **kw_):
        reg, fin_feas, first = [], [], []
        for sd in range(NSEED):
            rng = np.random.default_rng([sd, 99]); 
            if strategy.startswith("simfeas"):
                nsim = kw_["nsim"]; Xs = rng.random((nsim, d)); fs = feas(Xs); F = Xs[fs][:B + 1]
                if len(F) == 0:
                    xr = Xs[viol(Xs).argmin()]; reg.append((u_opt - Uc(xr)[0]) / s); fin_feas.append(False); first.append(np.inf); continue
                uF = Uc(F); w = 0
                for k in range(1, len(F)):
                    if not duel(rng, uF[w], uF[k]): w = k
                reg.append((u_opt - uF[w]) / s); fin_feas.append(True); first.append(int(np.argmax(fs)) + 1); continue
            x = rng.random(d); ux = Uc(x)[0]; fx = bool(feas(x)[0]); ff = 1 if fx else np.inf
            for k in range(B):
                if strategy == "koth_random" or rng.random() < 0.3: y = rng.random(d)
                else: y = np.clip(x + kw_["sigma"] * rng.standard_normal(d), 0, 1)
                uy = Uc(y)[0]; fy = bool(feas(y)[0])
                if fy and not np.isfinite(ff): ff = k + 1
                if not duel(rng, ux, uy): x, ux, fx = y, uy, fy
            reg.append((u_opt - ux) / s); fin_feas.append(fx); first.append(ff)
        reg, first = np.array(reg), np.array(first, float)
        return {"regret_mean": float(reg.mean()), "regret_se": float(reg.std(ddof=1) / np.sqrt(NSEED)), "regret_median": float(np.median(reg)), "final_feasible": float(np.mean(fin_feas)),
                "ever_saw_feasible": float(np.isfinite(first).mean()), "median_first_feasible": float(np.median(first))}
    cap = 2 * (d + 1) + B // 2
    for lab, st, kk in [("koth_random", "koth_random", {}), ("koth_local(0.1)", "koth_local", {"sigma": 0.1}), ("koth_local(0.2)", "koth_local", {"sigma": 0.2}), ("koth_local(0.3)", "koth_local", {"sigma": 0.3}),
                        (f"simfeas_koth(n={cap})", "simfeas", {"nsim": cap}), ("simfeas_koth(n=2000)", "simfeas", {"nsim": 2000})]:
        r = run(st, **kk); res[lab] = r
        print(f"   {lab:24s} regret/s {r['regret_mean']:6.2f} ± {r['regret_se']:.2f} (median {r['regret_median']:.2f}) | final rec feasible {100*r['final_feasible']:.0f} % | ever saw/found a feasible design {100*r['ever_saw_feasible']:.0f} % (median first at {r['median_first_feasible']:.0f})", flush=True)
    out[name] = {"info": info, "controls": res}
json.dump(out, open(__file__.replace(".py", f"_margin{margin:g}.json"), "w"), indent=1)
