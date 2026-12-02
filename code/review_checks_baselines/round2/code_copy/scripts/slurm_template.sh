#!/bin/bash
# Array-job template for pmpbo experiments on Perlmutter (CPU, shared QOS).
# WRITTEN, NOT SUBMITTED by the implementation agent. The manager submits.
#
# An experiment = a task file (one line of `pmpbo.run` arguments per run,
# from scripts/make_tasks.py) + one sbatch command:
#
#   cd /global/u2/i/istewart/prefBO/code
#   python scripts/make_tasks.py --experiment wave1 ... > /pscratch/sd/i/istewart/prefbo_runs/wave1.tasks
#   N=$(wc -l < /pscratch/sd/i/istewart/prefbo_runs/wave1.tasks); PACK=8
#   mkdir -p /pscratch/sd/i/istewart/prefbo_runs/slurm_logs
#   sbatch --array=0-$(( (N + PACK - 1) / PACK - 1 ))%40 --time=01:00:00 \
#          --export=ALL,TASKS=/pscratch/sd/i/istewart/prefbo_runs/wave1.tasks,PACK=$PACK scripts/slurm_template.sh
#
# Each array task runs PACK consecutive lines of the task file in sequence.
# Runs are idempotent: pmpbo.run writes <out>/<config>__<method>__b<budget>__s<seed>.json
# atomically and skips a run whose file already exists, so requeues and
# re-submissions of the same task file only fill in what is missing.
# --time: set to 2 x PACK x (measured wall time of the slowest method); see
# `make_tasks.py --dry-run`.
#SBATCH --account=m1266
#SBATCH --constraint=cpu
#SBATCH --qos=shared
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --time=01:00:00
#SBATCH --job-name=pmpbo
#SBATCH --output=/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/%x_%A_%a.out
#SBATCH --error=/pscratch/sd/i/istewart/prefbo_runs/slurm_logs/%x_%A_%a.err
#SBATCH --requeue
set -uo pipefail

: "${TASKS:?set TASKS=/path/to/task_file via --export}"
PACK="${PACK:-1}"
THREADS="${SLURM_CPUS_PER_TASK:-4}"

source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
export OMP_NUM_THREADS=$THREADS MKL_NUM_THREADS=$THREADS OPENBLAS_NUM_THREADS=$THREADS
cd /global/u2/i/istewart/prefBO/code

START=$(( SLURM_ARRAY_TASK_ID * PACK + 1 ))
END=$(( START + PACK - 1 ))
FAIL=0
echo "array task ${SLURM_ARRAY_TASK_ID}: lines ${START}-${END} of ${TASKS} on $(hostname), ${THREADS} threads"
while IFS= read -r LINE; do
  [ -z "$LINE" ] && continue
  echo "$(date +%T) RUN  $LINE"
  # shellcheck disable=SC2086
  if python -W ignore -m pmpbo.run $LINE --threads "$THREADS"; then
    echo "$(date +%T) DONE"
  else
    echo "$(date +%T) FAILED: $LINE" >&2
    FAIL=1
  fi
done < <(sed -n "${START},${END}p" "$TASKS")
exit $FAIL
