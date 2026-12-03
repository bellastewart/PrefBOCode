#!/bin/bash
# Manager's whole-node driver: warm ground-truth caches (one run per distinct task), then run every task line.
# usage: node_run.sh CODE_DIR TAG TASKFILE [TASKFILE...]
set -uo pipefail
CODE_DIR=$1; TAG=$2; shift 2
NPAR="${NPAR:-126}"
R=/pscratch/sd/i/istewart/prefbo_runs
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$CODE_DIR"
ERR=$R/slurm_logs/${TAG}_${SLURM_JOB_ID:-local}.runs.err
ALL=$R/drivers/${TAG}.all.tasks
cat "$@" | grep -v '^$' > "$ALL"
WARM=$R/drivers/${TAG}.warm.tasks
sed -E "s/--method [^ ]+/--method pbo_v2_beta1/; s/--seed [0-9]+/--seed 0/; s/--budget [0-9]+/--budget 5/; s#--out [^ ]+#--out $R/warm_$TAG#; s/--checkpoint-every [0-9]+//" "$ALL" | sed 's/  */ /g; s/ $//' | sort -u > "$WARM"
echo "$(date) $(hostname) code=$CODE_DIR: warm $(wc -l < "$WARM") distinct tasks, then $(wc -l < "$ALL") runs, $NPAR parallel"
xargs -a "$WARM" -P "$NPAR" -I{} bash -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>"$0" || echo "WARM FAILED: {}" >&2' "$ERR"
echo "$(date) warm done"
xargs -a "$ALL" -P "$NPAR" -I{} bash -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>"$0" || echo "FAILED: {}" >&2' "$ERR"
echo "$(date) done"
