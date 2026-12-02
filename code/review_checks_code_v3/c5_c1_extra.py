"""Extra diagnostics on the confirmation logs (read-only). usage: python c5_c1_extra.py <snapshot copy> <dir> ...
(a) preference-only methods: was a good design 'in hand'? feasible designs shown, whether they won, how often they were
    asked again, true regret of the best design shown vs regret of the final recommendation;
(b) simulator methods: recommendations declared admissible but infeasible; duplicated simulations; search simulations;
(c) CRE24: tooth-count cell (round(17 + 11 u3)) of every final recommendation and regret by cell."""
import sys, glob, json, os, warnings
from collections import defaultdict, Counter
sys.path.insert(0, sys.argv[1]); warnings.filterwarnings("ignore")
import numpy as np, torch
from pmpbo.task import Task, TaskConfig
T = defaultdict(lambda: defaultdict(dict))
for d in sys.argv[2:]:
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        L = json.load(open(f))
        T[(L["task"]["problem"], L["task"]["human"], L["task"]["pen_margin"])][L["cli"]["method"]][L["seed"]] = L
for (prob, human, margin), meth in sorted(T.items()):
    L0 = next(iter(next(iter(meth.values())).values())); task = Task(TaskConfig(**L0["task"])); s = task.s; u_opt = L0["u_opt"]
    print(f"\n## {prob} human={human} margin={margin:g}  (u_opt logged {u_opt:.6f}; Delta/s {L0['constraints']['pen_delta']/s:.1f})")
    for m, logs in sorted(meth.items()):
        seeds = sorted(logs); fin = np.array([logs[k]["checkpoints"][-1]["regret"] / s for k in seeds]); inf = sum(not logs[k]["checkpoints"][-1]["feasible"] for k in seeds)
        line = f"  {m:32s} n={len(seeds):2d} regret/s {fin.mean():6.2f} ± {fin.std(ddof=1)/np.sqrt(len(fin)):.2f} (median {np.median(fin):.2f}) infeasible final {inf}/{len(seeds)}"
        if m in ("pbo_v2_beta1", "pbo_eubo", "ours_v2_beta1_nocon"):
            nshown, best_shown, won, reasked, wasted, firstf = [], [], [], [], [], []
            for k in seeds:
                L = logs[k]; D = [q for q in L["queries"] if q["type"] == "D"]
                X = torch.tensor([q["x1"] for q in D] + [q["x2"] for q in D], dtype=torch.double)
                with torch.no_grad(): reg = (u_opt - task.U_c(X)).numpy() / s
                f = np.array([q["feas1"] for q in D] + [q["feas2"] for q in D])
                nshown.append(int(len({tuple(np.round(x, 9)) for x in X[torch.tensor(f)].numpy()})) if f.any() else 0)
                best_shown.append(reg.min())
                for i, q in enumerate(D):
                    for a, b, lab in (("feas1", "feas2", 1), ("feas2", "feas1", 0)):
                        if q[a] and not q[b]: won.append(q["label"] == lab)
                wasted.append(np.mean([not (q["feas1"] and q["feas2"]) for q in D]))
            best_shown = np.array(best_shown)
            line += (f" | runs shown >=1 feasible design {sum(n > 0 for n in nshown)}/{len(seeds)} (distinct feasible designs shown per run: median {np.median(nshown):.0f}, max {max(nshown)})"
                     f" | feasible-vs-infeasible duels won by the feasible design {sum(won)}/{len(won)}"
                     f" | best design SHOWN: regret/s {best_shown.mean():.2f} (median {np.median(best_shown):.2f}); final rec worse than best shown by > 2 s in {int((fin - best_shown > 2).sum())}/{len(seeds)} runs, by > 10 s in {int((fin - best_shown > 10).sum())}"
                     f" | duels with an infeasible design {np.mean(wasted):.2f}")
        if logs[seeds[0]].get("counts", {}).get("N_S", 0) and m != "oracle":
            bad_adm = n_cp = n_notadm = dup = srch = 0
            for k in seeds:
                L = logs[k]
                for cp in L["checkpoints"]:
                    ra = cp.get("hyper", {}).get("rec_admissible"); n_cp += 1
                    if ra is True and not cp["feasible"]: bad_adm += 1
                    if ra is False: n_notadm += 1
                xs = [tuple(np.round(q["x"], 10)) for q in L["queries"] if q["type"] == "S"]; dup += len(xs) - len(set(xs)); srch += L.get("feas_sims", {}).get("feas_search", 0)
            viol = [logs[k]["checkpoints"][-1]["violation"] for k in seeds if not logs[k]["checkpoints"][-1]["feasible"]]
            line += f" | checkpoints: declared admissible (PoF>=0.95) but infeasible {bad_adm}/{n_cp}, not admissible {n_notadm}/{n_cp}; duplicated simulations {dup}; search sims {srch}" + (f"; violation of infeasible final recs: {np.round(viol, 4).tolist()}" if viol else "")
        if prob == "CRE24":
            cells = [int(round(17 + 11 * logs[k]["checkpoints"][-1]["x_rec"][2])) for k in seeds]; c = Counter(cells)
            line += " | teeth of final rec: " + ", ".join(f"{k}:{v} (regret {np.mean([fin[i] for i in range(len(seeds)) if cells[i]==k]):.2f})" for k, v in sorted(c.items()))
        print(line)
