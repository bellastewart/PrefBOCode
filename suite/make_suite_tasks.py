#!/usr/bin/env python
"""Task files for the suite (notes/18). One line = the argument string of one ``python -m pmpbo.run`` call, for
/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh. Reads a FROZEN task list (JSON written by freeze.py from the
screening rows); never screens or selects anything itself.

    python make_suite_tasks.py breadth          # block A: frozen_breadth.json -> tasks/A1_*.tasks, tasks/A2_*.tasks
    python make_suite_tasks.py sweeps           # blocks B-D: frozen_sweeps.json -> tasks/B*.tasks ...

Time model (seconds per run, one thread, 126 runs in parallel on a node; budget 100, checkpoints every 10):
measured medians on the node at d = 4 are available for budget 60 (v2_E1_confirm), 120 (v2_E3_noise) and 150 (v2_E5_*);
budget 100 is INTERPOLATED on the fitted power law between 60 and 120. The dimension factor is interpolated from the
node medians at d = 4, 10, 20 (v2_E2_dim_NS0, v2_E5_*). The dependence on the number of outcomes m is NOT measured
(every node run so far has m = 2) and is not modelled; oracle at budget 100 is extrapolated.
"""
import json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/pscratch/sd/i/istewart/prefbo_runs"
BUDGET, CKPT = 100, 10
CORE = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "ours_v2_beta1_exacth", "sim_design_composite_v2_beta1_exacth"]
REF = ["pbo_eubo", "oracle"]
# d = 4, budget 100, seconds (see docstring)
SEC = {"ours_v2_beta1": 38, "sim_design_composite_v2_beta1": 38, "pbo_v2_beta1": 13, "ours_v2_beta1_exacth": 25,
       "sim_design_composite_v2_beta1_exacth": 25, "pbo_eubo": 58, "oracle": 50, "bope": 450,
       "pbo_restricted_ts": 120}  # pbo_restricted_ts: NOT measured at budget 100; guess = 2 x pbo_eubo (same model, larger point set, qLogNEI step)
# node medians relative to d = 4 (budget 60 and 150 agree within ~20 %): d = 10, 20
DIMF = {"bope": {4: 1.0, 10: 1.5, 20: 2.2}, "pbo_eubo": {4: 1.0, 10: 1.6, 20: 1.8}, "default": {4: 1.0, 10: 1.55, 20: 2.0}}


def dimf(m, d):
    t = DIMF.get(m, DIMF["default"])
    if d <= 4:
        return 1.0
    if d <= 10:
        return 1 + (t[10] - 1) * (d - 4) / 6
    return t[10] + (t[20] - t[10]) * (d - 10) / 10


def sec(m, d, n_init_sim=None):
    s = SEC[m] * dimf(m, d)
    if n_init_sim and m in ("ours_v2_beta1", "sim_design_composite_v2_beta1"):
        # measured: d = 20, N_S init 200: x 2.1 at budget 60 (64 s vs 31 s), x 1.1 at budget 150 (215 vs 195) -> use x 1.6
        s *= 1.6
    return s


def line(t, method, seed, out, n_init_sim=None):
    ac = f" --a-coords {' '.join(map(str, t['a_coords']))}" if t["a"] == "bump" else ""
    lift = f" --lift-d {t['lift_d']}" if t.get("lift_d") else ""
    ns = f" --n-init-sim {n_init_sim}" if n_init_sim else ""
    return (f"--problem {t['problem']} --g {t['g']} --a {t['a']}{ac} --lam {t['lam']:g}{lift} --target-err 0.3 --method {method} --seed {seed} "
            f"--budget {BUDGET} --out {ROOT}/{out} --checkpoint-every {CKPT}{ns}")


def write(name, entries):
    """entries: list of (task, method, seed, out, n_init_sim). Lines are ordered slowest first (better packing under xargs -P)."""
    entries = sorted(entries, key=lambda e: -sec(e[1], e[0]["d"], e[4]))
    path = os.path.join(HERE, "tasks", name)
    lines = [line(*e) for e in entries]
    assert len(set(lines)) == len(lines), "duplicate lines"
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    tot = sum(sec(e[1], e[0]["d"], e[4]) for e in entries)
    longest = max(sec(e[1], e[0]["d"], e[4]) for e in entries)
    wall = max(tot / 126, longest) * 1.25 + 300  # 25 % packing/variance margin + cache warm-up and start-up
    per = defaultdict(int)
    for e in entries:
        per[e[1]] += 1
    rec = dict(file=path, runs=len(lines), core_hours=tot / 3600, longest_run_min=longest / 60, node_wall_min=wall / 60, per_method=dict(per))
    print(f"{name}: {len(lines)} runs, {tot / 3600:.1f} core-h, longest single run ~{longest / 60:.0f} min, one node ~{wall / 60:.0f} min wall")
    return rec


def breadth():
    fz = json.load(open(os.path.join(HERE, "frozen_breadth.json")))
    T, seeds, out = fz["tasks"], range(20), "suite_breadth"
    recs = [write("A1_breadth_core.tasks", [(t, m, s, out, None) for t in T for m in CORE + REF for s in seeds]),
            write("A2_breadth_bope.tasks", [(t, "bope", s, out, None) for t in T for s in seeds])]
    json.dump(recs, open(os.path.join(HERE, "tasks", "A_estimates.json"), "w"), indent=1)


def sweeps():
    """One core file and one BOPE file per block; runs of the replication arm that need the copied snapshot
    (v2_584c521_bopepbo) go to their own file because node_run.sh takes one CODE_DIR."""
    fz = json.load(open(os.path.join(HERE, "frozen_sweeps.json")))
    seeds, recs = range(fz["seeds"]), []
    for blk in fz["blocks"]:
        ent, bope, other = [], [], []
        for ch in blk["chains"]:
            for arm in ch["arms"]:
                t, out = arm["task"], arm["out"]
                for m in arm["methods"]:
                    for s in seeds:
                        e = (t, m, s, out, arm.get("n_init_sim") if m in arm.get("n_init_sim_methods", []) else None)
                        (other if arm.get("code") else bope if m == "bope" else ent).append(e)
        if ent:
            recs.append(write(f"{blk['name']}_core.tasks", ent))
        if bope:
            recs.append(write(f"{blk['name']}_bope.tasks", bope))
        if other:
            recs.append(write(f"{blk['name']}_restricted_CODE_bopepbo.tasks", other))
    json.dump(recs, open(os.path.join(HERE, "tasks", "BCDE_estimates.json"), "w"), indent=1)


if __name__ == "__main__":
    {"breadth": breadth, "sweeps": sweeps}[sys.argv[1]]()
