#!/bin/bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
C4=/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines4
SC=/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/check4
cd $C4
T="--problem RE37 --g chebyshev --a bump --a-coords 0 1 2 --lam 3.14 --lift-d 20 --target-err 0.3"
if [ "$1" = A ]; then
  python -m pytest pmpbo/tests/test_baselines3.py -q -p no:cacheprovider 2>&1 | grep -v "Warning\|warnings.warn" | tail -15 | cut -c1-300
  python -W ignore -m pmpbo.run $T --method bope_then_refine_knownS_o40 --seed 0 --budget 30 --checkpoint-every 10 --out $SC/smoke --threads 1 --overwrite >/dev/null 2>&1
  python - <<PY
import json,glob
L=json.load(open(glob.glob("$SC/smoke/*.json")[0])); s=L["noise_scale_s"]
print("SMOKE o40 d=20 budget 30:", L["counts"], "schedule", L["schedule"][42:], "settings", {k:L["baseline_settings"][k] for k in ("frac_outcome","n_outcome","known_S","weights")}, "code", L["code_version"], "regret/s", [round(c["regret"]/s,2) for c in L["checkpoints"]], "wall", round(L["timing"]["total"]))
PY
else
  python -W ignore -m pmpbo.run $T --method bope_then_refine_knownS --seed 0 --budget 100 --checkpoint-every 10 --out $SC/repro --threads 1 --overwrite >/dev/null 2>&1
  python - <<PY
import json,glob
n=json.load(open(glob.glob("$SC/repro/*.json")[0])); o=json.load(open(glob.glob("/global/u2/i/istewart/prefBO/baselines/dev3/logs/*L20*__bope_then_refine_knownS__b100__s0.json")[0]))
same=n["queries"]==o["queries"] and [(c["x_rec"],c["regret"]) for c in n["checkpoints"]]==[(c["x_rec"],c["regret"]) for c in o["checkpoints"]] and {k:v for k,v in n["baseline_settings"].items() if k!="stage1_timing"}=={k:v for k,v in o["baseline_settings"].items() if k!="stage1_timing"}
print("REPRO bope_then_refine_knownS lifted RE37 d=20 seed 0:", len(n["queries"]), "queries,", len(n["checkpoints"]), "checkpoints, settings identical to the K6 validation log:", same, "| code", o["code_version"], "->", n["code_version"])
PY
fi
