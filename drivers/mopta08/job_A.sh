#!/bin/bash
# notes/68a: finish cell A screening (resumes from the persisted memo), then the cell-A reference search.
set -u
D=/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08
W=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
export PMPBO_MOPTA_WORKERS=200 OMP_NUM_THREADS=1
cd $D
$PY -B screen_mopta08.py $W $D/feas_out $D/screen_rows.json A
echo "=== screening finished $(date)"
$PY -B ref_mopta08.py $W $D/screen_rows.json A $D/ref_A.json
echo "=== reference finished $(date)"
