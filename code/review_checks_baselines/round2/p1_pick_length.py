"""mobo_pick_refine: pick length 20 (registered) against 30 (the prototype's) with the registered challenger pick rule, on
development-task seeds the author did NOT use for the choice (5-9). Same stage 1 and engineer per seed."""
import sys, json, numpy as np
from common import *
from pmpbo.methods import baselines as B, baselines2 as B2
from pmpbo.problems import sobol
for seed in map(int, sys.argv[1:]):
    f = os.path.join(HERE, f"p1_stage1_s{seed}.pt")
    if os.path.exists(f): st = torch.load(f)
    else:
        r = B.ThenPick("mobo", False, "upfront", DEV, mcfg("stage1"), 100, seed); r.start(); r.add_sims(sobol(r.n0, r.D, seed), "sobol_init")
        while r.n["S"] < r.total: r._sim_round()
        st = {"Xs": r.Xs, "Ys": r.Ys}; torch.save(st, f)
    out = {"seed": seed}
    for n_pick in (20, 30):
        L = B2.PickRefine(DEV, mcfg("mobo_pick_refine"), 100, seed, n_pick=n_pick, pick_rule="opt", stage1=(st["Xs"], st["Ys"])).run()
        out[f"n{n_pick}"] = [round(c["regret"] / L["noise_scale_s"], 2) for c in L["checkpoints"]]
    print(json.dumps(out), flush=True); open(os.path.join(HERE, "p1_pick_length.jsonl"), "a").write(json.dumps(out) + "\n")
