#!/usr/bin/env python
"""Held-out task files for the embedding baselines (notes/58). Cells and seeds are copied from the pbo_v3_knownS lines of
results_v5/tasks/K1_heldout_core.tasks (23 cells x seeds 0-9); only --method and --out change. Oracle arms need the true
lift matrix, so they run on the 17 lifted cells only. Writes nothing else and launches nothing."""
import re
from pathlib import Path

K1 = Path("/global/u2/i/istewart/prefBO/results_v5/tasks/K1_heldout_core.tasks")
OUT = "/pscratch/sd/i/istewart/prefbo_runs/v7_embed_heldout"
here = Path(__file__).parent
base = [l.strip() for l in K1.read_text().splitlines() if "--method pbo_v3_knownS " in l]
assert len(base) == 230, len(base)
files = {
    "E1_oracle.tasks": ["pbo_v3_oracleA_knownS", "pbo_v3_oracleA"],
    "E2_learned_embedding.tasks": ["pbo_v3_embedG_knownS", "pbo_v3_embedG"],
}
for fn, methods in files.items():
    lines = []
    for m in methods:
        for l in base:
            if m.startswith("pbo_v3_oracleA") and "--lift-d" not in l:
                continue
            l2 = l.replace("--method pbo_v3_knownS ", f"--method {m} ")
            l2 = re.sub(r"--out \S+", f"--out {OUT}", l2)
            lines.append(l2)
    (here / fn).write_text("\n".join(lines) + "\n")
    print(fn, len(lines))
