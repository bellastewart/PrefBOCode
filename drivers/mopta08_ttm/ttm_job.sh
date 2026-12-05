#!/bin/bash
#SBATCH -A m1266 -C cpu -N 1 -q regular -t 12:00:00 -J mopta_ttm -o /pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08_ttm/ttm_%j.out
# v15 target-then-minimize MOPTA08 runs: 111 single-thread runs packed on one node (xargs -d '\n': no quote processing).
set -u
D=/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08_ttm
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PMPBO_MOPTA_WORKERS=1
echo "$(date) warm $(wc -l < $D/TTM.tasks) runs"
W1=$(head -1 $D/TTM.tasks); w=${W1%%|*}; a=${W1#*|}; a=$(echo "$a" | sed -E 's/--seed [0-9]+/--seed 0/; s/--budget 100/--budget 5/; s#--out [^ ]+#--out /pscratch/sd/i/istewart/prefbo_runs/v15_mopta08_ttm/warm#')
(cd "$w" && eval python -W ignore -m pmpbo.run $a --threads 1 > $D/warm.log 2>&1) || { echo "warm FAILED"; exit 1; }
python $D/sync_caches_ttm.py || exit 1
echo "$(date) start $(wc -l < $D/TTM.tasks) runs"
xargs -d '\n' -a $D/TTM.tasks -P 120 -I{} bash -c 'w=${1%%|*}; a=${1#*|}; cd "$w" && eval python -W ignore -m pmpbo.run $a --threads 1 >/dev/null 2>>'"$D"'/ttm_runs.err || echo "FAILED: $1" >> '"$D"'/ttm_runs.err' _ {}
echo "$(date) done"
