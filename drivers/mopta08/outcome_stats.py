"""notes/68a step 1: candidate outcome summaries from the raw MOPTA08 Sobol samples (no binary call).
usage: python -I outcome_stats.py FEAS_OUT_DIR"""
import json, os, sys
import numpy as np
D = sys.argv[1]
Y = np.load(os.path.join(D, "range_Y.npy"))  # (65536, 69): mass, c1..c68
mass, C = Y[:, 0], Y[:, 1:]
q = lambda v: np.quantile(v, [0, 0.005, 0.05, 0.25, 0.5, 0.75, 0.95, 0.995, 1]).round(4).tolist()
out = {"n": len(Y), "mass_q": q(mass), "n_feasible": int((C <= 0).all(1).sum()), "n_violated_q": q((C > 0).sum(1)),
       "maxc_q": q(C.max(1))}
# per-constraint: share violated, spread
out["per_con"] = {"share_violated": (C > 0).mean(0).round(3).tolist(), "sd": C.std(0).round(3).tolist(),
                  "median": np.median(C, 0).round(3).tolist()}
# which constraint is the max most often
am = C.argmax(1); out["argmax_top"] = np.bincount(am, minlength=68).argsort()[::-1][:10].tolist()
out["argmax_share_top"] = (np.sort(np.bincount(am, minlength=68))[::-1][:10] / len(am)).round(3).tolist()
def ks(C, rho):
    mx = C.max(1, keepdims=True); return (mx + np.log(np.exp(rho * (C - mx)).sum(1, keepdims=True)) / rho).ravel()
for rho in (10, 20, 50, 100):
    k = ks(C, rho); out[f"ks{rho}"] = {"q": q(k), "gap_to_max_q": q(k - C.max(1)), "corr_with_max": float(np.corrcoef(k, C.max(1))[0, 1])}
for tau in (0.02, 0.05, 0.1):
    v = (tau * np.logaddexp(0, C / tau)).sum(1); out[f"viol_sp{tau}"] = {"q": q(v)}
viol = np.clip(C, 0, None).sum(1); out["viol_sum_q"] = q(viol)
cand = {"mass": mass, "maxc": C.max(1), "ks50": ks(C, 50), "viol_sum": viol, "viol_sp0.05": (0.05 * np.logaddexp(0, C / 0.05)).sum(1),
        "n_viol": (C > 0).sum(1)}
names = list(cand); M = np.corrcoef(np.vstack([cand[k] for k in names]))
out["corr"] = {a: {b: round(float(M[i, j]), 3) for j, b in enumerate(names)} for i, a in enumerate(names)}
# normalised (percentile) bulk spread: share of the sample within 0.05 of the best normalised value (flatness check)
for k in ("mass", "ks50", "viol_sp0.05", "viol_sum"):
    v = -cand[k]; lo, hi = np.quantile(v, [0.005, 0.995]); y = (v - lo) / (hi - lo)
    out[f"norm_{k}"] = {"q": q(y), "share_y_gt_0.95": float((y > 0.95).mean()), "share_y_in_0.4_0.6": float(((y > 0.4) & (y < 0.6)).mean()),
                        "min_y": float(y.min()), "max_y": float(y.max())}
json.dump(out, open(os.path.join(D, "outcome_stats.json"), "w"), indent=1)
for k, v in out.items():
    if k not in ("per_con",):
        print(k, v)
