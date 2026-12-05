"""notes/68a step 1: MOPTA08 feasibility on a compute node (method-free).
usage: python -B feas.py WORKCOPY OUTDIR
Writes OUTDIR/feas.json and OUTDIR/{range,stats,screen11,xtest}_Y.npy (raw 69 outputs of the package's fixed Sobol sets)."""
import json, os, sys, time
W = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
os.chdir(W); sys.path.insert(0, W)
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo import mopta08_bin as M
from pmpbo.problems import sobol, RANGE_SEED
from pmpbo.task import STATS_SEED

def main():
    res = {}
    st = M._setup(); res["prefix"] = st["prefix"]
    # raw text of one output file (precision)
    import shutil, subprocess, tempfile
    d = tempfile.mkdtemp(dir=st["work"])
    open(os.path.join(d, "input.txt"), "w").writelines(f"{v!r}\n" for v in [0.5] * 124)
    subprocess.run(st["prefix"] + [st["exe"]], cwd=d, capture_output=True, timeout=120)
    res["output_txt_head"] = open(os.path.join(d, "output.txt")).read()[:400]
    res["files_written"] = sorted(os.listdir(d)); shutil.rmtree(d)

    # sequential timing
    Xt = sobol(512, 124, 424242).numpy()
    t = time.time(); [M._run_one(x) for x in Xt[:16]]; res["sec_seq"] = (time.time() - t) / 16
    # throughput by pool width (fresh designs each time, no memo)
    thr = {}
    Xr = sobol(4096, 124, 99).numpy()
    off = 0
    for w in (32, 64, 128, 192, 256):
        os.environ["PMPBO_MOPTA_WORKERS"] = str(w)
        n = 2 * w
        t = time.time(); M.evaluate(Xr[off:off + n]); dt = time.time() - t; off += n
        thr[w] = {"evals_per_s": n / dt, "wave_s": dt / 2}
        print(w, thr[w], flush=True)
    res["throughput"] = thr
    best = max(thr, key=lambda w: thr[w]["evals_per_s"]); res["workers_used"] = best
    os.environ["PMPBO_MOPTA_WORKERS"] = str(best)

    # determinism on repeat (memo bypassed)
    y1 = M._run_one(Xt[3]); y2 = M._run_one(Xt[3]); res["deterministic"] = bool(np.array_equal(y1, y2))

    # FD smoothness: forward differences at decreasing steps along random coords
    rng = np.random.default_rng(1)
    fd = []
    for b in range(4):
        x0 = Xt[10 + b].copy(); f0 = M._run_one(x0)
        for j in rng.choice(124, 3, replace=False):
            row = {"base": b, "coord": int(j), "steps": {}}
            for h in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
                x1 = x0.copy(); x1[j] = x1[j] + h if x1[j] + h <= 1 else x1[j] - h
                sgn = 1 if x0[j] + h <= 1 else -1
                f1 = M._run_one(x1)
                row["steps"][f"{h:g}"] = {"dmass": float(sgn * (f1[0] - f0[0]) / h),
                                          "dcon_max_abs": float(np.abs(f1[1:] - f0[1:]).max() / h),
                                          "dcon_argmax": int(np.abs(f1[1:] - f0[1:]).argmax()),
                                          "dcon_first5": (sgn * (f1[1:6] - f0[1:6]) / h).tolist()}
            fd.append(row)
    res["fd"] = fd
    json.dump(res, open(os.path.join(OUT, "feas.json"), "w"), indent=1, default=str)
    print("fd done", flush=True)

    # package Sobol sets
    for name, n, seed in (("xtest", 512, 424242), ("stats", 2**14, STATS_SEED), ("screen11", 2**14, 11), ("range", 2**16, RANGE_SEED)):
        X = sobol(n, 124, seed).numpy()
        t = time.time(); Y = M.evaluate(X); dt = time.time() - t
        np.save(os.path.join(OUT, f"{name}_Y.npy"), Y)
        res[f"set_{name}"] = {"n": n, "seed": seed, "wall_s": dt, "evals_per_s": n / dt}
        print(name, res[f"set_{name}"], flush=True)
        json.dump(res, open(os.path.join(OUT, "feas.json"), "w"), indent=1, default=str)
    res["n_calls"] = M.n_calls()
    json.dump(res, open(os.path.join(OUT, "feas.json"), "w"), indent=1, default=str)
    print("DONE", flush=True)


if __name__ == '__main__':
    main()
