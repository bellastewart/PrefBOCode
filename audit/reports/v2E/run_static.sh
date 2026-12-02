#!/bin/bash
cd /global/u2/i/istewart/prefBO/audit
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P=/pscratch/sd/i/istewart/envs/prefbo/bin/python; R=/pscratch/sd/i/istewart/prefbo_runs; CODE=$R/code_snapshots/v2_584c521; T=/global/u2/i/istewart/prefBO/results_v2/slurm_tasks
tasks_of() { case $1 in v2_E1*) echo $T/E1_confirm.tasks;; v2_E2*) echo $T/E2_dim_NS.tasks;; v2_E3*) echo $T/E3_noise_budget.tasks;; v2_E4*) echo $T/E4_cost.tasks;; v2_E5_heldback*) echo $T/E5_optional_heldback_fails_rule.tasks;; v2_E5*) echo $T/E5_theorem_regime.tasks;; esac; }
export -f tasks_of; export P R CODE T
(cd $R && ls -d v2_E*) | xargs -P 3 -I{} bash -c '$P audit.py $R/{} --code-dir $CODE --tasks $(tasks_of {}) --threads 1 --max-procs 1 --report reports/v2E/{}.md > reports/v2E/{}.console.txt 2>&1; echo "{} static exit $?"'
echo STATICDONE
