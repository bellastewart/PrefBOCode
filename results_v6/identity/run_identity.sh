#!/bin/bash
# entry 6 (A): tests + identity reruns from v6_dev
cd /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate; export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
O=/global/u2/i/istewart/prefBO/results_v6/identity
python -W ignore -m pytest -q pmpbo/tests/test_v2.py pmpbo/tests/test_v3.py pmpbo/tests/test_baselines3.py > $O/pytest.log 2>&1
C="--problem RE37 --g chebyshev --a bump --a-coords 0 1 2 --target-err 0.3 --budget 100 --checkpoint-every 10 --threads 1 --out $O"
python -W ignore -m pmpbo.run $C --lam 3.12 --lift-d 50 --method pbo_v3 --seed 0 >/dev/null
python -W ignore -m pmpbo.run $C --lam 3.14 --lift-d 20 --method ours_v3_knownS --seed 0 >/dev/null
python -W ignore -m pmpbo.run $C --lam 3.93 --method residual_two_phase_lin --seed 0 >/dev/null
