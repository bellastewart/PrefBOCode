#!/bin/bash
# usage: run_node.sh TASKFILE NPAR CODE_DIR ERRFILE
set -uo pipefail
TASKS=$1; NPAR=$2; CODE=$3; ERR=$4
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$CODE"
echo "$(date) $(hostname): $(grep -c . "$TASKS") lines, NPAR=$NPAR, code $(python -c 'from pmpbo.util import code_version; print(code_version())')"
grep -v '^$' "$TASKS" | xargs -P "$NPAR" -I{} bash -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>"$0" || echo "FAILED: {}" >> "$0"' "$ERR"
echo "$(date) done"
