"""Self-duels (a design compared with itself) in v2-engine logs: where, when, and what the plausible set looked like. usage: q2_selfduel.py DIR..."""
import sys, json, glob, os, collections
import numpy as np
agg = collections.defaultdict(lambda: dict(runs=0, runs_with=0, n=0, D=0, when=[], reg_with=[], reg_without=[], npl=[], label1=0, atcorner=0))
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        L = json.load(open(f))
        if L.get("engine") != "v2": continue
        t = L["task"]; key = (os.path.basename(d), t["problem"], t["a"] + str(t["a_coords"]), t["lam"], t.get("lift_d"), t["target_err"], os.path.basename(f).split("__")[1])
        a = agg[key]; a["runs"] += 1
        hum = [q for q in L["queries"] if q["type"] in "OD"]
        rounds_h = [r for r in L["rounds"] if r["action"] != "S"]
        n = 0
        for i, q in enumerate(hum):
            if q["type"] == "D":
                a["D"] += 1
                if q["x1"] == q["x2"]:
                    n += 1; a["when"].append(i + 1); a["npl"].append(rounds_h[i]["n_plausible"]); a["label1"] += q["label"]
                    a["atcorner"] += all(v in (0.0, 1.0) for v in q["x1"])
        a["n"] += n; a["runs_with"] += n > 0
        (a["reg_with"] if n else a["reg_without"]).append(L["final"]["regret"])
print("cell | method | runs | runs with >=1 self-duel | self-duels / design duels | comparison index (median, min-max) | n_plausible at those rounds (median) | share at a cube corner | final regret runs with / without")
for k in sorted(agg, key=str):
    a = agg[k]
    if a["n"] == 0: continue
    print(f"{k[:6]} | {k[6]} | {a['runs']} | {a['runs_with']} | {a['n']}/{a['D']} ({100*a['n']/a['D']:.1f}%) | {np.median(a['when']):.0f} ({min(a['when'])}-{max(a['when'])}) | {np.median(a['npl']):.0f} | {a['atcorner']/a['n']:.2f} | "
          f"{np.mean(a['reg_with']):.4f} (n={len(a['reg_with'])}) / {np.mean(a['reg_without']) if a['reg_without'] else float('nan'):.4f} (n={len(a['reg_without'])})")
tot = collections.Counter(); totD = collections.Counter()
for k, a in agg.items(): tot[k[6]] += a["n"]; totD[k[6]] += a["D"]
print("totals:", {m: f"{tot[m]}/{totD[m]}" for m in sorted(tot)})
