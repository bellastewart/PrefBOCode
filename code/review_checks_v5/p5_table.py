"""Recompute the round-3 development table from logs, rescoring every final recommendation from the task definition."""
import json, glob, os, sys, collections, math
import numpy as np, torch
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3")
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
dirs = ["/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev", "/global/u2/i/istewart/prefBO/results_v5/dev_r1"]
logs = collections.defaultdict(dict)
for d in dirs:
    for f in glob.glob(d + "/*__b100__s*.json"):
        L = json.load(open(f)); t = L["task"]; dd = t["lift_d"] or 4
        logs[(dd, L["method"]["name"])][L["seed"]] = L
tasks = {}
def task(t):
    k = json.dumps(t, sort_keys=True)
    if k not in tasks:
        tasks[k] = Task(TaskConfig(**{kk: (tuple(v) if kk == "a_coords" else v) for kk, v in t.items()}))
    return tasks[k]
maxerr = 0.0; R = {}
for (dd, m), S in sorted(logs.items()):
    rows = []
    for s, L in sorted(S.items()):
        T = task(L["task"]); x = torch.tensor(L["final"]["x_rec"], dtype=torch.double)[None]; xo = torch.tensor(L["x_opt"], dtype=torch.double)[None]
        with torch.no_grad():
            U = float(T.U(x)); Uo = float(T.U(xo)); gh = float(T.g(T.h(x))); gho = float(T.g(T.h(xo))); a = float(T.a(x)); ao = float(T.a(xo))
        s_ = T.s; reg = (Uo - U) / s_
        maxerr = max(maxerr, abs(reg - L["final"]["regret"] / L["noise_scale_s"]), abs(Uo - L["u_opt"]) / s_, abs((gho - gh) - L["final"]["regret_gh"]) / s_)
        fs = L.get("fit_status", {}); nfit = sum(v for k, v in fs.items() if k != "count")
        lim = sum(v for k, v in fs.items() if k.startswith("not_converged"))
        xr = np.array(L["final"]["x_rec"]); nonS = xr[3:]
        st2O = sum(1 for r in L.get("rounds", []) if r.get("stage") == 2 and r["action"] == "O")
        rows.append(dict(seed=s, reg=reg, gh=(gho - gh) / s_, a=(ao - a) / s_, NS=L["counts"]["N_S"], NO=L["counts"]["N_O"], fail=fs.get("count", 0),
                         other={k: v for k, v in fs.items() if k not in ("count", "ok") and not k.startswith("not_converged")}, lim=lim, nfit=max(nfit, 1),
                         t=L["timing"]["total"], bnd=float(((nonS < 1e-6) | (nonS > 1 - 1e-6)).mean()), st2O=st2O, code=L["code_version"]))
    R[(dd, m)] = rows
    r = np.array([w["reg"] for w in rows]); oth = collections.Counter()
    for w in rows: oth.update(w["other"])
    print(f"d={dd:2d} {m:32s} n={len(r):2d} seeds={[w['seed'] for w in rows]} reg={r.mean():.2f}±{r.std(ddof=1)/math.sqrt(len(r)):.2f} gh={np.mean([w['gh'] for w in rows]):.2f} a={np.mean([w['a'] for w in rows]):.2f} "
          f"N_S={np.mean([w['NS'] for w in rows]):.0f} N_O={np.mean([w['NO'] for w in rows]):.1f} st2_O={sum(w['st2O'] for w in rows)} fit_exc={sum(w['fail'] for w in rows)} other={dict(oth)} "
          f"limit%={100*sum(w['lim'] for w in rows)/sum(w['nfit'] for w in rows):.1f} t_max={max(w['t'] for w in rows):.0f}s nonS_at_bound={np.mean([w['bnd'] for w in rows]):.2f} code={set(w['code'] for w in rows)}")
print("max |recomputed - logged| (regret, u_opt, gh part) in s:", maxerr)
from scipy.stats import wilcoxon
def paired(dd, a, b):
    A = {w["seed"]: w["reg"] for w in R[(dd, a)]}; B = {w["seed"]: w["reg"] for w in R[(dd, b)]}
    ss = sorted(set(A) & set(B)); D = np.array([A[s] - B[s] for s in ss])
    p = wilcoxon(D, alternative="greater", method="exact").pvalue
    print(f"d={dd} {a} - {b}: {D.mean():+.2f} ± {D.std(ddof=1)/math.sqrt(len(D)):.2f} ({(D>0).sum()}/{len(D)}), exact one-sided Wilcoxon p={p:.4f}, min {D.min():+.2f}")
for dd in (4, 20, 50):
    paired(dd, "pbo_v3_knownS", "ours_v3_knownS"); paired(dd, "pbo_v3", "ours_v3_knownS"); paired(dd, "sim_design_composite_v3_knownS", "ours_v3_knownS"); paired(dd, "pbo_v3", "pbo_v3_knownS")
json.dump({f"{k[0]}|{k[1]}": v for k, v in R.items()}, open("p5_table.json", "w"))
