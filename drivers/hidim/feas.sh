#!/bin/bash
R=/pscratch/sd/i/istewart/prefbo_runs
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
W=$R/workcopies/v14_hidim; D=$R/drivers/hidim
# Mazda extras (no sign set: only the raw binary checks)
for n in HD_MAZDA_SCA HD_MAZDA; do python -B $D/feas_hidim.py $W $D/feas_mazda.jsonl $n > $R/slurm_logs/hidim/feas_$n.out 2>&1 & done
# generic checks for the python problems (slow ones with a worker pool)
for n in HD_CEC_p6 HD_CEC_p7 HD_CEC_p26 HD_CEC_p34 HD_CEC_p35 HD_CEC_p36 HD_CEC_p37 HD_CEC_p38 HD_CEC_p39 HD_CEC_p41 HD_CEC_p45 HD_CEC_p46 HD_CEC_p47 HD_CEC_p48 HD_CEC_p49 HD_CEC_p50 HD_CEC_p40 HD_CEC_p42 HD_CEC_p43; do
  PMPBO_HIDIM_WORKERS=1 python -B $D/feas_hidim.py $W $D/feas_generic.jsonl $n > $R/slurm_logs/hidim/feas_$n.out 2>&1 &
done
for n in HD_TRUSS200 HD_CEC_p33 HD_CEC_p44; do
  PMPBO_HIDIM_WORKERS=24 python -B $D/feas_hidim.py $W $D/feas_generic.jsonl $n > $R/slurm_logs/hidim/feas_$n.out 2>&1 &
done
wait
