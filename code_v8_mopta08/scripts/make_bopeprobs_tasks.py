#!/usr/bin/env python
"""Task files for the BOPE / engineering block (notes/33 section 7). One `pmpbo.run` argument line per run.
    python scripts/make_bopeprobs_tasks.py OUTDIR
Per-run time estimates (node seconds, one thread) are written to OUTDIR/estimates_bopeprobs.json; how they were obtained
is in notes/33 section 7 (smoke runs at budget 6-8 + node times of the RE37 development runs; NOT measured at full budget)."""
import json, os, sys

R = "/pscratch/sd/i/istewart/prefbo_runs"
SEEDS = range(10)
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

REPL = "--a none --held-back none --lam 0 --target-err 0.001 --flip-prob 0.1"
A_CELLS = [  # problem, g, BOPE schedule (n_init_sim, sim_every), oracle budget (= BOPE's post-initial experiments)
    ("BOPE_VS", "bope_pwl_vs", 16, 3, 24), ("BOPE_VS", "bope_kuma_vs", 16, 3, 24),
    ("BOPE_CC", "bope_pwl_cc", 32, 2, 48), ("BOPE_CC", "bope_lin_cc", 32, 2, 48)]
B_CELLS = [("BOPE_VS", "bope_pwl_vs", 5.63), ("BOPE_VS", "bope_kuma_vs", 4.63), ("BOPE_CC", "bope_pwl_cc", 2.97), ("BOPE_CC", "bope_lin_cc", 4.02)]
C_CELLS = [  # problem, g, a_coords, lambda, role
    ("TRUSS25g", "chebyshev", (0, 1, 2), 0.496, "primary"), ("TRUSS25", "chebyshev", (0, 1, 5), 0.891, "primary"),
    ("TRUSS72g", "chebyshev", (0, 1, 2), 0.323, "primary"), ("TRUSS72", "chebyshev", (0, 4, 12), 0.747, "primary"),
    ("TRUSS120", "chebyshev", (0, 1, 2), 3.58, "primary"), ("TRUSS72", "target_then_min", (0, 4, 12), 0.498, "secondary"),
    ("TRUSS120", "target_then_min", (0, 1, 2), 0.498, "secondary")]
A_ARMS = ["ours_v3", "ours_v2_beta1", "pbo_v3", "pbo_v2_beta1", "pbo_eubo"]
B_ARMS = ["ours_v3", "ours_v2_beta1", "pbo_v3", "pbo_v2_beta1", "sim_design_composite_v3", "pbo_eubo", "oracle",
          "ours_v3_knownS", "pbo_v3_knownS", "sim_design_composite_v3_knownS"]
C_ARMS = ["ours_v3_knownS", "pbo_v3_knownS", "sim_design_composite_v3_knownS", "ours_v3", "pbo_v3", "sim_design_composite_v3",
          "ours_v2_beta1", "pbo_v2_beta1"]

# node seconds per run (estimates; see notes/33 7.2). Keys: (method family, cell size class)
T = {"ours": {"s": 110, "T8": 150, "T16": 260, "T25": 180, "T72": 900, "T120": 1800},
     "pbo_knownS": {"s": 40, "T8": 40, "T16": 50, "T25": 55, "T72": 80, "T120": 120},
     "pbo": {"s": 20, "T8": 25, "T16": 30, "T25": 30, "T72": 35, "T120": 50},
     "v2": {"s": 45, "T8": 60, "T16": 80, "T25": 80, "T72": 250, "T120": 500},
     "pbo_eubo": {"s": 70}, "oracle": {"s": 50}, "restricted": {"s": 120},
     "bope": {"s": 600, "T8": 600, "T16": 900, "T25": 1000, "T72": 2500, "T120": 4500}}


def fam(m):
    if m in ("ours_v3", "ours_v3_knownS", "sim_design_composite_v3", "sim_design_composite_v3_knownS"):
        return "ours"
    if m == "pbo_v3_knownS":
        return "pbo_knownS"
    if m in ("pbo_v3",):
        return "pbo"
    if m in ("ours_v2_beta1",):
        return "v2"
    if m == "pbo_v2_beta1":
        return "pbo"
    return {"pbo_eubo": "pbo_eubo", "oracle": "oracle", "pbo_restricted_ts": "restricted", "bope": "bope"}[m]


