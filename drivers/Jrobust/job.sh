#!/bin/bash
#SBATCH -A m1266 -C cpu -q regular -N 2 -t 03:00:00 -J Jrobust
#SBATCH -o /pscratch/sd/i/istewart/prefbo_runs/slurm_logs/Jrobust_%j.out
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/Jrobust
srun -N2 -n2 --ntasks-per-node=1 -c 256 --cpu-bind=none bash -c '
case $SLURM_NODEID in
  0) NPAR=120 bash '$R'/drivers/node_run.sh '$R'/workcopies/v10_J_R3 Jrobust_r3 '$D'/r3.tasks > '$R'/slurm_logs/Jrobust_r3.out 2>&1 ;;
  1) NPAR=110 bash '$R'/drivers/node_run.sh '$R'/workcopies/v10_J_btr Jrobust_btr '$D'/btr.tasks > '$R'/slurm_logs/Jrobust_btr.out 2>&1 ;;
esac'
