#!/bin/bash
# pilot_job.sh run with srun inside an interactive allocation (SLURM_JOB_NAME set by caller)
export SLURM_JOB_NAME=$1; shift
bash /pscratch/sd/i/istewart/prefbo_runs/drivers/hidim/pilot_job.sh "$@"
