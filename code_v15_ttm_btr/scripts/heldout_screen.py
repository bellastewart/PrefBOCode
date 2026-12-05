#!/usr/bin/env python
"""Method-free screening of the HELD-OUT cells (rule: notes/26 section 0.4, written before this was run).
For each problem: g = first of (chebyshev, target_then_min, priority) with a frozen native bump[0,1,2] breadth task;
cells d in {native, 10, 20, 50}; lambda matched per cell to a cost of 10 s (native: the frozen breadth lambda).
Included iff cost >= 3 s, best corner >= 3 s, 2 <= sd(U)/s <= 30, cached optimum not beaten. Centre regret is a reference.
    python scripts/heldout_screen.py OUT.json [PROBLEM ...]
"""
import json, os, sys, time
import screen_v5 as S

FZ = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"]
PROBLEMS = sys.argv[2:] or ["RE33", "RE41", "RE34", "RE35", "RE42", "RE61"]
rows = []
for p in PROBLEMS:
    base = next(t for g in S.GS for t in FZ if t["problem"] == p and t["g"] == g and t["a"] == "bump" and t["a_coords"] == [0, 1, 2])
    for ld in (None, 10, 20, 50):
        if ld is not None and ld <= base["d"]:
            continue
        t0 = time.time()
        try:
            r = S.screen_one(p, base["g"], "bump", (0, 1, 2), ld, lam_fixed=(base["lam"] if ld is None else None), n=2**13)
        except Exception as e:  # noqa: BLE001
            r = dict(problem=p, g=base["g"], a="bump", a_coords=[0, 1, 2], lift_d=ld, error=f"{type(e).__name__}: {e}"[:300])
        r["screen_wall_s"] = time.time() - t0
        if r.get("lam") is not None and "error" not in r:
            r["v5_checks"] = {"cost >= 3 s": r["cost_s"] >= 3, "corner >= 3 s": r["corner_s"] >= 3, "2 <= sdU/s <= 30": 2 <= r["sdU_s"] <= 30,
                              "optimum not beaten": r["uopt_check_s"] <= 0.01}
            r["v5_include"] = all(r["v5_checks"].values())
        else:
            r["v5_include"] = False
        rows.append(r)
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k in
                          ("problem", "g", "lift_d", "d", "m", "lam", "cost_s", "cost_min_s", "corner_s", "corner_exact", "centre_s", "sdU_s", "uopt_check_s", "v5_include", "why", "error", "screen_wall_s")}), flush=True)
        json.dump(rows, open(sys.argv[1], "w"), indent=1)
