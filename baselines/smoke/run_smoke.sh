#!/bin/bash
# Smoke / timing runs on the DEVELOPMENT task only (RE37, bump a on coordinates 0-3, lambda = 1; not a breadth task).
# usage: run_smoke.sh method [method ...]   (budget 100, checkpoints every 10, seed 0, one thread)
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
HERE=/global/u2/i/istewart/prefBO/baselines/smoke
cd /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines
for m in "$@"; do
  python -W ignore -m pmpbo.run --problem RE37 --g chebyshev --a bump --a-coords 0 1 2 3 --lam 1 --target-err 0.3 --method $m --seed 0 \
      --budget 100 --out $HERE/logs --checkpoint-every 10 --threads 1 --overwrite > /dev/null 2>> $HERE/smoke.err || echo "FAILED $m"
  python - <<PY
import json, glob
p = glob.glob("$HERE/logs/*__${m}__b100__s0.json")[0]
L = json.load(open(p)); s = L["noise_scale_s"]
print("$m", "| counts", L["counts"], "| timing", {k: round(v) for k, v in L["timing"].items()}, "| regret/s at 10..100:", [round(c["regret"] / s, 2) for c in L["checkpoints"]],
      "| fit_status", L["fit_status"], "| settings", {k: v for k, v in L.get("baseline_settings", {}).items() if k not in ("candidates", "candidate_regret")},
      "| cand", [c.get("n_candidates") for c in L["checkpoints"]][-1], flush=True)
PY
done
