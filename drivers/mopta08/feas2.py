"""notes/68a step 1 (part 2): package Sobol sets + structure test (is each output an exact low-order polynomial?).
usage: python -B feas2.py WORKCOPY OUTDIR [sets...]"""
import json, os, sys, time
W = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
os.chdir(W); sys.path.insert(0, W)
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo import mopta08_bin as M
from pmpbo.problems import sobol, RANGE_SEED
from pmpbo.task import STATS_SEED
from pmpbo.scoring import OPT_SEED

SETS = {"xtest": (512, 424242), "poly_train": (9000, 5), "stats": (2**14, STATS_SEED), "screen11": (2**14, 11),
        "range": (2**16, RANGE_SEED), "opt": (2**16, OPT_SEED)}


def quad_feats(X):
    n, d = X.shape
    iu = np.triu_indices(d)
    return np.hstack([np.ones((n, 1)), X, (X[:, :, None] * X[:, None, :])[:, iu[0], iu[1]]])


def main():
    want = sys.argv[3:] or list(SETS)
    p = os.path.join(OUT, "feas2.json")
    res = json.load(open(p)) if os.path.exists(p) else {}
    for name in want:
        f = os.path.join(OUT, f"{name}_Y.npy")
        if os.path.exists(f):
            continue
        n, seed = SETS[name]
        X = (sobol(n, 124, seed) if name != "poly_train" else torch.from_numpy(np.random.default_rng(seed).random((n, 124)))).numpy()
        t = time.time(); Y = M.evaluate(X); dt = time.time() - t
        np.save(f, Y)
        res[f"set_{name}"] = {"n": n, "seed": seed, "wall_s": dt, "evals_per_s": n / dt}
        print(name, res[f"set_{name}"], flush=True)
        json.dump(res, open(p, "w"), indent=1)
        if name == "poly_train":  # structure test on the 512 xtest designs (held out)
            Xt = sobol(512, 124, 424242).numpy(); Yt = np.load(os.path.join(OUT, "xtest_Y.npy"))
            out = {}
            for deg, F, Ft in (("linear", np.hstack([np.ones((n, 1)), X]), np.hstack([np.ones((512, 1)), Xt])),
                               ("quadratic", quad_feats(X), quad_feats(Xt))):
                coef, *_ = np.linalg.lstsq(F, Y, rcond=None)
                err = Ft @ coef - Yt
                out[deg] = {"rel_rmse_mass": float(np.sqrt((err[:, 0] ** 2).mean()) / Yt[:, 0].std()),
                            "rel_rmse_con_median": float(np.median(np.sqrt((err[:, 1:] ** 2).mean(0)) / Yt[:, 1:].std(0))),
                            "rel_rmse_con_max": float(np.max(np.sqrt((err[:, 1:] ** 2).mean(0)) / Yt[:, 1:].std(0))),
                            "max_abs_err_mass": float(np.abs(err[:, 0]).max()), "max_abs_err_con": float(np.abs(err[:, 1:]).max())}
            res["poly_test"] = out; print("poly", out, flush=True)
            json.dump(res, open(p, "w"), indent=1)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
