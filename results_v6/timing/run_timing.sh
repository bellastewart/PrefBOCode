#!/bin/bash
# entry 6 (B): smoke + timing of the two new main arms at d = 50, seed 0 (NOT a result; the batch reruns this seed)
cd /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate; export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
T="--problem RE37 --g chebyshev --a bump --a-coords 0 1 2 --lam 3.12 --lift-d 50 --target-err 0.3 --seed 0 --budget 100 --checkpoint-every 10 --threads 1 --out /global/u2/i/istewart/prefBO/results_v6/timing"
for M in ours_v4 ours_v4e; do /usr/bin/time -v python -W ignore -m pmpbo.run $T --method $M 2> /global/u2/i/istewart/prefBO/results_v6/timing/$M.time >/dev/null; done
