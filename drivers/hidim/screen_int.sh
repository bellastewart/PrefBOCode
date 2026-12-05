#!/bin/bash
# Screening of the python candidates on the interactive node (one process per candidate; worker pools for slow ones)
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim; W=$R/workcopies/v14_hidim
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
run() { PMPBO_HIDIM_WORKERS=$2 python -B $D/screen_hidim.py $W $D/screen/$1.json $1 > $R/slurm_logs/hidim/screen_$1.out 2>&1; }
for n in HD_CEC_p6 HD_CEC_p34 HD_CEC_p35 HD_CEC_p36 HD_CEC_p37 HD_CEC_p38 HD_CEC_p39 HD_CEC_p41 HD_CEC_p45 HD_CEC_p46 HD_CEC_p47 HD_CEC_p48 HD_CEC_p49 HD_CEC_p50; do run $n 1 & done
for n in HD_CEC_p40 HD_CEC_p42 HD_CEC_p43; do run $n 4 & done
for n in HD_CEC_p33 HD_CEC_p44; do run $n 16 & done
wait
