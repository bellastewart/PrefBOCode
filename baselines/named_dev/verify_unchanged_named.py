#!/usr/bin/env python
"""Existing methods reproduce their logged runs from the v5_named copy, query by query and checkpoint by checkpoint.
Each run is re-made with the CLI arguments stored in the logged file (output to a scratch directory) and compared.
    python verify_unchanged_named.py SCRATCH_DIR"""
import json, os, subprocess, sys

CODE = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_named"
R = "/pscratch/sd/i/istewart/prefbo_runs"
LOGS = [f"{R}/v5_R3_dev/RE37_chebyshev_bump_lam3.93_dnat_fa5087__ours_v3_knownS__b100__s0.json",
        f"{R}/v5_R3_dev/RE37_chebyshev_bump_lam3.93_dnat_fa5087__pbo_v3_knownS__b100__s0.json",
        f"{R}/suite_breadth/RE37_chebyshev_bump_lam3.93_dnat_fa5087__ours_v2_beta1__b100__s0.json"]
env = dict(os.environ, BOCODE_CACHE_DIR="/pscratch/sd/i/istewart/envs/prefbo/bocode_cache", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
ok = True
for path in LOGS:
    old = json.load(open(path)); c = old["cli"]
    out = os.path.join(sys.argv[1], c["method"])
    args = ["--problem", c["problem"], "--g", c["g"], "--a", c["a"], "--a-coords", *map(str, c["a_coords"]), "--lam", str(c["lam"]),
            "--target-err", str(c["target_err"]), "--method", c["method"], "--seed", str(c["seed"]), "--budget", str(c["budget"]),
            "--checkpoint-every", str(c["checkpoint_every"]), "--sim-every", str(c["sim_every"]), "--out", out, "--threads", "1", "--overwrite"]
    if c.get("lift_d") is not None:
        args += ["--lift-d", str(c["lift_d"])]
    subprocess.run([sys.executable, "-W", "ignore", "-m", "pmpbo.run", *args], cwd=CODE, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    new = json.load(open(os.path.join(out, os.path.basename(path))))
    same = new["queries"] == old["queries"] and [(x["x_rec"], x["regret"]) for x in new["checkpoints"]] == [(x["x_rec"], x["regret"]) for x in old["checkpoints"]]
    ok &= same
    print(f"{c['method']} ({os.path.basename(os.path.dirname(path))}, seed {c['seed']}): {len(new['queries'])} queries, {len(new['checkpoints'])} checkpoints identical: {same}; "
          f"code {old['code_version']} -> {new['code_version']}", flush=True)
print("ALL IDENTICAL" if ok else "DIFFERENCE FOUND")
