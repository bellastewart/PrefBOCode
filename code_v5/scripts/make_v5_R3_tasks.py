#!/usr/bin/env python
"""Held-out task files for the variant frozen after round 3 (ours_v3_knownS; notes/26 section 9). Same frozen 23 cells
(results_v5/frozen_heldout.json), budget 100, checkpoints every 10, seeds 0-9. Nothing is screened or selected here."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_v5_tasks as M

PRIMARY = ["ours_v3_knownS", "pbo_v3_knownS", "sim_design_composite_v3_knownS"]
REFS = ["ours_v3", "pbo_v3", "sim_design_composite_v3", "ours_v2_beta1", "pbo_v2_beta1"]
SPARSE = ["ours_v3_sparse", "pbo_v3_sparse", "sim_design_composite_v3_sparse"]
fz = json.load(open(f"{M.RES}/frozen_heldout.json"))
held = fz["heldout_cells"]
skip = {c["key"] for c in held} | {c["key"] for c in fz["dev_cells"]}
S = M.SEEDS
recs = [
    M.write("K1_heldout_core.tasks", [(c, m, s, "v5_heldout_knownS") for c in held for s in S for m in PRIMARY + REFS]),
    M.write("K2_heldout_bope.tasks", [(c, m, s, "v5_heldout_knownS") for c in held for s in S for m in M.SLOW]),
    # known-S applies only where a is a function of a stated coordinate set: the bump tasks (the 3 held-back-output breadth tasks are left out)
    M.write("K3_breadth_noregression.tasks", [(t, m, s, "v5_breadth_knownS") for t in fz["breadth_tasks"] if t["a"] == "bump" and t["key"] not in skip for s in S for m in PRIMARY]),
    M.write("K4_optional_sparse.tasks", [(c, m, s, "v5_heldout_knownS") for c in held for s in S for m in SPARSE]),
    # closest published approach; NOT in code_v5 — run from the reviewed baselines copy (its own CODE_DIR, its own hash)
    M.write("K5_residual_CODE_baselines.tasks", [(c, m, s, "v5_heldout_knownS_baselines") for c in held for s in S for m in ["residual_two_phase_lin", "residual_two_phase_trueg"]]),
]
recs.append(dict(total_runs=sum(r["runs"] for r in recs)))
json.dump(recs, open(f"{M.RES}/tasks/estimates_knownS.json", "w"), indent=1)
print("total", recs[-1]["total_runs"])
