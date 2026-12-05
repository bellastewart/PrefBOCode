#!/bin/bash
# Repro gate: rerun existing MOPTA08 cell-A logs (v9_mopta08_full, seed 10) in the hidim workcopies; compare with compare_repro.py
R=/pscratch/sd/i/istewart/prefbo_runs
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PMPBO_MOPTA_WORKERS=1
T="--problem MOPTA08 --g chebyshev --a bump --a-coords 0 1 2 --held-back none --lam 1.31 --target-err 0.3"
(cd $R/workcopies/v14_hidim && python -W ignore -m pmpbo.run $T --method ours_v3_knownS --seed 10 --budget 100 --checkpoint-every 10 --out $R/v14_hidim/repro/threeq --threads 1 > $R/slurm_logs/hidim/repro_ours.out 2>&1) &
(cd $R/workcopies/v14_hidim && python -W ignore -m pmpbo.run $T --method pbo_v3 --seed 10 --budget 100 --checkpoint-every 10 --out $R/v14_hidim/repro/threeq --threads 1 > $R/slurm_logs/hidim/repro_pbo.out 2>&1) &
(cd $R/workcopies/v14_hidim_btr && python -W ignore -m pmpbo.run $T --method bope_then_refine_knownS --seed 10 --budget 100 --checkpoint-every 10 --out $R/v14_hidim/repro/baselines --threads 1 > $R/slurm_logs/hidim/repro_btr.out 2>&1) &
wait
