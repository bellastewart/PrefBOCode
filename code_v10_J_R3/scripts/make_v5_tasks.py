#!/usr/bin/env python
"""Task files for the held-out evaluation of v3 (notes/26). One line = the argument string of one ``python -m pmpbo.run``
call for /pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh. Reads the frozen held-out cell list
(results_v5/frozen_heldout.json); never screens or selects anything itself.

    python scripts/make_v5_tasks.py

Time model: seconds per run measured on the DEVELOPMENT task (lifted RE37, budget 100, one thread, shared login node) at
d = 4, 20, 50 (results_v5/timing.json, medians), interpolated linearly in d; x m_factor for problems with more outcomes
is NOT measured (RE37 has m = 2) — a 1.5x margin is applied to the wall estimate instead.
"""
import json, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RES = "/global/u2/i/istewart/prefBO/results_v5"
ROOT = "/pscratch/sd/i/istewart/prefbo_runs"
BUDGET, CKPT, SEEDS = 100, 10, range(10)
MAIN = ["ours_v3", "pbo_v3", "sim_design_composite_v3", "ours_v2_beta1", "pbo_v2_beta1"]
ABL = ["ours_v3_pool", "ours_v3_costaware", "ours_v3_nosim", "ours_v3_O30"]
SLOW = ["bope", "bope_then_pick"]
TIM = json.load(open(f"{RES}/timing.json"))  # {method: {"4": s, "20": s, "50": s}}


def sec(m, d):
    t = {int(k): v for k, v in TIM[m].items()}
    ks = sorted(t)
    if d <= ks[0]:
        return t[ks[0]]
    for a, b in zip(ks, ks[1:]):
        if d <= b:
            return t[a] + (t[b] - t[a]) * (d - a) / (b - a)
    return t[ks[-1]]


def line(t, method, seed, out):
    ac = f" --a-coords {' '.join(map(str, t['a_coords']))}" if t["a"] == "bump" else ""
    lift = f" --lift-d {t['lift_d']}" if t.get("lift_d") else ""
    return (f"--problem {t['problem']} --g {t['g']} --a {t['a']}{ac} --lam {t['lam']:g}{lift} --target-err 0.3 --method {method} --seed {seed} "
            f"--budget {BUDGET} --out {ROOT}/{out} --checkpoint-every {CKPT}")


def write(name, entries):
    entries = sorted(entries, key=lambda e: -sec(e[1], e[0]["d"]))
    lines = [line(*e) for e in entries]
    assert len(set(lines)) == len(lines), "duplicate lines"
    os.makedirs(f"{RES}/tasks", exist_ok=True)
    with open(f"{RES}/tasks/{name}", "w") as f:
        f.write("\n".join(lines) + "\n")
    tot = sum(sec(e[1], e[0]["d"]) for e in entries)
    longest = max(sec(e[1], e[0]["d"]) for e in entries)
    wall = max(tot / 126, longest) * 1.5 + 300
    per = defaultdict(int)
    for e in entries:
        per[e[1]] += 1
    print(f"{name}: {len(lines)} runs, {tot / 3600:.1f} core-h, longest run ~{longest / 60:.0f} min, one node (126 parallel) ~{wall / 60:.0f} min wall")
    return dict(file=f"{RES}/tasks/{name}", runs=len(lines), core_hours=tot / 3600, longest_run_min=longest / 60, node_wall_min=wall / 60, per_method=dict(per))


def main():
    fz = json.load(open(f"{RES}/frozen_heldout.json"))
    held, dev, breadth = fz["heldout_cells"], fz["dev_cells"], fz["breadth_tasks"]
    keys = {c["key"] for c in held}
    core, slow = [], []
    for c in held:
        for s in SEEDS:
            core += [(c, m, s, "v5_heldout") for m in MAIN]
            if c.get("lift_d"):
                core += [(c, m, s, "v5_heldout") for m in ABL]
            slow += [(c, m, s, "v5_heldout") for m in SLOW]
    for c in dev:  # development problem: reported separately, labelled "development"
        for s in SEEDS:
            core += [(c, m, s, "v5_dev") for m in MAIN]
            slow += [(c, m, s, "v5_dev") for m in SLOW]
    br = [(t, m, s, "v5_breadth") for t in breadth if t["key"] not in keys and t["key"] not in {c["key"] for c in dev}
          for s in SEEDS for m in ["ours_v3", "pbo_v3", "sim_design_composite_v3"]]
    recs = [write("H1_heldout_core.tasks", core), write("H2_heldout_bope.tasks", slow), write("N1_breadth_noregression.tasks", br)]
    recs.append(dict(total_runs=sum(r["runs"] for r in recs)))
    json.dump(recs, open(f"{RES}/tasks/estimates.json", "w"), indent=1)
    print("total runs", recs[-1]["total_runs"])


if __name__ == "__main__":
    main()
