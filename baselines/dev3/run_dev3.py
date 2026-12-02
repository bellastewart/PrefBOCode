#!/usr/bin/env python
"""Round-3 development runs. RE37 ONLY. Every invocation has a BEFORE entry in ../DEV_LEDGER.md; results -> dev3/results.jsonl.

    run_dev3.py L50|L20 METHOD seed ...        registered method on lifted RE37 (d = 50: lambda 3.12; d = 20: lambda 3.14; S = {0,1,2})
    run_dev3.py NAT diag:PROXY[:sched] seed .. the marginalised-weights engine with the v2 candidate sets on the round-2 development
                                                task (native RE37, bump on 0-3, lambda 1), where the stuck runs were seen
"""
import json, os, resource, sys, time, warnings

warnings.filterwarnings("ignore")
SNAP = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines3"
sys.path.insert(0, SNAP)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[k] = "1"
import torch

torch.set_num_threads(1)
from pmpbo.methods import MethodConfig
from pmpbo.run import run_one
from pmpbo.util import code_version

HERE = os.path.dirname(os.path.abspath(__file__))
TASKS = {"L50": dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2], lam=3.12, lift_d=50, target_err=0.3),
         "L20": dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2], lam=3.14, lift_d=20, target_err=0.3),
         "NAT": dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2, 3], lam=1.0, target_err=0.3)}
cell, method, seeds = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3:]]
for seed in seeds:
    t0 = time.time()
    if method.startswith("diag:"):
        from pmpbo.methods import baselines3 as B3
        from pmpbo.task import TaskConfig

        parts = method.split(":")
        eng = B3.make_residual(B3.MResidualV2, parts[1], TaskConfig(**{**TASKS[cell], "a_coords": tuple(TASKS[cell]["a_coords"])}),
                               MethodConfig(name=method, checkpoint_every=10), 100, seed, False, sims="matched" if len(parts) > 2 else "upfront")
        L = eng.run()
    else:
        p = run_one(dict(**TASKS[cell], method=method, seed=seed, budget=100, checkpoint_every=10, out=os.path.join(HERE, "logs"), threads=1, overwrite=True))
        L = json.load(open(p))
    s = L["noise_scale_s"]
    cps = L["checkpoints"]
    rec = dict(cell=cell, method=method, seed=seed, curve=[round(c["regret"] / s, 2) for c in cps],
               auc=round(sum(min(c["regret"] / s, 10) for c in cps) / len(cps), 3),
               gh_a_final=[round(cps[-1].get("regret_gh", float("nan")) / s, 2), round(cps[-1].get("regret_a", float("nan")) / s, 2)],
               counts=L["counts"], wall=round(time.time() - t0), timing={k: round(v) for k, v in L["timing"].items()},
               maxrss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), fit_status=L["fit_status"],
               weights=cps[-1]["hyper"]["pref"].get("proxy_weights"), proxy_var=cps[-1]["hyper"]["pref"].get("proxy_var"),
               os=round(cps[-1]["hyper"]["pref"]["outputscale"], 2), ls=[round(v, 2) for v in cps[-1]["hyper"]["pref"]["lengthscale"]][:6], code=code_version())
    open(os.path.join(HERE, "results.jsonl"), "a").write(json.dumps(rec) + "\n")
    print(json.dumps(rec), flush=True)
