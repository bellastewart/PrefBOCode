#!/usr/bin/env python
"""Review of notes/40: share of ALL simulations (incl. initial) whose stress or disp outcome is < 0 ('cliff sims'), per arm, TRUSS72 cells. Log-only."""
import glob, json
R = "/pscratch/sd/i/istewart/prefbo_runs/v5_bopeprobs_C"
for cell in ["TRUSS72_chebyshev", "TRUSS72_target_then_min"]:
    for arm in ["ours_v3_knownS", "ours_v3", "sim_design_composite_v3_knownS", "sim_design_composite_v3", "bope"]:
        n = c = 0
        for f in glob.glob(f"{R}/{cell}_bump_*__{arm}__b100__s*.json"):
            for q in json.load(open(f))["queries"]:
                if q["type"] == "S":
                    n += 1; c += int(min(q["y"][1], q["y"][2]) < 0)
        print(f"{cell:26s} {arm:32s} cliff sims {c}/{n} = {100*c/max(n,1):.1f}%")
