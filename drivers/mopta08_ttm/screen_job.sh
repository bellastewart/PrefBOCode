#!/bin/bash
# v15 target-then-minimize: MOPTA08 cell A screening (same rule as the Chebyshev cell, MOPTA_AMENDED=1), workcopy v15_ttm.
set -u
D=/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08_ttm; W=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v15_ttm
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
export PMPBO_MOPTA_WORKERS=200 OMP_NUM_THREADS=1 MOPTA_AMENDED=1
cd $D
$PY -B screen_mopta08_ttm.py $W /pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08/feas_out $D/screen_rows.json A
echo "=== screening finished $(date)"
