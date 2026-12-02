"""Duplicated simulations in the confirmation logs (read-only): which step re-simulates an already simulated design?"""
import glob, json, sys
from collections import Counter
import numpy as np
c = Counter(); tot = Counter(); nrun = Counter()
for f in sorted(glob.glob("/pscratch/sd/i/istewart/prefbo_runs/v3_C1_constraints/*.json")):
    L = json.load(open(f)); m = L["cli"]["method"]; p = L["task"]["problem"]
    if not m.startswith(("ours", "sim_design")): continue
    seen = {}; nrun[(p, m)] += 1
    for q in L["queries"]:
        if q["type"] != "S": continue
        k = tuple(np.round(q["x"], 10)); tot[(p, m)] += 1
        if k in seen: c[(p, m, q["how"], "first was " + seen[k])] += 1
        else: seen[k] = q["how"]
for k, v in sorted(c.items()): print(k, v, f"(of {tot[k[:2]]} simulations in {nrun[k[:2]]} runs)")
