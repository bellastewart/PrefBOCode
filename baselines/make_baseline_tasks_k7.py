#!/usr/bin/env python
"""K7: the residual known-S arms validated after K6 (DEV_LEDGER entries 21-22), on EXACTLY the 23 frozen cells of
results_v5/tasks/K1_heldout_core.tasks (argument lines parsed from it, read only) x seeds 0-9, budget 100, checkpoints every
10, outputs under /pscratch/sd/i/istewart/prefbo_runs/v5_K7_residual_knownS/. Code: the frozen copy v2_584c521_baselines3
(hash a7c52214b133bf5b), the same as K6.

    python make_baseline_tasks_k7.py ARM [ARM ...]     -> tasks3/K7_residual_knownS.tasks, tasks3/K7_estimates.json
"""
import json, os, sys
from collections import defaultdict
from make_baseline_tasks3 import cells

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/pscratch/sd/i/istewart/prefbo_runs/v5_K7_residual_knownS"
T = json.load(open(os.path.join(HERE, "dev3", "timing_k7.json")))
NPAR = 126


def main(arms):
    C = cells()
    assert len(C) == 23
    sec = lambda m, d: T[m][str(d if d in (20, 50) else "small")]  # noqa: E731
    E = sorted(((c, m, s) for c in C for m in arms for s in range(10)), key=lambda e: -sec(e[1], e[0][1]))
    lines = [f"{c[0]} --method {m} --seed {s} --budget 100 --out {OUT} --checkpoint-every 10" for c, m, s in E]
    assert len(set(lines)) == len(lines)
    open(os.path.join(HERE, "tasks3", "K7_residual_knownS.tasks"), "w").write("\n".join(lines) + "\n")
    secs = [sec(m, c[1]) for c, m, s in E]
    wall = max(sum(secs) / NPAR, max(secs)) * 1.25 + 300
    per = defaultdict(int)
    for _, m, _ in E:
        per[m] += 1
    rec = dict(file="K7_residual_knownS.tasks", runs=len(lines), core_hours=round(sum(secs) / 3600, 1), longest_run_min=round(max(secs) / 60, 1),
               npar=NPAR, node_wall_min=round(wall / 60), per_method=dict(per), code="v2_584c521_baselines3 (a7c52214b133bf5b)")
    json.dump(rec, open(os.path.join(HERE, "tasks3", "K7_estimates.json"), "w"), indent=1)
    print(rec)


if __name__ == "__main__":
    main(sys.argv[1:])
