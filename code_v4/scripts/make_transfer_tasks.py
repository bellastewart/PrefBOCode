#!/usr/bin/env python
"""v4 node job T1: confirmation of the transfer pilot (notes/17). One task line = one METHOD on one whole SEQUENCE with
one seed (sequences are stateful: problem k + 1 starts from what the method carried out of problem k), in the format
of the manager's driver (/pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh: `python -m pmpbo.run <line> --threads 1`;
its warm-up step rewrites --method/--seed/--budget and therefore runs `pbo_v2_beta1` at budget 5 once per sequence,
which touches every problem's caches).

    python scripts/make_transfer_tasks.py > ../results_v4/slurm_tasks/T1_transfer.tasks
"""
import sys

OUT = "/pscratch/sd/i/istewart/prefbo_runs/v4_T1_transfer"
SEQS = ["RE33_far", "RE33_shift", "RE37_far", "RE37_shift"]
V2 = ["ours_v2_beta1_tr", "ours_v2_beta1_tr_mult", "ours_v2_beta1_tr_invest", "ours_v2_beta1_tr_invest_oo", "sim_design_composite_v2_beta1_tr", "pbo_v2_beta1_tr",
      "ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1"]
BOPE = ["bope_tr", "bope"]
COST = ["ours_v2_beta1_tr", "ours_v2_beta1_tr_mult", "ours_v2_beta1_tr_invest", "sim_design_composite_v2_beta1_tr"]
SEEDS = range(20)
T_V2, T_BOPE = 65.0, 1800.0  # seconds per sequence run (budget 40 x 3 problems, one thread). v2 engine: measured 30-80 s on the loaded login
# node. BOPE: NOT measured -- three pilot runs were stopped after 14.5 min without finishing; 30 min is a guess.
BOPE_SEEDS = range(10)

lines = []
for seq in SEQS:  # slowest first
    for s in BOPE_SEEDS:
        for m in BOPE:
            lines.append(f"--sequence {seq} --method {m} --seed {s} --budget 40 --out {OUT}")
for seq in SEQS:
    for s in SEEDS:
        for m in V2:
            lines.append(f"--sequence {seq} --method {m} --seed {s} --budget 40 --out {OUT}")
n_main = len(lines)
for cD in (2, 4):  # the cost-aware rule run WITH the cost ratio (file names do not contain c_D: separate directories)
    for seq in SEQS:
        for s in SEEDS:
            for m in COST:
                lines.append(f"--sequence {seq} --method {m} --seed {s} --budget 40 --c-D {cD} --out {OUT}_cD{cD}")
print("\n".join(lines))
n_bope = len(SEQS) * len(BOPE_SEEDS) * len(BOPE)
core_h = (n_bope * T_BOPE + (len(lines) - n_bope) * T_V2) / 3600
print(f"{len(lines)} runs ({n_main} at c_D = 1, {len(lines) - n_main} with c_D in (2, 4)); {core_h:.0f} core-hours; "
      f"{core_h * 60 / 126:.0f} node-minutes at 126 parallel (longest single run: BOPE, guessed at {T_BOPE / 60:.0f} min)", file=sys.stderr)
