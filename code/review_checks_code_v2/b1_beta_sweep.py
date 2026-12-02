"""beta sensitivity of ours_v2 vs pbo_v2 on tasks NOT used for development.
usage: b1_beta_sweep.py TAG  (TAG in re33 | re37l20)   -- 3 worker processes, 1 thread each"""
import os, sys, json, itertools, time
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["MKL_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "snapshot_copy"))
import multiprocessing as mp

CFG = {
    "re33": dict(task=dict(problem="RE33", a="bump", a_coords=(0, 1, 2, 3), lam=1.0), betas=[0.5, 0.75, 1.0, 1.5, 2.0], seeds=list(range(8)), budget=60),
    "re37l20": dict(task=dict(problem="RE37", a="bump", a_coords=(0, 1), lam=2.0, lift_d=20), betas=[0.5, 1.0, 2.0], seeds=list(range(4)), budget=60),
    "re33lam0": dict(task=dict(problem="RE33", a="bump", a_coords=(0, 1, 2, 3), lam=0.0), betas=[0.5, 1.0, 2.0], seeds=list(range(6)), budget=60),
}

def work(job):
    tag, kind, beta, seed = job
    import warnings; warnings.filterwarnings("ignore")
    import torch; torch.set_num_threads(1)
    from pmpbo.methods.v2 import run_v2
    from pmpbo.methods import MethodConfig
    from pmpbo.task import TaskConfig
    c = CFG[tag]
    out = os.path.join(HERE, "beta_sweep", tag); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f"{kind}__beta{beta:g}__s{seed}.json")
    if os.path.exists(p): return p
    t = time.time()
    L = run_v2(kind, TaskConfig(**c["task"]), MethodConfig(name=f"{kind}_beta{beta:g}"), c["budget"], seed, schedule="adaptive", beta=beta)
    L["wall"] = time.time() - t
    json.dump(L, open(p + ".tmp", "w")); os.replace(p + ".tmp", p)
    return p

if __name__ == "__main__":
    tag = sys.argv[1]; c = CFG[tag]
    jobs = [(tag, k, b, s) for s in c["seeds"] for b in c["betas"] for k in ("ours_v2", "pbo_v2")]
    with mp.get_context("spawn").Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 3, maxtasksperchild=4) as pool:
        for p in pool.imap_unordered(work, jobs): print(p, flush=True)
