#!/bin/bash
# Whole-node job: runs every line of a task file, NPAR runs at a time, 1 thread each.
# Submitted by the manager. Usage:
#   sbatch --time=02:00:00 --export=ALL,TASKS=/path/to/file.tasks,NPAR=100 scripts/slurm_node.sh
# Runs are idempotent (pmpbo.run skips a run whose output file exists), so the
# same task file can be resubmitted to fill in whatever is missing.
#SBATCH --account=m1266
#SBATCH --constraint=cpu
#SBATCH --qos=regular
#SBATCH --nodes=1
#SBATCH --exclusive
#SBATCH --job-name=pmpbo_node
#SBATCH --output=/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/%x_%j.out
#SBATCH --error=/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/%x_%j.err
set -uo pipefail
: "${TASKS:?set TASKS=/path/to/task_file via --export}"
NPAR="${NPAR:-100}"
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "${CODE_DIR:-/global/u2/i/istewart/prefBO/code}"
echo "$(date) node $(hostname): $(wc -l < "$TASKS") task lines, $NPAR in parallel"
# shellcheck disable=SC2016
grep -v '^$' "$TASKS" | xargs -P "$NPAR" -I{} bash -c 'python -W ignore -m pmpbo.run {} --threads 1 >/dev/null 2>>"$0" || echo "FAILED: {}" >&2' "/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/pmpbo_node_${SLURM_JOB_ID}.runs.err"
echo "$(date) done"
