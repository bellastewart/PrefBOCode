"""Candidate-set asymmetry: ours' candidate set contains its simulated designs (2(d+1) Sobol points + adaptive ones), pbo_v2's does not
(mean n_cand at d=50: 452 vs 376). Give pbo_v2 the same number of extra Sobol candidates (n_cand 256 -> 358 at d = 50) on the E5 cell
d_a=1, lifted d=50 and compare regret@60 with the node logs (same seeds; prefix of the budget-150 run).  usage: k1_ncand.py nproc"""
import os, sys, json
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["MKL_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy"))
import multiprocessing as mp
def work(job):
    ncand, seed = job
    import warnings; warnings.filterwarnings("ignore")
    import torch; torch.set_num_threads(1)
    from pmpbo.methods.v2 import run_v2
    from pmpbo.methods import MethodConfig
    from pmpbo.task import TaskConfig
    out = os.path.join(HERE, "ncand"); os.makedirs(out, exist_ok=True); p = os.path.join(out, f"pbo_v2_beta1__ncand{ncand}__s{seed}.json")
    if not os.path.exists(p):
        L = run_v2("pbo_v2", TaskConfig(problem="RE37", a="bump", a_coords=(1,), lam=2.0, lift_d=50), MethodConfig(name="pbo_v2_beta1", checkpoint_every=10, n_cand=ncand), 60, seed, schedule="adaptive", beta=1.0)
        json.dump(L, open(p, "w"))
    return p
if __name__ == "__main__":
    jobs = [(256, 0)] + [(358, s) for s in range(10)]
    with mp.get_context("spawn").Pool(int(sys.argv[1]), maxtasksperchild=1) as pool:
        for p in pool.imap_unordered(work, jobs): print(p, flush=True)
