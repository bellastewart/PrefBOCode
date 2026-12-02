#!/bin/bash
# one debug node: r6 a_hat intervention, 40 replays in parallel
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONWARNINGS=ignore
PKG=/pscratch/sd/i/istewart/prefbo_runs/truss_diag_pkg; R=/pscratch/sd/i/istewart/prefbo_runs/v5_bopeprobs_C
D=/global/u2/i/istewart/prefBO/analysis/truss_diag_review
jobs=()
for cell in TRUSS72_chebyshev TRUSS72_target_then_min; do for arm in ours_v3 ours_v3_knownS; do for s in 0 1 2 3 4 5 6 7 8 9; do
  f=$(ls $R/${cell}_bump_*__${arm}__b100__s$s.json); jobs+=("python $D/r6_ahat.py $PKG $f > $D/out/r6_${cell}_${arm}_s$s.txt 2>/dev/null")
done; done; done
printf '%s\n' "${jobs[@]}" | xargs -P 40 -I{} bash -c "{}"
echo done
