#!/bin/bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
cd /global/u2/i/istewart/prefBO/baselines
run() { python -W ignore dev3/run_dev3.py "$@" 2>&1 | grep -v "Warn\|warn" | cut -c1-700; }
m=$1
run L50 $m 0; run L50 $m 1; run L50 $m 2; run L20 $m 0
