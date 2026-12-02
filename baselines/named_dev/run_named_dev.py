#!/usr/bin/env python
"""Named-baseline development runs. RE37 ONLY. Each invocation has a BEFORE entry in ../NAMED_LEDGER.md; results -> results.jsonl.
    run_named_dev.py NAT|L20|L50 METHOD seed [seed ...]"""
import json, os, resource, sys, time, warnings
warnings.filterwarnings("ignore")
SNAP = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named"
sys.path.insert(0, SNAP)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[k] = "1"
import torch
torch.set_num_threads(1)
from pmpbo.run import run_one
from pmpbo.util import code_version
HERE = os.path.dirname(os.path.abspath(__file__))
TASKS = {"L50": dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2], lam=3.12, lift_d=50, target_err=0.3),
         "L20": dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2], lam=3.14, lift_d=20, target_err=0.3),
         "NAT": dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2, 3], lam=1.0, target_err=0.3)}
cell, method, seeds = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3:]]
assert cell in TASKS
for seed in seeds:
    t0, c0 = time.time(), time.process_time()
    p = run_one(dict(**TASKS[cell], method=method, seed=seed, budget=100, checkpoint_every=10, out=os.path.join(HERE, "logs"), threads=1, overwrite=True))
    L = json.load(open(p)); s = L["noise_scale_s"]; cps = L["checkpoints"]
    rec = dict(cell=cell, method=method, seed=seed, curve=[round(c["regret"] / s, 2) for c in cps],
               final_gh_a=[round(cps[-1]["regret_gh"] / s, 2), round(cps[-1]["regret_a"] / s, 2)], counts=L["counts"],
               wall=round(time.time() - t0), cpu=round(time.process_time() - c0), maxrss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2),
               fit_failures=L["fit_failures"], code=code_version(), log=p)
    open(os.path.join(HERE, "results.jsonl"), "a").write(json.dumps(rec) + "\n")
    print(json.dumps(rec), flush=True)
