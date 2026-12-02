#!/bin/bash
# usage: run_pred.sh PROBLEM ; runs seeds 0..9, pbo then ours per seed
cd /global/u2/i/istewart/prefBO/diag_RE33/code
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for s in 0 1 2 3 4 5 6 7 8 9; do for m in pbo_v2_beta1 ours_v2_beta1; do
/pscratch/sd/i/istewart/envs/prefbo/bin/python -m pmpbo.run --problem $1 --g chebyshev --a bump --a-coords 0 1 2 3 --lam 1 --lift-d 50 --method $m --seed $s --budget 60 --threads 1 --out /global/u2/i/istewart/prefBO/diag_RE33/runs_pred
done; done
