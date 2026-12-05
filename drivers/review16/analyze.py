"""Repro gate + summary for the v16 review runs. Regret in noise scales (final.regret / noise_scale_s), mean over
5 test problems x 10 seeds at d=50; per-problem means; paired one-sided sign/Wilcoxon on the 50 (problem, seed) pairs."""
import glob, json, collections, sys
import numpy as np
from scipy.stats import wilcoxon
R = "/pscratch/sd/i/istewart/prefbo_runs"
def load(d, m):
    out = {}
    for f in glob.glob(f"{d}/*L50*__{m}__b100__s*.json"):
        j = json.load(open(f)); out[(j["task"]["problem"], j["seed"])] = j["final"]["regret"] / j["noise_scale_s"]
    return out
# repro gate
print("== repro gate (seed 0, must equal v5_heldout_knownS exactly)")
for m in ("ours_v3_knownS", "sim_design_composite_v3_knownS", "pbo_v3_knownS"):
    for f in sorted(glob.glob(f"{R}/v16_review/repro/*__{m}__b100__s0.json")):
        a = json.load(open(f)); b = json.load(open(f.replace("v16_review/repro", "v5_heldout_knownS")))
        same = a["queries"] == b["queries"] and [c["x_rec"] for c in a["checkpoints"]] == [c["x_rec"] for c in b["checkpoints"]]
        print(f"  {a['task']['problem']} {m:32s} identical={same} regret {a['final']['regret']:.6g} vs {b['final']['regret']:.6g}")
base = f"{R}/v5_heldout_knownS"
arms = {"default": base, "sipbo": f"{R}/v16_review/sipbo", "O0.5": f"{R}/v16_review/Oclean0.5", "O0.25": f"{R}/v16_review/Oclean0.25", "D2": f"{R}/v16_review/Dnoisy2"}
M = ["ours_v3_knownS", "sim_design_composite_v3_knownS", "sipbo_v3_knownS", "pbo_v3_knownS", "ours_v3", "sim_design_composite_v3", "sipbo_v3", "pbo_v3"]
def get(arm, m):
    if m.startswith("sipbo") and arm == "default":
        return load(arms["sipbo"], m)
    if arm.startswith("O") and not m.startswith("ours"):
        return load(base, m)  # no outcome comparisons: identical to default noise
    return load(arms[arm], m)
print("\n== mean regret (n runs) by noise setting")
print(f"{'method':34s}" + "".join(f"{a:>14s}" for a in ("default", "O0.5", "O0.25", "D2")))
T = {}
for m in M:
    row = []
    for a in ("default", "O0.5", "O0.25", "D2"):
        r = get(a, m); T[(a, m)] = r
        row.append(f"{np.mean(list(r.values())):8.2f} ({len(r):2d})" if r else f"{'-':>14s}")
    print(f"{m:34s}" + "".join(f"{x:>14s}" for x in row))
print("\n== per problem, default noise")
for m in M:
    r = T[("default", m)]
    print(f"{m:34s}" + " ".join(f"{p}:{np.mean([v for (q, s), v in r.items() if q == p]):6.2f}" for p in ("RE34", "RE35", "RE41", "RE42", "RE61")) if r else m)
def paired(a, m1, m2):
    A, B = T[(a, m1)], T[(a, m2)]; k = sorted(set(A) & set(B))
    if len(k) < 10: return f"{m1} vs {m2} [{a}]: n={len(k)}"
    d = np.array([A[i] - B[i] for i in k]); p = wilcoxon(d, alternative="less").pvalue
    return f"{m1} vs {m2} [{a}]: diff {d.mean():+.2f} (n={len(k)}, {int((d < 0).sum())} better), one-sided Wilcoxon p={p:.3g}"
print("\n== paired comparisons")
for a in ("default", "D2"):
    for S in ("_knownS", ""):
        print(" ", paired(a, "ours_v3" + S, "sipbo_v3" + S))
        print(" ", paired(a, "sim_design_composite_v3" + S, "sipbo_v3" + S))
        print(" ", paired(a, "ours_v3" + S, "sim_design_composite_v3" + S))
for a in ("O0.5", "O0.25"):
    for S in ("_knownS", ""):
        print(" ", paired(a, "ours_v3" + S, "sim_design_composite_v3" + S))
