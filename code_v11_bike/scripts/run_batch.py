#!/usr/bin/env python
"""Run a task file (one line of ``pmpbo.run`` arguments per run, as written by make_tasks.py) on a small local
process pool, one thread per run, and print a per-run failure summary. Idempotent like pmpbo.run.

    python scripts/run_batch.py tasks.txt --procs 4
"""
import argparse
import multiprocessing as mp
import os
import shlex
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def work(line):
    os.environ["OMP_NUM_THREADS"] = os.environ["MKL_NUM_THREADS"] = "1"
    import warnings

    warnings.filterwarnings("ignore")
    from pmpbo.run import build_parser, run_one

    t = time.time()
    try:
        a = vars(build_parser().parse_args(shlex.split(line)))
        a["threads"] = 1
        return line, run_one(a), time.time() - t, None
    except Exception as e:  # noqa: BLE001
        return line, None, time.time() - t, f"{type(e).__name__}: {e}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("tasks")
    ap.add_argument("--procs", type=int, default=4)
    a = ap.parse_args()
    lines = [l.strip() for l in open(a.tasks) if l.strip() and not l.startswith("#")]
    t0, bad = time.time(), []
    with mp.get_context("spawn").Pool(a.procs, maxtasksperchild=1) as pool:
        for line, path, dt, err in pool.imap_unordered(work, lines):
            print(f"[{time.time() - t0:7.1f}s] {dt:6.1f}s {'OK    ' if err is None else 'FAILED'} {line} {err or ''}", flush=True)
            if err:
                bad.append(line)
    print(f"total wall {time.time() - t0:.1f}s for {len(lines)} runs with {a.procs} processes; {len(bad)} failed", flush=True)
    for b in bad:
        print("FAILED:", b)
