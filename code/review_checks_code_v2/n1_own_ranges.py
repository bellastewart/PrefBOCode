"""Is the outcome normalisation from 65,536 TRUE simulations a hidden advantage of the simulator methods?
Variant: the joint model sees outcomes rescaled by the min/max of the method's OWN initial simulations (the human still
answers on the true vectors; scoring unchanged). usage: n1_own_ranges.py TAG nproc"""
import os, sys, json, time
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["MKL_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy"))
import multiprocessing as mp
CFG = {"re37nat": dict(task=dict(problem="RE37", a="bump", a_coords=(0, 1, 2, 3), lam=1.0), seeds=list(range(8))),
       "re33nat": dict(task=dict(problem="RE33", a="bump", a_coords=(0, 1, 2, 3), lam=1.0), seeds=list(range(8))),
       "re37l20": dict(task=dict(problem="RE37", a="bump", a_coords=(0, 1, 2, 3), lam=1.0, lift_d=20), seeds=list(range(6))),
       # extra seeds, 'own' only: the 'true' counterpart is the node run in v2_E2_dim_NS0 (same code, same seed -> identical; checked in n2)
       "re37l20x": dict(task=dict(problem="RE37", a="bump", a_coords=(0, 1, 2, 3), lam=1.0, lift_d=20), seeds=[6, 7, 8, 9], variants=("own",), dir="re37l20"),
       "re37l10x": dict(task=dict(problem="RE37", a="bump", a_coords=(0, 1, 2, 3), lam=1.0, lift_d=10), seeds=list(range(10)), variants=("own",), dir="re37l10")}

def work(job):
    tag, variant, seed = job
    import warnings; warnings.filterwarnings("ignore")
    import torch; torch.set_num_threads(1)
    from pmpbo import models as M
    from pmpbo.methods import v2
    from pmpbo.methods import MethodConfig
    from pmpbo.task import TaskConfig
    out = os.path.join(HERE, "own_ranges", CFG[tag].get("dir", tag)); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f"ours_v2_beta1__{variant}__s{seed}.json")
    if os.path.exists(p): return p
    aff = {}
    if variant == "own":
        ao, ad = M.aug_outcome, M.aug_design
        def sc(Y): return (Y - aff["lo"]) / aff["w"] if aff else Y
        M.aug_outcome = lambda Y, D: ao(sc(Y), D)
        M.aug_design = lambda Yh, X: ad(sc(Yh), X)
        orig = v2.V2Engine._add_sims
        def add(self, X, how):
            orig(self, X, how)
            if how == "sobol_init":
                aff["lo"] = self.Ys.min(0).values; aff["w"] = (self.Ys.max(0).values - aff["lo"]).clamp_min(1e-9)
        v2.V2Engine._add_sims = add
    t = time.time()
    L = v2.run_v2("ours_v2", TaskConfig(**CFG[tag]["task"]), MethodConfig(name="ours_v2_beta1"), 60, seed, schedule="adaptive", beta=1.0)
    L["wall"] = time.time() - t
    if aff: L["own_range"] = {"lo": aff["lo"].tolist(), "w": aff["w"].tolist()}
    json.dump(L, open(p + ".tmp", "w")); os.replace(p + ".tmp", p)
    return p

if __name__ == "__main__":
    tag = sys.argv[1]
    jobs = [(tag, v, s) for s in CFG[tag]["seeds"] for v in CFG[tag].get("variants", ("true", "own"))]
    with mp.get_context("spawn").Pool(int(sys.argv[2]), maxtasksperchild=1) as pool:
        for p in pool.imap_unordered(work, jobs): print(p, flush=True)
