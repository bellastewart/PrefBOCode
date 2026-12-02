"""Asymmetry check: ours' a-priori latent variance for a design duel is s2*(1+rho) (median 8), pbo_v2's is s2 (median 4).
Give pbo_v2 the amplitude prior median 8 (S2_PRIOR loc = log 8) and compare with the stock pbo_v2_beta1 (same seeds, RE33 bump lam=1)."""
import os, sys, json, math
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy"))
import multiprocessing as mp
def work(seed):
    import warnings; warnings.filterwarnings("ignore")
    import torch; torch.set_num_threads(1)
    from pmpbo import laplace as LP
    LP.S2_PRIOR = (math.log(8.0), 1.5)
    from pmpbo.methods.v2 import run_v2
    from pmpbo.methods import MethodConfig
    from pmpbo.task import TaskConfig
    out = os.path.join(HERE, "pbo_amp8"); os.makedirs(out, exist_ok=True); p = os.path.join(out, f"pbo_v2_beta1_amp8__s{seed}.json")
    if not os.path.exists(p):
        L = run_v2("pbo_v2", TaskConfig(problem="RE33", a="bump", a_coords=(0, 1, 2, 3), lam=1.0), MethodConfig(name="pbo_v2_beta1_amp8"), 60, seed, schedule="adaptive", beta=1.0)
        json.dump(L, open(p, "w"))
    return p
if __name__ == "__main__":
    with mp.get_context("spawn").Pool(1, maxtasksperchild=1) as pool:
        for p in pool.imap_unordered(work, range(20)): print(p, flush=True)
