#!/bin/bash
#SBATCH -A m1266 -C cpu -N 5 -q regular -t 12:00:00 -J hd_bl_rest -o /pscratch/sd/i/istewart/prefbo_runs/slurm_logs/hidim/rest_%j.out
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
python $D/make_rest_tasks.py 5
for I in 0 1 2 3 4; do srun -N1 -n1 -c 256 --cpu-bind=none --exclusive bash $D/rest_node.sh $I & done
wait
