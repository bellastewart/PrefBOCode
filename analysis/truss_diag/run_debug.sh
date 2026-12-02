#!/bin/bash
# Batch of replays for the truss diagnosis; run inside one debug-QOS CPU node (salloc ... bash run_debug.sh).
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONWARNINGS=ignore
PKG=/pscratch/sd/i/istewart/prefbo_runs/truss_diag_pkg
R=/pscratch/sd/i/istewart/prefbo_runs/v5_bopeprobs_C
D=/global/u2/i/istewart/prefBO/analysis/truss_diag
OUT=$D/out; mkdir -p $OUT
jobs=()
# d2 final-checkpoint replays
for cell in TRUSS72_chebyshev TRUSS72_target_then_min TRUSS120_target_then_min TRUSS120_chebyshev TRUSS25_chebyshev; do
  for arm in ours_v3_knownS ours_v3 sim_design_composite_v3_knownS; do
    for s in 0 1 2 3 4 5 6 7 8 9; do
      f=$(ls $R/${cell}_bump_*__${arm}__b100__s$s.json)
      jobs+=("python $D/d2_replay.py $PKG $f -1 > $OUT/d2_${cell}_${arm}_s$s.txt 2>/dev/null")
    done
  done
done
f=$(ls $R/TRUSS72g_chebyshev_bump_*__ours_v3_knownS__b100__s4.json); jobs+=("python $D/d2_replay.py $PKG $f -1 > $OUT/d2_TRUSS72g_chebyshev_ours_v3_knownS_s4.txt 2>/dev/null")
# trajectories (all checkpoints) for two failing seeds
for s in 0 1; do
  f=$(ls $R/TRUSS72_chebyshev_bump_*__ours_v3_knownS__b100__s$s.json)
  for c in 0 1 2 3 4 5 6 7 8; do jobs+=("python $D/d2_replay.py $PKG $f $c > $OUT/traj_TRUSS72_chebyshev_s${s}_c$c.txt 2>/dev/null"); done
done
# d4 outcome-GP check: bope + all simulator arms, all truss cells
for f in $R/*__bope__*.json $R/*__ours_v3_knownS__*.json $R/*__ours_v3__*.json $R/*__sim_design_composite_v3_knownS__*.json $R/*__sim_design_composite_v3__*.json; do
  b=$(basename $f .json); jobs+=("python $D/d4_hmodel.py $PKG $f > $OUT/d4_$b.txt 2>/dev/null")
done
echo "${#jobs[@]} jobs"
printf '%s\n' "${jobs[@]}" | xargs -P 120 -I{} bash -c "{}"
echo done
