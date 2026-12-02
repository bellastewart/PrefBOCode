#!/usr/bin/env python
"""Round-2 task files (notes/21, round-2 section) on the FROZEN breadth list (read only). One line = one ``pmpbo.run`` call for

    /pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh \
        /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines2  <TAG>  <file> [<file> ...]

Seeds 0-19, budget 100, checkpoints every 10, outputs under /pscratch/sd/i/istewart/prefbo_runs/suite_baselines2/.
Every arm is its own registered method name. Seconds per run: dev2/timing_model2.json (measured on the development
task on the login node; problem factors as in round 1, smoke/timing_model.json).

    python make_baseline_tasks2.py     ->  tasks2/*.tasks, tasks2/estimates.json
"""
import json, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT, OUT = "/pscratch/sd/i/istewart/prefbo_runs", "suite_baselines2"
BUDGET, CKPT, SEEDS = 100, 10, range(20)
T2 = json.load(open(os.path.join(HERE, "dev2", "timing_model2.json")))
F1 = json.load(open(os.path.join(HERE, "smoke", "timing_model.json")))
FACT = {"stage": F1["mobo_then_pick"]["f"], "dimonly": F1["residual_two_phase_lin"]["f"], "bope": F1["bope_then_pick"]["f"], "flat": F1["random_then_pick"]["f"]}

FILES = {
    "R2_fast.tasks": ["residual_two_phase_wlin", "residual_two_phase_wlin_sched", "residual_two_phase_lin_sched", "residual_two_phase_trueg_sched",
                      "random_then_pick_chal", "ours_v2_beta1_simsfirst", "sim_design_composite_v2_beta1_simsfirst"],
    "R2_mobo.tasks": ["mobo_pick_refine", "mobo_then_pick_sched"],  # BoTorch qLogNEHVI / qLogNParEGO stage 1
    "R2_bope.tasks": ["bope_then_pick_k30", "bope_then_refine"],  # BoTorch BOPE inside: the slowest per run
}


def sec(method, t):
    e = T2[method]
    return e["base"] * FACT[e["factor"]][t["problem"]]


def line(t, method, seed):
    ac = f" --a-coords {' '.join(map(str, t['a_coords']))}" if t["a"] == "bump" else ""
    return (f"--problem {t['problem']} --g {t['g']} --a {t['a']}{ac} --lam {t['lam']:g} --target-err 0.3 --method {method} --seed {seed} "
            f"--budget {BUDGET} --out {ROOT}/{OUT} --checkpoint-every {CKPT}")


def main():
    T = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"]
    assert len(T) == 24
    os.makedirs(os.path.join(HERE, "tasks2"), exist_ok=True)
    recs, seen = [], set()
    for name, methods in FILES.items():
        entries = sorted(((t, m, s) for t in T for m in methods for s in SEEDS), key=lambda e: -sec(e[1], e[0]))
        lines = [line(*e) for e in entries]
        assert len(set(lines)) == len(lines) and not (set(lines) & seen)
        seen |= set(lines)
        open(os.path.join(HERE, "tasks2", name), "w").write("\n".join(lines) + "\n")
        tot = sum(sec(e[1], e[0]) for e in entries)
        longest = max(sec(e[1], e[0]) for e in entries)
        wall = max(tot / 126, longest) * 1.25 + 300
        per = defaultdict(lambda: [0, 0.0])
        for e in entries:
            per[e[1]][0] += 1
            per[e[1]][1] += sec(e[1], e[0]) / 3600
        recs.append(dict(file=os.path.join(HERE, "tasks2", name), runs=len(lines), core_hours=round(tot / 3600, 1), longest_run_min=round(longest / 60, 1),
                         node_wall_min=round(wall / 60), per_method={k: {"runs": v[0], "core_hours": round(v[1], 1)} for k, v in per.items()}))
        print(f"{name}: {len(lines)} runs, {tot / 3600:.1f} core-h, longest single run ~{longest / 60:.0f} min, one node (126 parallel) ~{wall / 60:.0f} min wall")
        for k, v in per.items():
            print(f"    {k}: {v[0]} runs, {v[1]:.1f} core-h")
    json.dump(recs, open(os.path.join(HERE, "tasks2", "estimates.json"), "w"), indent=1)
    print("total runs:", sum(r["runs"] for r in recs))


if __name__ == "__main__":
    main()
