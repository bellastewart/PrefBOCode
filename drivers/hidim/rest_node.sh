#!/bin/bash
# One node of the leftover baseline runs. usage (inside an allocation): srun -N1 -n1 --exclusive rest_node.sh I
I=$1; R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PMPBO_MOPTA_WORKERS=1 PMPBO_HIDIM_WORKERS=1
NPAR=126
if [ "$I" = 0 ]; then
  # repro gate (lost when 62567575 timed out): MOPTA08 seed 10 must match v9_mopta08_full/baselines exactly
  NPAR=123; T="--problem MOPTA08 --g chebyshev --a bump --a-coords 0 1 2 --held-back none --lam 1.31 --target-err 0.3"
  for m in bope residual_two_phase_lin_knownS residual_two_phase_trueg_knownS; do
    (cd $R/workcopies/v14_hidim_btr && python -W ignore -m pmpbo.run $T --method $m --seed 10 --budget 100 --checkpoint-every 10 --out $R/v14_hidim/repro_bl/baselines --threads 1 > $R/slurm_logs/hidim/repro_bl_$m.out 2>&1) &
  done
fi
[ -s $D/tasks/REST_node$I.tasks ] && NPAR=$NPAR bash $D/node_run_hidim.sh $R/workcopies/v14_hidim_btr REST_node$I $D/tasks/REST_node$I.tasks > $R/slurm_logs/hidim/REST_node$I.out 2>&1
wait
