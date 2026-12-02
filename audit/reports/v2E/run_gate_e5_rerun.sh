#!/bin/bash
# Phase 2 for the E5 directories: candidates restricted to logs with logged wall time <= 90 s (the login node is
# 2-3x slower than the compute nodes; budget-150 runs take up to 47 min there).
cd /global/u2/i/istewart/prefBO/audit
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P=/pscratch/sd/i/istewart/envs/prefbo/bin/python; R=/pscratch/sd/i/istewart/prefbo_runs; CODE=$R/code_snapshots/v2_584c521
for d in $(cd $R && ls -d v2_E5_*); do
  $P audit.py $R/$d --code-dir $CODE --no-probe --skip ABCDEG --rerun 3 --rerun-max-seconds 90 --threads 1 --max-procs 3 --report reports/v2E/${d}_RERUN.md > reports/v2E/${d}_rerun.console.txt 2>&1; echo "$d rerun exit $?"
done
echo ALLDONE2
