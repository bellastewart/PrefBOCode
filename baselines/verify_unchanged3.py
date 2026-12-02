#!/usr/bin/env python
"""Round-3 copy (v5_R3 + ported baselines): existing methods still reproduce logged queries.
METHOD[:CELL] on RE37, seed 0, budget 100, run from the round-3 copy and compared with the development log of v5_R3 (`v5_R3_dev`),
query by query and checkpoint by checkpoint (runs go to a scratch directory). CELL = L20 (lifted d = 20, default) | NAT (native).
    python verify_unchanged3.py SCRATCH_DIR [METHOD[:CELL] ...]"""
import glob, json, os, subprocess, sys

C3 = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines3"
LOGS = "/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev"
env = dict(os.environ, BOCODE_CACHE_DIR="/pscratch/sd/i/istewart/envs/prefbo/bocode_cache", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
ok = True
for spec in sys.argv[2:] or ["pbo_v3_knownS"]:
    m, cell = (spec.split(":") + ["L20"])[:2]  # cell: L20 (lifted d = 20, lambda 3.14) | NAT (native d = 4, lambda 3.93)
    out = os.path.join(sys.argv[1], m + "_" + cell)
    where = ["--lam", "3.14", "--lift-d", "20"] if cell == "L20" else ["--lam", "3.93"]
    subprocess.run([sys.executable, "-W", "ignore", "-m", "pmpbo.run", "--problem", "RE37", "--g", "chebyshev", "--a", "bump", "--a-coords", "0", "1", "2", *where,
                    "--target-err", "0.3", "--method", m, "--seed", "0", "--budget", "100", "--checkpoint-every", "10", "--out", out, "--threads", "1",
                    "--overwrite"], cwd=C3, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    new = json.load(open(glob.glob(os.path.join(out, "*.json"))[0]))
    old = json.load(open(os.path.join(LOGS, os.path.basename(glob.glob(os.path.join(out, "*.json"))[0]))))
    same = new["queries"] == old["queries"] and [(c["x_rec"], c["regret"]) for c in new["checkpoints"]] == [(c["x_rec"], c["regret"]) for c in old["checkpoints"]]
    ok &= same
    print(f"{m}, RE37 {'lifted d = 20' if cell == 'L20' else 'native d = 4'}, seed 0: {len(new['queries'])} queries and {len(new['checkpoints'])} checkpoints identical to the v5_R3 log: {same}; "
          f"code {old['code_version']} -> {new['code_version']}", flush=True)
print("ALL IDENTICAL" if ok else "DIFFERENCE FOUND")
