#!/usr/bin/env python
"""Round-2 copy: nothing that existed before changes. (1) pbo_v2_beta1, seed 0, breadth task 1, budget 100, rerun from the
round-2 copy and compared with the logged run of the reviewed snapshot (the run goes to a scratch directory).
(2) round-1 baseline names at budget 6 on the development task, run from the round-1 copy and from the round-2 copy in
separate processes; queries and checkpoints must be identical. (3) residual_two_phase_lin, development task, seed 0,
budget 100: the round-2 log (dev2/logs) against the round-1 smoke log (smoke/logs).
    python verify_unchanged2.py SCRATCH_DIR"""
import glob, json, os, subprocess, sys

C1 = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines"
C2 = "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_baselines2"
HERE = os.path.dirname(os.path.abspath(__file__))
scratch = sys.argv[1]
env = dict(os.environ, BOCODE_CACHE_DIR="/pscratch/sd/i/istewart/envs/prefbo/bocode_cache", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")


def run(code, out, args):
    subprocess.run([sys.executable, "-W", "ignore", "-m", "pmpbo.run"] + args + ["--out", out, "--threads", "1", "--overwrite"], cwd=code, env=env, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return json.load(open(sorted(glob.glob(os.path.join(out, "*.json")), key=os.path.getmtime)[-1]))


def same(a, b):
    return a["queries"] == b["queries"] and [(c["n_human"], c["x_rec"], c["regret"]) for c in a["checkpoints"]] == [(c["n_human"], c["x_rec"], c["regret"]) for c in b["checkpoints"]]


ok = True
t = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"][0]
new = run(C2, os.path.join(scratch, "v2_breadth"), ["--problem", t["problem"], "--g", t["g"], "--a", t["a"], "--a-coords", *map(str, t["a_coords"]), "--lam", str(t["lam"]),
                                                   "--method", "pbo_v2_beta1", "--seed", "0", "--budget", "100", "--checkpoint-every", "10"])
old = json.load(open(f"/pscratch/sd/i/istewart/prefbo_runs/suite_breadth/{t['short']}__pbo_v2_beta1__b100__s0.json"))
ok &= same(new, old)
print(f"(1) pbo_v2_beta1 seed 0, breadth task 1: identical to the logged run: {same(new, old)}; code {old['code_version']} -> {new['code_version']}", flush=True)
dev = ["--problem", "RE37", "--g", "chebyshev", "--a", "bump", "--a-coords", "0", "1", "2", "3", "--lam", "1", "--seed", "0", "--budget", "6", "--checkpoint-every", "3"]
for m in ("random_then_pick", "residual_two_phase_lin", "mobo_then_pick", "bope_then_pick"):
    a, b = run(C1, os.path.join(scratch, "c1_" + m), dev + ["--method", m]), run(C2, os.path.join(scratch, "c2_" + m), dev + ["--method", m])
    sb = a.get("baseline_settings") == b.get("baseline_settings")
    ok &= same(a, b) and sb
    print(f"(2) {m}, budget 6: round-1 copy vs round-2 copy identical: {same(a, b)}; baseline_settings identical: {sb}", flush=True)
a = json.load(open(glob.glob(os.path.join(HERE, "smoke/logs/*__residual_two_phase_lin__b100__s0.json"))[0]))
b = json.load(open(glob.glob(os.path.join(HERE, "dev2/logs/*__residual_two_phase_lin__b100__s0.json"))[0]))
ok &= same(a, b)
print(f"(3) residual_two_phase_lin, development task, budget 100: round-1 smoke log vs round-2 log identical: {same(a, b)}")
print("ALL IDENTICAL" if ok else "DIFFERENCE FOUND")
