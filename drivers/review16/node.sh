#!/bin/bash
# v16 review runs: node I of N takes every N-th task line (heavy runs first), 126 single-thread runs at a time.
I=$SLURM_NODEID; N=$SLURM_NNODES; D=/pscratch/sd/i/istewart/prefbo_runs/drivers/review16
W=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v16_review
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $W
awk -v n=$N -v i=$I 'NR % n == i' $D/R16.tasks > $D/node$I.tasks
echo "$(date) node $I: $(wc -l < $D/node$I.tasks) runs"
xargs -a $D/node$I.tasks -P 126 -I{} sh -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>'"$D"'/err_node'"$I"'.log || echo "FAILED: {}" >> '"$D"'/err_node'"$I"'.log'
echo "$(date) node $I done"
