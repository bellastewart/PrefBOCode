#!/bin/bash
# notes/68a §9: cell B reference search = cell A's stage 1 (ref_mopta08.py) + stage 2 (ref_stage2.py), both pre-set
# here before cell B's screening row exists. Runs on the passing B row (first choice, or fallback if that one passed).
set -u
D=/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08; W=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
cd $D
PMPBO_MOPTA_WORKERS=200 $PY -B ref_mopta08.py $W $D/screen_rows.json B $D/ref_B.json
cp $D/ref_B.json $D/ref_B_stage1.json
PMPBO_MOPTA_WORKERS=64 $PY -B ref_stage2.py $W $D/ref_B.json
