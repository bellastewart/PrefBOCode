#!/bin/bash
# notes/62 §7: held-out embedding runs (node_run.sh, NPAR 126) + S5 HeSBO floor (4 threads) on one node.
WC=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v7_embed_heldout
T=/global/u2/i/istewart/prefBO/baselines/tasks_embed
H=/global/u2/i/istewart/prefBO/results_v7_embed/hesbo_floor
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
( cd $H && OMP_NUM_THREADS=4 python -W ignore hesbo_floor.py $WC $H/hesbo_floor.csv 4 > $H/hesbo_floor.log 2>&1; echo "hesbo exit $?" >> $H/hesbo_floor.log ) &
NPAR=126 bash /pscratch/sd/i/istewart/prefbo_runs/drivers/node_run.sh $WC v7_embed_heldout $T/E1_oracle.tasks $T/E2_learned_embedding.tasks
wait
echo "$(date) all done"
