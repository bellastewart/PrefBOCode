#!/usr/bin/env python
"""Task files for the baselines of notes/21 on the FROZEN breadth list (suite/frozen_breadth.json; read only, nothing is
screened or selected here). One line = the argument string of one ``python -m pmpbo.run`` call, for

    /pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh \
        /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines  <TAG>  <file> [<file> ...]

Every arm is its own registered method name (the log file name contains the method name but not the simulation budget,
so an arm must never be expressed through ``--n-init-sim``). Seeds 0-19, budget 100, checkpoints every 10, outputs
under /pscratch/sd/i/istewart/prefbo_runs/suite_baselines/.

    python make_baseline_tasks.py            # writes tasks/*.tasks and tasks/estimates.json

Seconds per run come from smoke/timing_model.json, which says for every method what was measured (login node, budget
100, development task) and what is extrapolated; notes/21 section 9.
"""
import json, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/pscratch/sd/i/istewart/prefbo_runs"
OUT = "suite_baselines"
BUDGET, CKPT, SEEDS = 100, 10, range(20)
TIMING = json.load(open(os.path.join(HERE, "smoke", "timing_model.json")))  # written from the measured smoke runs

FILES = {
    # main arms
    "B_main_fast.tasks": ["random_then_pick", "residual_two_phase_lin", "residual_two_phase_trueg"],
    "B_main_mobo.tasks": ["mobo_then_pick", "fixed_weight_mobo"],  # BoTorch multi-objective / scalarised BO
    "B_main_bope_then_pick.tasks": ["bope_then_pick"],  # BoTorch BOPE inside: the slowest per run
    # generous simulation budget (4 x); the two BoTorch arms have EXTRAPOLATED times
    "B_generous.tasks": ["mobo_then_pick_gen", "random_then_pick_gen", "fixed_weight_mobo_gen"],
    # declared sensitivity arms
    "B_sens_fast.tasks": ["residual_two_phase_cheb", "residual_two_phase_lin_eubo", "residual_two_phase_trueg_eubo"],
    "B_sens_slow.tasks": ["mobo_then_pick_sched", "fixed_weight_mobo_lin", "bope_then_pick_o20"],
}


def sec(method, t):
    """seconds per run (login-node measurements and extrapolations, smoke/timing_model.json)"""
    e = TIMING[method]
    return e["base"] * e["f"][t["problem"]]


def line(t, method, seed):
    ac = f" --a-coords {' '.join(map(str, t['a_coords']))}" if t["a"] == "bump" else ""
    return (f"--problem {t['problem']} --g {t['g']} --a {t['a']}{ac} --lam {t['lam']:g} --target-err 0.3 --method {method} --seed {seed} "
            f"--budget {BUDGET} --out {ROOT}/{OUT} --checkpoint-every {CKPT}")


def main():
    T = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"]
    assert len(T) == 24
    os.makedirs(os.path.join(HERE, "tasks"), exist_ok=True)
    recs, seen = [], set()
    for name, methods in FILES.items():
        entries = sorted(((t, m, s) for t in T for m in methods for s in SEEDS), key=lambda e: -sec(e[1], e[0]))  # slowest first
        lines = [line(*e) for e in entries]
        assert len(set(lines)) == len(lines) and not (set(lines) & seen)
        seen |= set(lines)
        open(os.path.join(HERE, "tasks", name), "w").write("\n".join(lines) + "\n")
        tot = sum(sec(e[1], e[0]) for e in entries)
        longest = max(sec(e[1], e[0]) for e in entries)
        wall = max(tot / 126, longest) * 1.25 + 300
        per = defaultdict(lambda: [0, 0.0])
        for e in entries:
            per[e[1]][0] += 1
            per[e[1]][1] += sec(e[1], e[0]) / 3600
        recs.append(dict(file=os.path.join(HERE, "tasks", name), runs=len(lines), core_hours=round(tot / 3600, 1), longest_run_min=round(longest / 60, 1),
                         node_wall_min=round(wall / 60), per_method={k: {"runs": v[0], "core_hours": round(v[1], 1)} for k, v in per.items()}))
        print(f"{name}: {len(lines)} runs, {tot / 3600:.1f} core-h, longest single run ~{longest / 60:.0f} min, one node (126 parallel) ~{wall / 60:.0f} min wall")
        for k, v in per.items():
            print(f"    {k}: {v[0]} runs, {v[1]:.1f} core-h")
    json.dump(recs, open(os.path.join(HERE, "tasks", "estimates.json"), "w"), indent=1)
    print("total runs:", sum(r["runs"] for r in recs))


if __name__ == "__main__":
    main()