def cls(p):
    return {"TRUSS25g": "T8", "TRUSS72g": "T16", "TRUSS25": "T25", "TRUSS72": "T72", "TRUSS120": "T120"}.get(p, "s")


files, est = {}, {}


def add(fname, line, p, m):
    files.setdefault(fname, []).append(line)
    est.setdefault(fname, []).append(T[fam(m)].get(cls(p), T[fam(m)]["s"]))


for p, g, n0, se, ob in A_CELLS:
    base = f"--problem {p} --g {g} {REPL} --n-init-sim {n0} --sim-every {se}"
    for s in SEEDS:
        for m in A_ARMS:
            add("Q1_repl_core.tasks", f"{base} --method {m} --seed {s} --budget 75 --checkpoint-every 5 --out {R}/v5_bopeprobs_A", p, m)
        add("Q1_repl_core.tasks", f"{base} --method oracle --seed {s} --budget {ob} --checkpoint-every {ob // 3} --out {R}/v5_bopeprobs_A", p, "oracle")
        add("Q2_repl_bope.tasks", f"{base} --method bope --seed {s} --budget 75 --checkpoint-every 5 --out {R}/v5_bopeprobs_A", p, "bope")
        add("Q3_repl_restricted_CODE_bopepbo.tasks", f"{base} --method pbo_restricted_ts --seed {s} --budget 75 --checkpoint-every 5 --out {R}/v5_bopeprobs_A", p, "pbo_restricted_ts")

for p, g, lam in B_CELLS:
    base = f"--problem {p} --g {g} --a bump --a-coords 0 1 2 --held-back none --lam {lam} --target-err 0.3"
    for s in SEEDS:
        for m in B_ARMS:
            add("Q4_unmeasured_core.tasks", f"{base} --method {m} --seed {s} --budget 100 --checkpoint-every 10 --out {R}/v5_bopeprobs_B", p, m)
        add("Q5_unmeasured_bope.tasks", f"{base} --method bope --seed {s} --budget 100 --checkpoint-every 10 --out {R}/v5_bopeprobs_B", p, "bope")
        add("Q6_unmeasured_restricted_CODE_bopepbo.tasks", f"{base} --method pbo_restricted_ts --seed {s} --budget 100 --checkpoint-every 10 --out {R}/v5_bopeprobs_B", p, "pbo_restricted_ts")

for p, g, S, lam, role in C_CELLS:
    base = f"--problem {p} --g {g} --a bump --a-coords {' '.join(map(str, S))} --held-back none --lam {lam} --target-err 0.3"
    big = p == "TRUSS120"
    for s in SEEDS:
        for m in C_ARMS:
            add("Q8_truss120_core.tasks" if big else "Q7_truss_core.tasks", f"{base} --method {m} --seed {s} --budget 100 --checkpoint-every 10 --out {R}/v5_bopeprobs_C", p, m)
        add("Q9_truss_bope.tasks", f"{base} --method bope --seed {s} --budget 100 --checkpoint-every 10 --out {R}/v5_bopeprobs_C", p, "bope")

NPAR = {"Q2_repl_bope.tasks": 126, "Q5_unmeasured_bope.tasks": 126, "Q8_truss120_core.tasks": 96, "Q9_truss_bope.tasks": 64}
summary = {}
for f, lines in files.items():
    assert len(set(lines)) == len(lines)
    with open(os.path.join(OUT, f), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    e = est[f]
    npar = NPAR.get(f, 126)
    core_h = sum(e) / 3600
    wall = max(1.5 * sum(e) / npar, 1.5 * max(e)) / 60  # 1.5x margin; never below the longest run
    summary[f] = {"runs": len(lines), "core_h_est": round(core_h, 1), "NPAR": npar, "node_wall_min_est": round(wall), "longest_run_s_est": max(e)}
    print(f, summary[f])
json.dump({"per_file": summary, "per_run_seconds": T, "note": "estimates, see notes/33 7.2"}, open(os.path.join(OUT, "estimates_bopeprobs.json"), "w"), indent=1)
