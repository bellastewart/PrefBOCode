#!/bin/bash
# (run with srun inside an allocation)
# Screening of Mazda_SCA, Mazda (binaries; compute node) and Truss200D, one whole node
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim; W=$R/workcopies/v14_hidim
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
cd $D && sha256sum -c PREREG.sha256 || exit 1
run() { PMPBO_HIDIM_WORKERS=$2 python -B $D/screen_hidim.py $W $D/screen/$1.json $1 > $R/slurm_logs/hidim/screen_$1.out 2>&1; }
run HD_MAZDA_SCA 40 &
run HD_MAZDA 40 &
run HD_TRUSS200 64 &
wait
