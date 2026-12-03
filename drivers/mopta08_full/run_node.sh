#!/bin/bash
# One whole node per task file. Node 0: workcopy v8_mopta08 (three-query engine); nodes 1-2: v8_mopta08_btr (baselines).
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/mopta08_full
export PMPBO_MOPTA_WORKERS=1
case $SLURM_NODEID in
  0) NPAR=120 bash $R/drivers/node_run.sh $R/workcopies/v8_mopta08 mopta_full_A $D/nodeA.tasks > $R/slurm_logs/mopta_full_A.out 2>&1 ;;
  1) NPAR=80 bash $R/drivers/node_run.sh $R/workcopies/v8_mopta08_btr mopta_full_B $D/nodeB.tasks > $R/slurm_logs/mopta_full_B.out 2>&1 ;;
  2) NPAR=60 bash $R/drivers/node_run.sh $R/workcopies/v8_mopta08_btr mopta_full_C $D/nodeC.tasks > $R/slurm_logs/mopta_full_C.out 2>&1 ;;
esac
