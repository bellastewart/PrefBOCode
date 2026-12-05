#!/bin/bash
# notes/68a §9: finish cell B screening under the amended rule (MOPTA_AMENDED=1; resumes from memo_chunks),
# then the pre-set cell-B reference search (job_refB.sh, hash recorded before cell B's row existed).
set -u
D=/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08
W=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08
PY=/pscratch/sd/i/istewart/envs/prefbo/bin/python
export PMPBO_MOPTA_WORKERS=200 OMP_NUM_THREADS=1 MOPTA_AMENDED=1 PYTHONUNBUFFERED=1
cd $D
sha256sum -c screen_mopta08_B.sha256 job_refB.sha256 || exit 1
$PY -B screen_mopta08.py $W $D/feas_out $D/screen_rows.json B
echo "=== screening B finished $(date)"
bash $D/job_refB.sh
echo "=== reference B finished $(date)"
