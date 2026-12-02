#!/usr/bin/env python
"""Task-list generator: one line per run = the argument string for ``python -m pmpbo.run``.

An experiment = one task file + one sbatch command (see slurm_template.sh).

    python scripts/make_tasks.py --experiment wave1 --problems RE37 RE32 RE33 RE34 RE41 \
        --lams 0 1 --methods all --seeds 10 --budget 60 > tasks_wave1.txt
    python scripts/make_tasks.py ... --dry-run      # number of runs + estimated core-hours only

The core-hour estimate multiplies the per-method wall time measured in the
login-node pilot (RE37, d=4, budget 60, ONE thread; SEC_PER_RUN below, see
notes/04_pilot_results.md) by cpus-per-task. It is NOT measured for other
problems, budgets or dimensions:
  * budget: scaled as (budget/60)^2 (fits get slower as data accumulate; rough);
  * padded dimension: scaled by --dim-factor per run (default: 1 + D/70, from two
    single timing runs at D=20 and D=50; D=100 is extrapolated).
"""
from __future__ import annotations

import argparse
import sys

ALL = ["oracle", "bope", "pbo_eubo", "ours_two_phase", "ours_two_phase_fixedhp", "separate_sum", "sim_design_composite", "ours_joint", "ours_joint_interleaved"]
# mean seconds per run measured in the pilot (results/pilot_re37, 10 runs per method, RE37 d=4, budget 60,
# ONE torch thread, 4 runs in parallel on a busy login node; notes/04_pilot_results.md)
SEC_PER_RUN = {"oracle": 20, "bope": 128, "pbo_eubo": 19, "ours_two_phase": 78, "ours_two_phase_fixedhp": 77, "separate_sum": 81,
               "sim_design_composite": 97, "ours_joint": 110, "ours_joint_interleaved": 91}
# padded-dimension factor: ours_joint took 126 s at D=20 and 187 s at D=50 (one run each) against 110 s at D=4,
# i.e. about 1 + D/70. D=100 is an extrapolation of that line. pbo_eubo did not slow down at D=50 (20 s).
RESULTS_ROOT = "/pscratch/sd/i/istewart/prefbo_runs"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--experiment", required=True)
    ap.add_argument("--problems", nargs="+", default=["RE37"])
    ap.add_argument("--gs", nargs="+", default=["chebyshev"])
    ap.add_argument("--a", default="held_back")
    ap.add_argument("--lams", type=float, nargs="+", default=[0.0, 1.0])
    ap.add_argument("--pad-ds", type=int, nargs="*", default=[0], help="0 = native dimension")
    ap.add_argument("--methods", nargs="+", default=["all"])
    ap.add_argument("--seeds", type=int, default=10, help="seeds 0..n-1")
    ap.add_argument("--budget", type=int, default=60)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--cpus-per-task", type=int, default=4)
    ap.add_argument("--dim-factor", type=float, default=None)
    ap.add_argument("--extra", default="", help="extra options appended to every line")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    methods = ALL if a.methods == ["all"] else a.methods
    lines, secs = [], 0.0
    for prob in a.problems:
        for g in a.gs:
            for lam in a.lams:
                for pad in a.pad_ds:
                    for m in methods:
                        for seed in range(a.seeds):
                            pad_opt = f" --pad-d {pad}" if pad else ""
                            lines.append(f"--problem {prob} --g {g} --a {a.a} --lam {lam:g}{pad_opt} --method {m} --seed {seed} "
                                         f"--budget {a.budget} --threads {a.threads} --out {RESULTS_ROOT}/{a.experiment} {a.extra}".strip())
                            f = (a.dim_factor if a.dim_factor is not None else 1 + pad / 70) if pad else 1.0
                            secs += SEC_PER_RUN[m] * (a.budget / 60) ** 2 * f
    if a.dry_run:
        print(f"experiment {a.experiment}: {len(lines)} runs", file=sys.stderr)
        print(f"estimated wall time, all runs in sequence: {secs / 3600:.1f} h; x {a.cpus_per_task} cpus-per-task = "
              f"{secs / 3600 * a.cpus_per_task:.0f} core-hours (pilot-based estimate; see docstring for what is extrapolated)", file=sys.stderr)
        print(f"mean {secs / max(len(lines), 1):.0f} s/run; suggested --time per array task with PACK runs: 2 x PACK x max run time", file=sys.stderr)
        return
    print("\n".join(lines))


if __name__ == "__main__":
    main()
