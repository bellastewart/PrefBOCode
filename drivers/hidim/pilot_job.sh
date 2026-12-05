#!/bin/bash
#SBATCH -A m1266 -C cpu -N 1 -o /pscratch/sd/i/istewart/prefbo_runs/slurm_logs/hidim/pilot_%x_%j.out
# One whole node per pilot task file pair: Joint/PBO lines from v14_hidim, Staged lines from v14_hidim_btr, concurrently.
# usage: sbatch -q regular -t HH:MM:SS -J <TAG> pilot_job.sh NAME [NAME ...]
R=/pscratch/sd/i/istewart/prefbo_runs; D=$R/drivers/hidim
cd $D && sha256sum -c PREREG.sha256 || exit 1
# repro gate (PREREG §4): the three MOPTA08 reruns must be identical to v9_mopta08_full
for m in threeq/*pbo_v3__ threeq/*ours_v3_knownS__ baselines/*bope_then_refine_knownS__; do
  NEW=$(ls $R/v14_hidim/repro/${m}b100__s10.json) || { echo "repro missing: $m"; exit 1; }
  OLD=$R/v9_mopta08_full/$(dirname $m)/$(basename $NEW)
  python3 $D/compare_repro.py $NEW $OLD | tee -a $D/repro_gate.jsonl | grep -q '"queries_identical": true, "n_queries": [0-9]*, "checkpoint_U_rec_identical": true, "final_identical": true' || { echo "REPRO GATE FAILED: $m"; exit 1; }
done
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate; python $D/sync_caches.py || exit 1
MAIN=(); BTR=(); for n in "$@"; do MAIN+=($D/tasks/$n.main.tasks); BTR+=($D/tasks/$n.btr.tasks); done
NM=$(cat "${MAIN[@]}" | grep -c .); NB=$(cat "${BTR[@]}" | grep -c .)
NPAR=$NM bash $D/node_run_hidim.sh $R/workcopies/v14_hidim ${SLURM_JOB_NAME}_main "${MAIN[@]}" > $R/slurm_logs/hidim/${SLURM_JOB_NAME}_main.out 2>&1 &
NPAR=$NB bash $D/node_run_hidim.sh $R/workcopies/v14_hidim_btr ${SLURM_JOB_NAME}_btr "${BTR[@]}" > $R/slurm_logs/hidim/${SLURM_JOB_NAME}_btr.out 2>&1 &
wait
