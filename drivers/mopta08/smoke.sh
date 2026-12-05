#!/bin/bash
# notes/68a step 4 (debug node): (i) equivalence of the new copy on existing problems: rerun two frozen truss
# confirmatory lines (TRUSS25 H cell, seed 10) in v8_mopta08 and compare with the v5_truss_conf logs;
# (ii) MOPTA08 smoke: the 5 pre-registered arms, dev seed 0, budget 20 (debug-node limit), cell A (lambda passed as $1, coords $2).
set -u
W=/pscratch/sd/i/istewart/prefbo_runs/workcopies/v8_mopta08
OUT=/pscratch/sd/i/istewart/prefbo_runs/v8_mopta08_smoke
LAM=$1; CO=$2; MODE=${3:-all}
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PMPBO_MOPTA_WORKERS=1
cd $W; mkdir -p $OUT/equiv $OUT/mopta
{
if [ $MODE != mopta ]; then for m in pbo_v3 sim_design_composite_v3; do
  echo "--problem TRUSS25 --g chebyshev --a bump --a-coords 9 11 13 --held-back none --lam 2.27 --target-err 0.3 --method $m --seed 10 --budget 100 --checkpoint-every 10 --out $OUT/equiv"
done; fi
if [ $MODE != equiv ]; then for m in sim_design_composite_v3 sim_design_composite_v3_knownS pbo_v3 pbo_v3_knownS pbo_v2_beta1; do
  echo "--problem MOPTA08 --g chebyshev --a bump --a-coords $CO --held-back none --lam $LAM --target-err 0.3 --method $m --seed 0 --budget 20 --checkpoint-every 10 --out $OUT/mopta"
done; fi
} > $OUT/smoke_$MODE.tasks
xargs -a $OUT/smoke_$MODE.tasks -P 7 -I{} bash -c '/usr/bin/time -f "%e s %M KB {}" python -W ignore -m pmpbo.run {} --threads 1 >/dev/null || echo "FAILED: {}"' 2>&1
python -I - <<EOF
import json, glob, os
for f in sorted(glob.glob("$OUT/equiv/*.json")):
    g = os.path.join("/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf", os.path.basename(f))
    a, b = json.load(open(f)), json.load(open(g))
    same_q = a["queries"] == b["queries"]; same_c = [c["U_rec"] for c in a["checkpoints"]] == [c["U_rec"] for c in b["checkpoints"]]
    print("EQUIV", os.path.basename(f), "queries identical:", same_q, "checkpoint U_rec identical:", same_c, "final regret", a["final"]["regret"], b["final"]["regret"], "hash new/old", a["code_version"], b["code_version"])
for f in sorted(glob.glob("$OUT/mopta/*.json")):
    a = json.load(open(f))
    print("MOPTA", a["method"], "counts", a["counts"], "final regret/s", round(a["final"]["regret"] / a["noise_scale_s"], 3),
          "n20 regret/s", [round(c["regret"] / a["noise_scale_s"], 3) for c in a["checkpoints"] if c["n_human"] == 20], "wall", a["timing"].get("total"), "hash", a["code_version"])
EOF
