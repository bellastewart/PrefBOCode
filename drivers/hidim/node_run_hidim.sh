#!/bin/bash
# drivers/node_run.sh, unchanged logic; task/warm lists and logs kept under drivers/hidim and slurm_logs/hidim.
# usage: node_run_hidim.sh CODE_DIR TAG TASKFILE [TASKFILE...]
set -uo pipefail
CODE_DIR=$1; TAG=$2; shift 2
NPAR="${NPAR:-126}"
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PMPBO_MOPTA_WORKERS=1 PMPBO_HIDIM_WORKERS=1
cd "$CODE_DIR"
ERR=$R/slurm_logs/hidim/${TAG}_${SLURM_JOB_ID:-local}.runs.err
ALL=$D/tasks/${TAG}.all.tasks
cat "$@" | grep -v '^$' > "$ALL"
WARM=$D/tasks/${TAG}.warm.tasks
sed -E "s/--method [^ ]+/--method pbo_v2_beta1/; s/--seed [0-9]+/--seed 0/; s/--budget [0-9]+/--budget 5/; s#--out [^ ]+#--out $R/v14_hidim/warm_$TAG#; s/--checkpoint-every [0-9]+//" "$ALL" | sed 's/  */ /g; s/ $//' | sort -u > "$WARM"
echo "$(date) $(hostname) code=$CODE_DIR: warm $(wc -l < "$WARM") distinct tasks, then $(wc -l < "$ALL") runs, $NPAR parallel"
xargs -a "$WARM" -P "$NPAR" -I{} bash -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>"$0" || echo "WARM FAILED: {}" >&2' "$ERR"
echo "$(date) warm done"
xargs -a "$ALL" -P "$NPAR" -I{} bash -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>"$0" || echo "FAILED: {}" >&2' "$ERR"
echo "$(date) done"
