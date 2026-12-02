"""More affected seeds for m1_maxiter.py (ours only; E5 d_a=2, lifted d=20, budget 150): seeds 4, 5, 8 had 33, 12, 8 iteration-limit events on the node."""
import sys, multiprocessing as mp
import m1_maxiter as M
if __name__ == "__main__":
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as pool:
        for p in pool.imap_unordered(M.work, [("ours_v2", s) for s in (4, 5, 8)]): print(p, flush=True)
