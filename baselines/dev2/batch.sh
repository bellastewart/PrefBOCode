#!/bin/bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
cd /global/u2/i/istewart/prefBO/baselines
run() { python -W ignore dev2/run_dev.py "$@" 2>&1 | grep -v "Warn\|warn" | cut -c1-600; }
if [ "$1" = A ]; then
  run bope_then_refine 0 1 2; run bope_then_pick_k30 0; run mobo_then_pick_sched 0
else
  run pickrefine:opt 0 1 2 3 4; run residual_two_phase_lin 0 1 2; run residual_two_phase_wlin 0 1 2; run residual_two_phase_lin_sched 0 1 2
  run residual_two_phase_wlin_sched 0 1 2; run residual_two_phase_trueg 0 1 2; run residual_two_phase_trueg_sched 0 1 2
  run ours_v2_beta1_simsfirst 0 1 2; run random_then_pick_chal 0 1 2; run sim_design_composite_v2_beta1_simsfirst 0
fi
