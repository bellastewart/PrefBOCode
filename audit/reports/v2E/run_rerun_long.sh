#!/bin/bash
# Directories in which every run is longer than the rerun time limit: rerun the 3 shortest runs of each.
cd /global/u2/i/istewart/prefBO/audit
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P=/pscratch/sd/i/istewart/envs/prefbo/bin/python; R=/pscratch/sd/i/istewart/prefbo_runs; CODE=$R/code_snapshots/v2_584c521
until grep -q STATICDONE reports/v2E/run_static.log; do sleep 10; done
for d in v2_E5_da1_NS10d v2_E5_da2_NS10d v2_E5_da4_NS10d v2_E5_da4_lam2_NS10d v2_E5_heldback_NS10d v2_E2_dim_NS500 v2_E2_dim_NS600; do
  $P audit.py $R/$d --code-dir $CODE --no-probe --skip ABCDEG --rerun 3 --rerun-fastest --threads 1 --max-procs 3 --report reports/v2E/${d}_RERUN.md > reports/v2E/${d}_rerun.console.txt 2>&1; echo "$d rerun exit $? $(date +%H:%M)"
done
echo ALLDONE3
