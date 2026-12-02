#!/usr/bin/env python
"""Reference number r1 for the fronts that the stage-1 code of mobo_then_pick actually produces (NO human, no comparison
stage: only simulations and qLogNEHVI on the outcome GPs). Stage 1 depends on the problem and the seed only (h is shared
by a problem's tasks), so one stage-1 run per (problem, seed, budget) serves all tasks of the problem.

    python stage1_fronts.py --seeds 0 --tags def [--problems RE37 ...]   ->  appends to stage1_fronts.json, stage1_timing.json
"""
import argparse, json, os, sys, time, warnings

warnings.filterwarnings("ignore")
SNAP = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines"
sys.path.insert(0, SNAP)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import torch

torch.set_num_threads(1)
from botorch.utils.multi_objective.pareto import is_non_dominated
from pmpbo.methods import MethodConfig
from pmpbo.methods import baselines as B
from pmpbo.problems import sobol
from pmpbo.scoring import get_optimum
from pmpbo.task import Task, TaskConfig

HERE = os.path.dirname(os.path.abspath(__file__))


def cfg_of(t):
    return TaskConfig(problem=t["problem"], g=t["g"], a=t["a"], a_coords=tuple(t["a_coords"] or (0, 1)), lam=t["lam"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[0])
    ap.add_argument("--tags", nargs="+", default=["def"])
    ap.add_argument("--problems", nargs="*", default=None)
    a = ap.parse_args()
    T = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"]
    fo, to = os.path.join(HERE, "stage1_fronts.json"), os.path.join(HERE, "stage1_timing.json")
    out = json.load(open(fo)) if os.path.exists(fo) else []
    tim = json.load(open(to)) if os.path.exists(to) else []
    probs = []
    for t in T:
        if t["problem"] not in probs and (a.problems is None or t["problem"] in a.problems):
            probs.append(t["problem"])
    for p in probs:
        mine = [t for t in T if t["problem"] == p]
        for tag in a.tags:
            for seed in a.seeds:
                if any(e["short"] == mine[0]["short"] and e["tag"] == tag and e["seed"] == seed for e in out):
                    continue
                r = B.ThenPick("mobo", tag == "gen", "upfront", cfg_of(mine[0]), MethodConfig(name="stage1_only"), 100, seed)
                r.start()
                t0 = time.time()
                r.add_sims(sobol(r.n0, r.D, seed), "sobol_init")
                while r.n["S"] < r.total:
                    r._sim_round()
                wall = time.time() - t0
                nd = is_non_dominated(r.Ys)
                F = r.Xs[nd]
                tim.append(dict(problem=p, d=r.D, m=r.m, tag=tag, seed=seed, N_S=r.n["S"], stage1_wall_s=wall, timing=r.timer.summary(), n_front=int(nd.sum()),
                                acq_failures=r.settings.get("acq_failures", 0)))
                for t in mine:
                    task = Task(cfg_of(t))
                    with torch.no_grad():
                        u = task.U(F)
                    out.append(dict(short=t["short"], tag=tag, seed=seed, n_front=int(nd.sum()), N_S=r.n["S"],
                                    floor_s=(get_optimum(task)["u_opt"] - float(u.max())) / task.s))
                print(p, tag, seed, "N_S", r.n["S"], "front", int(nd.sum()), f"stage1 {wall:.0f} s", [round(e["floor_s"], 2) for e in out[-len(mine):]], flush=True)
                json.dump(out, open(fo, "w"), indent=1)
                json.dump(tim, open(to, "w"), indent=1)


if __name__ == "__main__":
    main()
