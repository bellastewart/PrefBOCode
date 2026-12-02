"""Query forensics: self-duels / near-duplicate pairs, n_plausible trajectory, label rates vs truth. usage: q1_queries.py DIR..."""
import sys, json, glob, os, collections
import numpy as np
stat = collections.defaultdict(lambda: collections.Counter())
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        L = json.load(open(f)); m = os.path.basename(f).split("__")[1]
        if L.get("kind") == "oracle": continue
        D = len(L["x_opt"]) if "x_opt" in L else len(L["final"]["x_rec"])
        key = (os.path.basename(d), m, D)
        st = stat[key]; st["runs"] += 1
        for q in L["queries"]:
            if q["type"] == "D":
                st["D"] += 1
                dist = np.linalg.norm(np.array(q["x1"]) - np.array(q["x2"]))
                if dist == 0: st["D_self_duel(dist=0)"] += 1
                elif dist < 1e-3: st["D_dist<1e-3"] += 1
                elif dist < 1e-2: st["D_dist<1e-2"] += 1
            if q["type"] == "O":
                st["O"] += 1
                dist = np.linalg.norm(np.array(q["y1"]) - np.array(q["y2"]))
                if dist == 0: st["O_self_duel(dist=0)"] += 1
                elif dist < 1e-3: st["O_dist<1e-3"] += 1
        for r in L.get("rounds", []):
            if r["n_plausible"] <= 2: st["rounds_nplaus<=2"] += 1
            st["rounds"] += 1
        fs = L.get("fit_status", {})
        for k, v in fs.items():
            if k not in ("count", "ok"): st["fit:" + k[:40]] += v
for k in sorted(stat): print(k, dict(stat[k]))
