#!/usr/bin/env python
"""Freeze the held-out cell list from the method-free screening rows (rule: notes/26 section 0.4). Selects nothing itself
beyond applying the written rule: v5_include per cell; a problem enters the dimension tests iff >= 3 cells incl. d = 50."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from pmpbo.task import TaskConfig

RES = "/global/u2/i/istewart/prefBO/results_v5"
rows = json.load(open(f"{RES}/screening/rows_heldout.json"))
keep = ("problem", "g", "a", "a_coords", "lift_d", "d", "m", "lam", "s", "cost_s", "cost_min_s", "corner_s", "corner_exact", "centre_s", "sdU_s", "uopt_check_s", "key", "short", "u_opt")
cells, excluded = [], []
for r in rows:
    c = {k: r.get(k) for k in keep}
    (cells if r.get("v5_include") else excluded).append({**c, "checks": r.get("v5_checks"), "why": r.get("why"), "error": r.get("error")})
by = {}
for c in cells:
    by.setdefault(c["problem"], []).append(c["d"])
dim_problems = sorted(p for p, ds in by.items() if len(ds) >= 3 and 50 in ds)


def cell(problem, g, lam, lift_d, d, m):
    cfg = TaskConfig(problem=problem, g=g, a="bump", a_coords=(0, 1, 2), lam=lam, lift_d=lift_d)
    return dict(problem=problem, g=g, a="bump", a_coords=[0, 1, 2], lam=lam, lift_d=lift_d, d=d, m=m, key=cfg.key(), short=cfg.short())


dev = [cell("RE37", "chebyshev", 3.93, None, 4, 2), cell("RE37", "chebyshev", 3.45, 10, 10, 2), cell("RE37", "chebyshev", 3.14, 20, 20, 2), cell("RE37", "chebyshev", 3.12, 50, 50, 2)]
breadth = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"]
out = dict(frozen_at=time.strftime("%Y-%m-%dT%H:%M:%S"), rule="notes/26 section 0.4", heldout_cells=cells, excluded_cells=excluded,
           dimension_test_problems=dim_problems, centre_below_3s=[c["short"] for c in cells if c["centre_s"] < 3], dev_cells=dev, breadth_tasks=breadth)
json.dump(out, open(f"{RES}/frozen_heldout.json", "w"), indent=1)
print(len(cells), "included,", len(excluded), "excluded; dimension-test problems:", dim_problems)
for c in cells + excluded:
    print(c["problem"], c["g"], "d=%s" % c["d"], "lam", c["lam"], "cost %.1f corner %.1f centre %.1f sdU %.1f" % (c["cost_s"], c["corner_s"], c["centre_s"], c["sdU_s"]) if c.get("cost_s") is not None else c.get("why") or c.get("error"), "INCLUDED" if c in cells else "excluded")
