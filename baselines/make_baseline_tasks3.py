#!/usr/bin/env python
"""Round-3 task files: the known-S baselines on EXACTLY the 23 frozen held-out cells of notes/26 (the argument lines of
results_v5/tasks/K1_heldout_core.tasks, read only; nothing is screened or selected here), seeds 0-9, budget 100,
checkpoints every 10, outputs under /pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/.

    /pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh \
        /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines3  <TAG>  tasks3/<file>

Seconds per run: dev3/timing3.json (measured on lifted RE37 at d = 50 on the login node; other d scaled by the measured
times of sim_design_composite_v3_knownS in results_v5/timing.json, i.e. NOT measured for these arms).
"""
import json, os, re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
K1 = "/global/u2/i/istewart/prefBO/results_v5/tasks/K1_heldout_core.tasks"
OUT = "/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines"
T = json.load(open(os.path.join(HERE, "dev3", "timing3.json")))
DSCALE = {4: 67 / 296, 10: 120 / 296, 20: 253 / 600, 50: 1.0}  # d = 20 and 50 measured for bope_then_refine_knownS (DEV_LEDGER 17); d = 4, 10 scaled
#   from sim_design_composite_v3_knownS (results_v5/timing.json), NOT measured for this arm
# K6 after the repair round (DEV_LEDGER entries 16-18): only the arm validated to the manager's standard. The other round-3 arms
# are registered and unit-tested but not validated; they are deliberately not scheduled.
FILES = {"K6_baselines_knownS_bope.tasks": ["bope_then_refine_knownS"]}


def cells():
    out = []
    for l in open(K1):
        m = re.match(r"^(--problem \S+ --g \S+ --a bump --a-coords 0 1 2 --lam \S+(?: --lift-d (\d+))? --target-err 0.3) --method ", l)
        assert m, l
        if m.group(1) not in [c[0] for c in out]:
            out.append((m.group(1), int(m.group(2)) if m.group(2) else None))
    return out


def dkey(d):
    return 4 if d is None else d  # native d is 3-7: the d = 4 factor


def main():
    C = cells()
    assert len(C) == 23, len(C)
    os.makedirs(os.path.join(HERE, "tasks3"), exist_ok=True)
    recs = []
    for name, methods in FILES.items():
        E = sorted(((c, m, s) for c in C for m in methods for s in range(10)), key=lambda e: -T[e[1]]["d50"] * DSCALE[dkey(e[0][1])])
        lines = [f"{c[0]} --method {m} --seed {s} --budget 100 --out {OUT} --checkpoint-every 10" for c, m, s in E]
        assert len(set(lines)) == len(lines)
        open(os.path.join(HERE, "tasks3", name), "w").write("\n".join(lines) + "\n")
        secs = [T[m]["d50"] * DSCALE[dkey(c[1])] for c, m, s in E]
        npar = T[methods[0]]["npar"]
        wall = max(sum(secs) / npar, max(secs)) * 1.25 + 300
        per = defaultdict(int)
        for _, m, _ in E:
            per[m] += 1
        recs.append(dict(file=name, runs=len(lines), core_hours=round(sum(secs) / 3600, 1), longest_run_min=round(max(secs) / 60, 1), npar=npar, node_wall_min=round(wall / 60), per_method=dict(per)))
        print(f"{name}: {len(lines)} runs, {sum(secs) / 3600:.1f} core-h, longest ~{max(secs) / 60:.0f} min, NPAR={npar}: ~{wall / 60:.0f} min wall", dict(per))
    json.dump(recs, open(os.path.join(HERE, "tasks3", "estimates.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
