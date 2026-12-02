"""Check 3/8: recompute everything from logs (read-only). usage: python c3_logs.py <snapshot copy> <dir> [<dir> ...]
Per task x method: seeds, final regret/s (mean, SE, median), regret recomputed from x_rec with the snapshot's Task
(max abs diff to the logged one), min regret over all checkpoints, infeasible final recs, first comparison that shows a
feasible design (PBO), first feasible simulation (simulator methods), simulations (total / feasible / search / verify),
PBO hyperparameters at the end, number of final-recommendation coordinates on the cube boundary."""
import sys, glob, json, os, warnings
from collections import defaultdict
sys.path.insert(0, sys.argv[1]); warnings.filterwarnings("ignore")
import numpy as np, torch
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import Scorer
T = defaultdict(lambda: defaultdict(dict)); failed = []
for d in sys.argv[2:]:
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        try: L = json.load(open(f))
        except Exception: continue
        if L["task"].get("constrained"): T[L["task_key"]][L["cli"]["method"]][L["seed"]] = L
    failed += [os.path.basename(f) for f in glob.glob(os.path.join(d, "*.failed"))]
def ms(v):
    v = np.asarray(v, float)
    return "–" if len(v) == 0 else f"{v.mean():.2f} ± {(v.std(ddof=1)/np.sqrt(len(v)) if len(v)>1 else float('nan')):.2f}"
for key, meth in T.items():
    L0 = next(iter(next(iter(meth.values())).values())); task = Task(TaskConfig(**L0["task"])); sc = Scorer(task); s = task.s
    print(f"\n## {L0['task']['problem']} a={L0['task']['a']} lam={L0['task']['lam']} human={L0['task']['human']} margin={L0['task']['pen_margin']} | feasible {100*task.stats['feasible_fraction']:.2f}% | s={s:.4g} | "
          f"u_opt logged {sorted({round(L['u_opt'],6) for m in meth.values() for L in m.values()})} snapshot cache {sc.u_opt:.6f} | Delta/s logged {sorted({round(L['constraints']['pen_delta']/s,2) for m in meth.values() for L in m.values()})}")
    print("| method | n (seeds) | final regret/s | median | min regret/s any ckpt | max |logged - recomputed| /s | infeasible final | first cmp with a feasible design: median [min,max], never | first feasible sim (1-based): median [min,max], never | N_S total / feasible / search / verify | boundary coords of final rec | notes |")
    print("|" + "---|" * 12)
    R = {}
    for m, logs in sorted(meth.items()):
        seeds = sorted(logs); reg = []; rec_err = 0; mn = np.inf; inf = 0; firstc = []; firsts = []; ns = []; nb = []; notes = []
        for sd in seeds:
            L = logs[sd]; cps = L["checkpoints"]; shift = L.get("rescored", {}).get("shift", 0.0)
            reg.append(cps[-1]["regret"] / s)
            for cp in cps:
                x = torch.tensor(cp["x_rec"], dtype=torch.double)
                rec_err = max(rec_err, abs((L["u_opt"] - sc.utility(x)) - cp["regret"]) / s); mn = min(mn, cp["regret"] / s)
            inf += not cps[-1]["feasible"]
            duels = [q for q in L["queries"] if q["type"] in "OD" and q.get("x1") is not None]
            fc = [i + 1 for i, q in enumerate(duels) if q["feas1"] or q["feas2"]]; firstc.append(fc[0] if fc else np.inf)
            sims = [q for q in L["queries"] if q["type"] in ("S", "U")]; fs = [i + 1 for i, q in enumerate(sims) if q["feas"]]; firsts.append(fs[0] if fs else np.inf)
            fsim = L.get("feas_sims", {}); ns.append((len(sims), len(fs), fsim.get("feas_search", 0), fsim.get("feas_verify", 0)))
            xr = np.array(cps[-1]["x_rec"]); nb.append(int(((xr < 1e-3) | (xr > 1 - 1e-3)).sum()))
        R[m] = dict(zip(seeds, reg))
        def fmt(a):
            a = np.array(a, float); fin = a[np.isfinite(a)]
            return (f"{np.median(a):.0f} [{fin.min():.0f},{fin.max():.0f}]" if len(fin) else "–") + f", never {int((~np.isfinite(a)).sum())}/{len(a)}"
        h = logs[seeds[0]]["checkpoints"][-1].get("hyper", {}).get("pref")
        if h and "pbo" in m:
            os_ = [logs[sd]["checkpoints"][-1]["hyper"]["pref"]["outputscale"] for sd in seeds]; lsm = [min(logs[sd]["checkpoints"][-1]["hyper"]["pref"]["lengthscale"]) for sd in seeds]
            notes.append(f"final s2 median {np.median(os_):.1f} (max {max(os_):.0f}); min lengthscale median {np.median(lsm):.2f} (min {min(lsm):.3f})")
        nsa = np.array(ns, float).mean(0)
        print(f"| {m} | {len(seeds)} ({','.join(map(str,seeds))}) | {ms(reg)} | {np.median(reg):.2f} | {mn:.3f} | {rec_err:.1e} | {inf}/{len(seeds)} | {fmt(firstc) if 'oracle'!=m else '–'} | {fmt(firsts) if nsa[0] else '–'} | {nsa[0]:.0f} / {nsa[1]:.1f} / {nsa[2]:.1f} / {nsa[3]:.1f} | mean {np.mean(nb):.1f} of {task.D} | {'; '.join(notes)} |")
    print("\npaired differences (regret/s; negative = first better):")
    for a, b in [("ours_v2_beta1", "pbo_v2_beta1"), ("ours_v2_beta1", "pbo_eubo"), ("ours_v2_beta1", "bope"), ("ours_v2_beta1", "sim_design_composite_v2_beta1"), ("ours_v2_beta1", "pbo_v2_beta1_feasoracle"),
                 ("pbo_v2_beta1_feasoracle", "pbo_v2_beta1"), ("sim_design_composite_v2_beta1", "pbo_v2_beta1"), ("bope", "pbo_v2_beta1"), ("ours_v2_beta1", "ours_v2_beta1_noverify"), ("ours_v2_beta1", "ours_v2_beta1_nocon"), ("ours_v2_beta1", "oracle")]:
        if a in R and b in R:
            c = sorted(set(R[a]) & set(R[b]))
            if c:
                dlt = np.array([R[a][k] - R[b][k] for k in c]); se = dlt.std(ddof=1) / np.sqrt(len(c)) if len(c) > 1 else float("nan")
                print(f"  {a} − {b}: {dlt.mean():+.2f} ± {se:.2f} (n={len(c)}, t={dlt.mean()/se if se==se and se>0 else float('nan'):.1f}, first better {int((dlt<0).sum())}/{len(c)}, median {np.median(dlt):+.2f})")
if failed: print("\nFAILED records:", failed)
