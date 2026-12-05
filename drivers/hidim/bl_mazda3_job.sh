#!/bin/bash
#SBATCH -A m1266 -C cpu -N 1 -q regular -t 09:00:00 -J hd_bl_mz3 -o /pscratch/sd/i/istewart/prefbo_runs/slurm_logs/hidim/bl_mz3_%j.out
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim
NPAR=50 bash $D/node_run_hidim.sh $R/workcopies/v14_hidim_btr BL_mazda3 $D/tasks/BL_mazda3.tasks > $R/slurm_logs/hidim/BL_mazda3.out 2>&1
