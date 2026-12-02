"""Existing methods unchanged in the round-2 copy: rerun logged DEVELOPMENT-task runs (v2_E1_confirm, produced by the reviewed
snapshot at budget 60, checkpoints every 5) from the copy and compare every query and checkpoint."""
import json, sys
from common import *
from pmpbo.run import run_one
LOG = "/pscratch/sd/i/istewart/prefbo_runs/v2_E1_confirm/RE37_chebyshev_bump_lam1_dnat_c26987__%s__b60__s%d.json"
for spec in sys.argv[1:]:
    m, seed = spec.split(":"); seed = int(seed)
    p = run_one(dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2, 3], lam=1.0, target_err=0.3, method=m, seed=seed, budget=60, checkpoint_every=5,
                     out=os.path.join(HERE, "v1_out"), threads=1, overwrite=True))
    new, old = json.load(open(p)), json.load(open(LOG % (m, seed)))
    print(m, seed, "queries identical:", new["queries"] == old["queries"], "| checkpoints (x_rec, regret) identical:",
          [(c["x_rec"], c["regret"]) for c in new["checkpoints"]] == [(c["x_rec"], c["regret"]) for c in old["checkpoints"]], "| code", old["code_version"], "->", new["code_version"], flush=True)
