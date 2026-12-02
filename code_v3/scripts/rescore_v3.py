#!/usr/bin/env python
"""Rescore constrained-task logs against the CURRENT cached feasible optimum (notes/16, section 4).

    python scripts/rescore_v3.py ../results_v3/eval ../results_v3/eval_rescored

Needed once: the pilot's CRE24 logs were scored against a feasible "optimum" that a recommendation then beat
(negative regret). The optimum search was fixed afterwards. A log whose ``u_opt`` differs from the cached one is copied
with every regret shifted by (u_opt_new - u_opt_old); the recommendations, the queries, the feasibility flags and the
penalty Delta the human actually used are untouched (so the human's rejection margin in those runs was
pen_margin + shift / s noise scales rather than pen_margin). Reference levels are taken from the current cache.
Logs whose optimum is unchanged are copied as they are. Every output log gets a ``rescored`` record.
"""
import glob
import json
import os
import sys
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
warnings.filterwarnings("ignore")


def main(src, dst):
    from pmpbo.scoring import Scorer
    from pmpbo.task import Task, TaskConfig

    os.makedirs(dst, exist_ok=True)
    scorers = {}
    for f in sorted(glob.glob(os.path.join(src, "*.json"))):
        L = json.load(open(f))
        k = L["task_key"]
        if k not in scorers:
            scorers[k] = Scorer(Task(TaskConfig(**L["task"])))
        sc = scorers[k]
        shift = sc.u_opt - L["u_opt"]
        L["rescored"] = {"u_opt_logged": L["u_opt"], "u_opt_now": sc.u_opt, "shift": shift, "shift_in_s": shift / L["noise_scale_s"],
                         "pen_delta_used_by_human": L["constraints"]["pen_delta"], "pen_delta_now": sc.task.pen_delta}
        if abs(shift) > 1e-12:
            for cp in L["checkpoints"]:
                cp["regret"] += shift
                if cp.get("regret_feas") is not None:
                    cp["regret_feas"] += shift
            last = L["checkpoints"][-1]
            L["final"].update(regret=last["regret"], regret_feas=last.get("regret_feas"))
            L["u_opt"], L["x_opt"], L["refs"] = sc.u_opt, sc.x_opt.tolist(), sc.refs
        json.dump(L, open(os.path.join(dst, os.path.basename(f)), "w"))
    for k, sc in scorers.items():
        print(f"{k[:60]}...: u_opt now {sc.u_opt:.6f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
