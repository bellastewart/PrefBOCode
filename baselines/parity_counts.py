#!/usr/bin/env python
"""Parity-table columns that come from logs: comparisons actually asked and simulations used / when. Reads ONLY the
`counts`, `schedule`, `queries[*].type` fields of existing logs (breadth block and round-1 baselines; seeds 0-4 of the 24
frozen tasks). No regret is read. Output: parity_counts.json / printed table."""
import glob, json, os, re, sys
from collections import defaultdict

DIRS = {"/pscratch/sd/i/istewart/prefbo_runs/suite_breadth": ["ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "pbo_eubo", "bope"],
        "/pscratch/sd/i/istewart/prefbo_runs/suite_baselines": ["mobo_then_pick", "mobo_then_pick_sched", "random_then_pick", "bope_then_pick", "residual_two_phase_lin",
                                                               "residual_two_phase_trueg", "fixed_weight_mobo"]}
out = {}
for d, methods in DIRS.items():
    for m in methods:
        rows = []
        for p in glob.glob(os.path.join(d, f"*__{m}__b100__s[0-4].json")):
            L = json.load(open(p))
            types = [q["type"] for q in L["queries"]]
            first = next((i for i, t in enumerate(types) if t in "OD"), len(types))
            c = L["counts"]
            rows.append((c["N_O"], c["N_D"], c["N_S"], sum(t == "S" for t in types[:first])))
        if not rows:
            continue
        z = list(zip(*rows))
        f = lambda v: f"{sum(v) / len(v):.1f} [{min(v)}–{max(v)}]"  # noqa: E731
        out[m] = dict(runs=len(rows), N_O=f(z[0]), N_D=f(z[1]), N_S=f(z[2]), N_S_before_first_comparison=f(z[3]), asked=f([a + b for a, b in zip(z[0], z[1])]))
        print(m, out[m], flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parity_counts.json"), "w"), indent=1)
