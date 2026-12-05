"""Compact per-task table + per-task sign of each comparison (PREREG §5 refutation). Uses analyze_hidim.load.
usage: python summary_hidim.py TASK [TASK ...]"""
import sys, numpy as np
from analyze_hidim import load, wtest, SEEDS
A = ["ours_v3_knownS", "bope_then_refine_knownS", "pbo_v3_knownS", "ours_v3", "bope_then_refine", "pbo_v3"]
C = [("pbo_v3_knownS", "ours_v3_knownS"), ("pbo_v3_knownS", "bope_then_refine_knownS"), ("pbo_v3", "ours_v3"), ("pbo_v3", "bope_then_refine")]
tasks = sys.argv[1:]
print("| task | Joint+S | Staged+S | PBO+S | Joint | Staged | PBO | p J+S<PBO+S | p S+S<PBO+S | p J<PBO | p S<PBO |")
print("|---|" + "---|" * 10)
signs = {c: [] for c in C}
for t in tasks:
    d = load(t); row = [t]
    for a in A:
        v = [d[(a, s)]["r"] for s in SEEDS if (a, s) in d]
        row.append(f"{np.mean(v):.2f}" if len(v) == 10 else f"({len(v)})")
    for o, m in C:
        D = [d[(o, s)]["r"] - d[(m, s)]["r"] for s in SEEDS if (o, s) in d and (m, s) in d]
        if len(D) == 10:
            row.append(f"{wtest(D):.3f}"); signs[(o, m)].append(np.mean(D) > 0)
        else:
            row.append("–")
    print("| " + " | ".join(row) + " |")
for c, v in signs.items():
    print(f"{c[0]} - {c[1]}: MOCHI better in {sum(v)}/{len(v)} tasks")
