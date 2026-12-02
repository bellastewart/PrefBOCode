#!/bin/bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
cd /global/u2/i/istewart/prefBO/baselines
run() { python -W ignore dev3/run_dev3.py "$@" 2>&1 | grep -v "Warn\|warn" | cut -c1-700; }
if [ "$1" = A ]; then run L50 residual_two_phase_lin_knownS 0; run L50 residual_two_phase_trueg_knownS 0; run L50 residual_two_phase_lin_v3 0
else run L50 bope_then_refine_knownS 0; fi
