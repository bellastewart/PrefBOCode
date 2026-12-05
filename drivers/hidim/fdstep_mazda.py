"""FD-step stability check of the Mazda binaries (compute node; method-free). Forward differences of every raw output
(objectives, constraints) along 6 coordinates at 4 Sobol designs for steps 1e-1 .. 1e-7; prints, per step, the median
relative deviation from the step-1e-3 derivative (over entries whose |derivative| > 1e-6) and the share of zero entries."""
import json, os, sys
W = sys.argv[1]; os.chdir(W); sys.path[:0] = [W]
import numpy as np
from pmpbo import hidim_problems as H
from pmpbo.problems import sobol
for name in sys.argv[2:]:
    sp = H.SPECS[name]; ev = H._MazdaEval(sp["bin"], sp["d"], sp["n_obj"], sp["n_con"])
    X = sobol(4, sp["d"], 9).numpy() * 0.8 + 0.1
    js = [0, 1, 2, 40, 80, sp["d"] - 1]
    steps = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]
    lbub = lambda Z: ev.lb.numpy() + (ev.ub.numpy() - ev.lb.numpy()) * Z
    rows = [X]
    for h in steps:
        for j in js:
            Z = X.copy(); Z[:, j] += h; rows.append(Z)
    O, C = ev.run_phys(lbub(np.concatenate(rows)))
    Y = np.concatenate([O, C], 1); Y0 = Y[:4]; k = 4
    D = {}
    for h in steps:
        D[h] = np.stack([(Y[k + 4 * i:k + 4 * i + 4] - Y0) / h for i in range(len(js))]); k += 4 * len(js)
    ref = D[1e-3]; mask = np.abs(ref) > 1e-6
    out = {"problem": name}
    for h in steps:
        out[f"{h:g}"] = {"med_rel_dev_vs_1e-3": float(np.median(np.abs(D[h][mask] - ref[mask]) / np.abs(ref[mask]))),
                         "zero_share": float((D[h] == 0).mean())}
    print(json.dumps(out), flush=True)
