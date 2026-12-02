#!/usr/bin/env python
"""Development runs for round 2 (DEVELOPMENT task only: RE37, bump a on coordinates 0-3, lambda = 1; budget 100).
Every invocation must have a BEFORE entry in ../DEV_LEDGER.md. Results are appended to dev2/results.jsonl.

    run_dev.py METHOD seed [seed ...]                    registered method, full run through pmpbo.run (log in dev2/logs)
    run_dev.py wlinprior:KIND seed ...                   WeightedResidualEngine with weight-prior centre KIND (standardised | equal_raw)
    run_dev.py pickrefine:RULE[:N_PICK] seed ...         PickRefine with pick rule RULE (mv | opt), stage 1 read from the
                                                         reviewer's saved stage-1 states (same code, same seeds; x2_stage1_s*.pt)
"""
import json, os, sys, time, warnings

warnings.filterwarnings("ignore")
SNAP = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines2"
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
REV = "/global/u2/i/istewart/prefBO/code/review_checks_baselines"
DEV = dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2, 3], lam=1.0, target_err=0.3)
method, seeds = sys.argv[1], [int(v) for v in sys.argv[2:]]
for seed in seeds:
    t0 = time.time()
    if method.startswith("pickrefine:"):
        from pmpbo.methods.baselines2 import PickRefine
        from pmpbo.task import TaskConfig

        st = torch.load(os.path.join(REV, f"x2_stage1_s{seed}.pt"))
        L = PickRefine(TaskConfig(**{**DEV, "a_coords": tuple(DEV["a_coords"])}), MethodConfig(name="mobo_pick_refine", checkpoint_every=10), 100, seed,
                       pick_rule=method.split(":")[1], n_pick=int((method.split(":") + ["30"])[2]), stage1=(st["Xs"], st["Ys"])).run()
    elif method.startswith("wlinprior:"):
        from dataclasses import replace
        from pmpbo.methods.baselines2 import WeightedResidualEngine
        from pmpbo.task import TaskConfig

        eng = WeightedResidualEngine("wlin", TaskConfig(**{**DEV, "a_coords": tuple(DEV["a_coords"])}),
                                     replace(MethodConfig(name="residual_two_phase_wlin", checkpoint_every=10), beta=1.0, select="mv", schedule="two_phase"), 100, seed)
        eng.w_prior_kind = method.split(":")[1]
        L = eng.run()
    else:
        p = run_one(dict(**DEV, method=method, seed=seed, budget=100, checkpoint_every=10, out=os.path.join(HERE, "logs"), threads=1, overwrite=True))
        L = json.load(open(p))
    s = L["noise_scale_s"]
    curve = [round(c["regret"] / s, 3) for c in L["checkpoints"]]
    bs = {k: v for k, v in L.get("baseline_settings", {}).items() if k not in ("candidates", "candidate_regret", "stage1_timing", "c_prior")}
    rec = dict(method=method, seed=seed, curve=curve, auc=round(sum(min(v, 10) for v in curve) / len(curve), 3), counts=L["counts"],
               sims_before_first_comparison=next((i for i, a in enumerate(L["schedule"]) if a in "OD"), None) if L["schedule"][:1] == "S" else None,
               wall=round(time.time() - t0), fit_status=L["fit_status"], settings=bs, code=code_version(),
               floor=[round(c["candidate_floor"] / s, 2) for c in L["checkpoints"] if "candidate_floor" in c][-1:],
               dqueries=[(q["x1"], q["x2"], q["label"]) for q in L["queries"] if q["type"] == "D"] if method.startswith("pickrefine") or method == "mobo_pick_refine" else None)
    with open(os.path.join(HERE, "results.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k not in ("dqueries", "fit_status")}), flush=True)
