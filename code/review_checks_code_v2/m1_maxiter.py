"""Does the L-BFGS-B iteration limit (maxiter=60; hit in 1-5 % of optimiser starts at d>=20 in E5) change results?
Rerun E5 cells with maxiter=200 and compare with the node logs (same seeds).  usage: m1_maxiter.py nproc"""
import os, sys, json, time
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["MKL_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy"))
import multiprocessing as mp
def work(job):
    kind, seed = job
    import warnings; warnings.filterwarnings("ignore")
    import torch; torch.set_num_threads(1)
    from pmpbo import laplace as LP
    LP.PairModel.fit.__defaults__ = (1, 200)
    from pmpbo.methods.v2 import run_v2
    from pmpbo.methods import MethodConfig
    from pmpbo.task import TaskConfig
    out = os.path.join(HERE, "maxiter200"); os.makedirs(out, exist_ok=True); p = os.path.join(out, f"{kind}_beta1__L20__s{seed}.json")
    if not os.path.exists(p):
        t = time.time()
        L = run_v2(kind, TaskConfig(problem="RE37", a="bump", a_coords=(0, 1), lam=2.0, lift_d=20), MethodConfig(name=f"{kind}_beta1", checkpoint_every=10), 150, seed, schedule="adaptive", beta=1.0)
        L["wall"] = time.time() - t; json.dump(L, open(p, "w"))
    return p
if __name__ == "__main__":
    jobs = [(k, s) for s in range(4) for k in ("ours_v2", "pbo_v2")]
    with mp.get_context("spawn").Pool(int(sys.argv[1]), maxtasksperchild=1) as pool:
        for p in pool.imap_unordered(work, jobs): print(p, flush=True)
