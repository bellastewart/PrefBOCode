"""Fan out (lambda x method x seed) over a small process pool.

    python -m pmpbo.launch --problem RE37 --lams 0 1 --methods oracle bope ... --seeds 0 1 2 3 4 --budget 60 --procs 4 --out results/pilot_re37

Ranges, statistics and optima are computed once in the parent before the
workers start (the caches are also file-locked). Any option not listed here
is passed through to ``pmpbo.run``.
"""
from __future__ import annotations

import argparse
import multiprocessing as mp
import os
import time


def _work(cfg: dict):
    os.environ["OMP_NUM_THREADS"] = str(cfg.get("threads", 1))
    os.environ["MKL_NUM_THREADS"] = str(cfg.get("threads", 1))
    from pmpbo.run import run_one

    t = time.time()
    try:
        return cfg["method"], cfg["lam"], cfg["seed"], run_one(cfg), time.time() - t, None
    except Exception as e:  # noqa: BLE001
        import traceback

        return cfg["method"], cfg["lam"], cfg["seed"], None, time.time() - t, f"{type(e).__name__}: {e}\n{traceback.format_exc()}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lams", type=float, nargs="+", default=[0.0, 1.0])
    p.add_argument("--methods", nargs="+", required=True)
    p.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    p.add_argument("--procs", type=int, default=4)
    args, rest = p.parse_known_args()
    from pmpbo.run import build_parser

    base = vars(build_parser().parse_args(["--method", "x"] + rest))
    from pmpbo.scoring import prepare
    from pmpbo.task import TaskConfig

    for lam in args.lams:
        print("prepared", prepare(TaskConfig(problem=base["problem"], g=base["g"], a=base["a"], a_coords=tuple(base["a_coords"]), lam=lam, pad_d=base["pad_d"], target_err=base["target_err"], lift_d=base["lift_d"])), flush=True)
    # slow methods first so that the pool stays balanced
    jobs = [{**base, "method": m, "lam": lam, "seed": s} for m in args.methods for lam in args.lams for s in args.seeds]
    t0 = time.time()
    with mp.get_context("spawn").Pool(args.procs, maxtasksperchild=1) as pool:
        for m, lam, s, path, dt, err in pool.imap_unordered(_work, jobs):
            print(f"[{time.time() - t0:7.1f}s] {m:24s} lam={lam:g} seed={s} {dt:6.1f}s {'OK ' + path if err is None else 'FAILED ' + err}", flush=True)
    print(f"total wall {time.time() - t0:.1f}s for {len(jobs)} runs with {args.procs} processes", flush=True)


if __name__ == "__main__":
    main()
