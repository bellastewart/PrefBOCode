#!/bin/bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
cd /global/u2/i/istewart/prefBO/baselines
run() { python -W ignore dev3/run_dev3.py "$@" 2>&1 | grep -v "Warn\|warn" | cut -c1-700; }
if [ "$1" = B ]; then
  export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
  python -W ignore verify_unchanged3.py /tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/verify3 pbo_v3_knownS 2>&1 | grep -v "Warn\|warn" | tee dev3/verify_unchanged3.out
  run L50 bope_then_refine_knownS 1
else
  until [ "$(grep -c real dev3/batchA.out)" -ge 1 ]; do sleep 3; done
  run L50 residual_two_phase_lin_knownS 1; run L50 residual_two_phase_trueg_knownS 1
fi
