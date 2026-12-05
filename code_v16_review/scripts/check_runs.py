#!/usr/bin/env python
"""Per-run status of a task file: done / FAILED (failure record with the error) / missing.

    python scripts/check_runs.py /pscratch/.../exp.tasks [--write-missing rerun.tasks]

A run is identified exactly as pmpbo.run names its output file, so this works before, during and after a job.
"""
import argparse
import json
import os
import shlex
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tasks")
    ap.add_argument("--write-missing", default=None)
    a = ap.parse_args()
    from pmpbo.run import build_parser
    from pmpbo.task import TaskConfig

    status, todo, errs = Counter(), [], Counter()
    for line in (l.strip() for l in open(a.tasks) if l.strip()):
        o = build_parser().parse_args(shlex.split(line))
        t = TaskConfig(problem=o.problem, g=o.g, a=o.a, a_coords=tuple(o.a_coords), lam=o.lam, pad_d=o.pad_d, sim_noise=o.sim_noise,
                       tie_nu=o.tie_nu, flip_prob=o.flip_prob, target_err=o.target_err, lift_d=o.lift_d)
        base = Path(o.out) / f"{t.short()}__{o.method}__b{o.budget}__s{o.seed}"
        if base.with_name(base.name + ".json").exists():
            status[(o.method, "done")] += 1
        elif base.with_name(base.name + ".failed").exists():
            rec = json.load(open(base.with_name(base.name + ".failed")))
            status[(o.method, "FAILED")] += 1
            errs[(o.method, rec["error"][:100])] += 1
            print(f"FAILED  {line}\n        {rec['error'][:200]}")
            todo.append(line)
        else:
            status[(o.method, "missing")] += 1
            todo.append(line)
    print("\nmethod: done / failed / missing")
    for m in sorted({k[0] for k in status}):
        print(f"  {m:34s} {status[(m, 'done')]:5d} / {status[(m, 'FAILED')]:5d} / {status[(m, 'missing')]:5d}")
    for (m, e), n in errs.most_common():
        print(f"  {n} x {m}: {e}")
    if a.write_missing:
        open(a.write_missing, "w").write("\n".join(todo) + ("\n" if todo else ""))
        print(f"wrote {len(todo)} lines to {a.write_missing}")


if __name__ == "__main__":
    main()
