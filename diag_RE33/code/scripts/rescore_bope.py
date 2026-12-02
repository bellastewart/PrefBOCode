#!/usr/bin/env python
"""Derive BOPE logs for tasks that differ from an existing BOPE run ONLY in the unmeasured part (lambda, a, a_coords).

BOPE asks outcome comparisons only, so its queries, labels and recommendations do not depend on a(x) (verified in
notes/12: identical queries at lambda = 0 and 1). The derived log is the source log with U_rec / regret / u_opt / refs
recomputed under the target task; it carries ``derived_from`` and must have the same problem, g, h (held_back),
padding / lift, noise rule and seed.

    python scripts/rescore_bope.py SRC_DIR OUT_DIR --lam 0 [--a bump --a-coords 0 1]
"""
import argparse
import glob
import json
import os
import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--lam", type=float, required=True)
    ap.add_argument("--a", default=None)
    ap.add_argument("--a-coords", type=int, nargs="*", default=None)
    a = ap.parse_args()
    import torch

    from pmpbo.scoring import Scorer
    from pmpbo.task import Task, TaskConfig

    Path(a.out).mkdir(parents=True, exist_ok=True)
    for f in sorted(glob.glob(f"{a.src}/*__bope__*.json")):
        L = json.load(open(f))
        if "derived_from" in L:
            continue
        src = TaskConfig(**L["task"])
        tgt = replace(src, lam=a.lam, **({"a": a.a} if a.a else {}), **({"a_coords": tuple(a.a_coords)} if a.a_coords is not None else {}))
        if tgt.key() == src.key():
            continue
        ts, tt = Task(src), Task(tgt)
        assert ts.s == tt.s and ts.m == tt.m and src.held_back == tgt.held_back, "source and target must share h, g and the human"
        sc = Scorer(tt)
        for c in L["checkpoints"]:
            x = torch.tensor(c["x_rec"], dtype=torch.double)
            c["U_rec"], c["regret"] = sc.utility(x), sc.regret(x)
            c.pop("diag", None)
        L["final"] = {k: L["checkpoints"][-1][k] for k in ("x_rec", "U_rec", "regret")}
        L.update(task=tgt.to_dict(), task_key=tgt.key(), u_opt=sc.u_opt, refs=sc.refs, c_a=tt.c_a, derived_from=os.path.abspath(f))
        L["cli"] = {**L["cli"], "lam": a.lam}
        out = Path(a.out) / f"{tgt.short()}__bope__b{L['budget']}__s{L['seed']}.json"
        json.dump(L, open(out, "w"))
        print("wrote", out)


if __name__ == "__main__":
    main()
