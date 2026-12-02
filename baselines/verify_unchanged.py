#!/usr/bin/env python
"""Check that the baselines code copy does not change an existing method: rerun logged runs of the breadth block from the
copy (written to a scratch directory, never to a results directory) and compare every query and every checkpoint with
the log produced by the reviewed snapshot.

    python verify_unchanged.py OUT_DIR method[:seed] [method[:seed] ...]     (task = frozen breadth task 1, RE37 chebyshev)
"""
import json, os, sys, time, warnings

warnings.filterwarnings("ignore")
SNAP = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines"
sys.path.insert(0, SNAP)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
os.environ.setdefault("OMP_NUM_THREADS", "1")
from pmpbo.run import run_one

LOGS = "/pscratch/sd/i/istewart/prefbo_runs/suite_breadth"
out = sys.argv[1]
t = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"][0]
ok = True
for spec in sys.argv[2:]:
    method, seed = (spec.split(":") + ["0"])[:2]
    t0 = time.time()
    p = run_one(dict(problem=t["problem"], g=t["g"], a=t["a"], a_coords=t["a_coords"], lam=t["lam"], target_err=0.3, method=method, seed=int(seed),
                     budget=100, checkpoint_every=10, out=out, threads=1, overwrite=True))
    new, old = json.load(open(p)), json.load(open(os.path.join(LOGS, os.path.basename(p))))
    same_q = new["queries"] == old["queries"]
    same_c = [(c["n_human"], c["x_rec"], c["regret"]) for c in new["checkpoints"]] == [(c["n_human"], c["x_rec"], c["regret"]) for c in old["checkpoints"]]
    ok &= same_q and same_c
    print(f"{method} seed {seed}: {len(new['queries'])} queries identical: {same_q}; {len(new['checkpoints'])} checkpoints (x_rec, regret) identical: {same_c}; "
          f"code_version {old['code_version']} -> {new['code_version']}; {time.time() - t0:.0f} s (logged run: {old['timing']['total']:.0f} s)", flush=True)
print("ALL IDENTICAL" if ok else "DIFFERENCE FOUND")
