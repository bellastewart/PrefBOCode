#!/usr/bin/env python
"""Screening table + frozen breadth task list from screening/rows_*.json (written by screen.py). No method output is read.

    python freeze.py            # writes screening/screening_table.{md,csv} and frozen_breadth.json (refuses to overwrite it)
"""
import csv, glob, json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
PATTERN = sys.argv[1] if len(sys.argv) > 1 else "rows_w*.json"
rows = []
for f in sorted(glob.glob(os.path.join(HERE, "screening", PATTERN))):
    rows += json.load(open(f))
# de-duplicate: with ONE measured outcome the three trade-offs are the same function up to an affine map
# (chebyshev = -1.05 (1 - y), target_then_min = priority = y), so only chebyshev is kept for m = 1.
for r in rows:
    if r.get("m") == 1 and r.get("g") != "chebyshev" and "error" not in r:
        r["pass"] = False
        r["fails"] = ["duplicate: m = 1, all three g are affine in the single outcome (chebyshev kept)"]
cols = ["problem", "g", "a", "a_coords", "lift_d", "d", "m", "d_a", "lam", "matched", "s", "sdU_s", "err_random", "cost_s", "cost_min_s", "cost_max_s", "corner_s",
        "corner_exact", "boundary_share", "n_boundary", "eval_ms_single", "eval_ms_batch4096", "uopt_check_s", "u_opt", "c_a", "std_g", "pass", "fails", "why", "error", "key", "short"]
with open(os.path.join(HERE, "screening", "screening_table.csv" if PATTERN == "rows_w*.json" else "screening_table_" + PATTERN.replace("*", "").replace(".json", "") + ".csv"), "w", newline="") as f:
    w = csv.DictWriter(f, cols, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({k: ("; ".join(v) if isinstance(v, list) and k == "fails" else v) for k, v in r.items()})


def fmt(v, n=1):
    return "–" if v is None else f"{v:.{n}f}"


md = ["| problem | g | a | d | m | λ | s | sd(U)/s | cost of ignoring a / s: cached maximiser [min, max over near-maximisers] | best corner / s | optimum coords on boundary | eval ms (1 pt / 4096 batch) | pass | fails on |",
      "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
per = defaultdict(lambda: [0, 0])
for r in rows:
    a = r.get("a", "")
    if a == "bump":
        a = f"bump{r['a_coords']}"
    lift = f" (lifted)" if r.get("lift_d") else ""
    if "error" in r:
        md.append(f"| {r['problem']} | {r.get('g', '')} | {a} | | | | | | | | | | no | error: {r['error'][:80]} |")
        continue
    if r.get("lam") is None:
        md.append(f"| {r['problem']} | {r['g']} | {a} | {r['d']}{lift} | {r['m']} | none | {r['s']:.4g} | | | | | {r['eval_ms_single']:.2f} / {r['eval_ms_batch4096']:.0f} | no | no λ in [0.05, 20] gives the target cost: {r['why']} |")
        if r.get("matched") is False and not r.get("lift_d"):
            per[r["problem"]][1] += 1
        continue
    md.append(f"| {r['problem']} | {r['g']} | {a} | {r['d']}{lift} | {r['m']} | {r['lam']:g}{'' if r.get('matched') else ' (fixed)'} | {r['s']:.4g} | {fmt(r['sdU_s'])} | {fmt(r['cost_s'])} [{fmt(r['cost_min_s'])}, {fmt(r['cost_max_s'])}] | "
              f"{fmt(r['corner_s'])}{'' if r['corner_exact'] else ' (≤)'} | {r['n_boundary']}/{r['d']} | {r['eval_ms_single']:.2f} / {r['eval_ms_batch4096']:.0f} | {'yes' if r['pass'] else 'no'} | {'; '.join(r.get('fails', []))} |")
    if r.get("matched") and not r.get("lift_d"):
        per[r["problem"]][0 if r["pass"] else 1] += 1
md += ["", "Tasks passing per problem (matched-λ candidates, native d): " + ", ".join(f"{p} {v[0]}/{v[0] + v[1]}" for p, v in sorted(per.items()))]
name = "screening_table.md" if PATTERN == "rows_w*.json" else "screening_table_" + PATTERN.replace("*", "").replace(".json", "") + ".md"
open(os.path.join(HERE, "screening", name), "w").write("\n".join(md) + "\n")
print("\n".join(md))

if PATTERN == "rows_w*.json":
    out = os.path.join(HERE, "frozen_breadth.json")
    tasks = [{k: r[k] for k in ("problem", "g", "a", "a_coords", "lift_d", "d", "m", "d_a", "lam", "s", "cost_s", "cost_min_s", "cost_max_s", "corner_s", "sdU_s", "key", "short", "u_opt")}
             for r in rows if r.get("pass") and r.get("matched") and not r.get("lift_d")]
    if os.path.exists(out):
        print(f"\n{out} exists: NOT overwritten (frozen). {len(json.load(open(out))['tasks'])} tasks in it; {len(tasks)} would be selected now.")
    else:
        import datetime
        json.dump({"frozen_at": datetime.datetime.now().isoformat(timespec="seconds"), "rule": "matched cost 10 s ± 20 %, min near-maximiser cost >= 3 s, best corner >= 3 s, 2 <= sd(U)/s <= 30, cached optimum not beaten, m = 1 duplicates removed",
                   "tasks": tasks}, open(out, "w"), indent=1)
        print(f"\nfrozen {len(tasks)} tasks -> {out}")
