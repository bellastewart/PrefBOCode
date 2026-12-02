import json, glob, os, math, sys
import numpy as np
def se(v): v = np.asarray(v, float); return v.std(ddof=1) / math.sqrt(len(v)) if len(v) > 1 else float("nan")
E2 = "/pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS0"
for tag in ("re37nat", "re37l10", "re37l20"):
    R = {"true": {}, "own": {}}
    for f in glob.glob(f"own_ranges/{tag}/*.json"):
        _, v, s = os.path.basename(f)[:-5].split("__"); R[v][int(s[1:])] = json.load(open(f))
    if tag.startswith("re37l"):   # 'true' counterpart from the node runs (same code hash, same seed); identity checked where both exist
        same = []
        for f in glob.glob(f"{E2}/RE37_chebyshev_bump_lam1_L{tag[5:]}_*__ours_v2_beta1__b60__s*.json"):
            sd = int(f.split("__s")[1][:-5]); L = json.load(open(f))
            if sd in R["true"]: same.append(L["queries"] == R["true"][sd]["queries"])
            else: R["true"][sd] = L
        print(f"   [{tag}: my 'true' reruns identical to node logs in {sum(same)}/{len(same)} seeds]")
    com = sorted(set(R["true"]) & set(R["own"]))
    if len(com) < 2: continue
    L0 = R["own"][com[0]]
    print(f"== {tag}: {L0['task_key'].split('}')[1]}  s={L0['noise_scale_s']:.4f}; own-range widths (in true-normalised units) seed {com[0]}: {np.round(L0['own_range']['w'], 3).tolist()}")
    for v in ("true", "own"):
        fin = [R[v][s]["final"]["regret"] for s in com]; r20 = [next(c["regret"] for c in R[v][s]["checkpoints"] if c["n_human"] == 20) for s in com]
        print(f"   ranges={v:4s}: final {np.mean(fin):.4f} ± {se(fin):.4f} [med {np.median(fin):.4f}] | @20 {np.mean(r20):.4f} | N_S {np.mean([R[v][s]['counts']['N_S'] for s in com]):.0f} N_O {np.mean([R[v][s]['counts']['N_O'] for s in com]):.1f}  (n={len(com)})")
    d = [R["own"][s]["final"]["regret"] - R["true"][s]["final"]["regret"] for s in com]
    print(f"   own − true: {np.mean(d):+.4f} ± {se(d):.4f} ({np.mean(d)/se(d):+.1f} SE; own better {sum(x<0 for x in d)}/{len(d)})")
fs = sorted(glob.glob("pbo_amp8/*.json"))
if fs:
    E1 = '/pscratch/sd/i/istewart/prefbo_runs/v2_E1_confirm'
    a, b, o = [], [], []
    for f in fs:
        s = int(f.split("__s")[1][:-5]); a.append(json.load(open(f))["final"]["regret"])
        b.append(json.load(open(glob.glob(f"{E1}/RE33_chebyshev_bump_lam1_dnat*__pbo_v2_beta1__b60__s{s}.json")[0]))["final"]["regret"])
        o.append(json.load(open(glob.glob(f"{E1}/RE33_chebyshev_bump_lam1_dnat*__ours_v2_beta1__b60__s{s}.json")[0]))["final"]["regret"])
    a, b, o = map(np.array, (a, b, o))
    print(f"== pbo_v2_beta1 amplitude prior median 8 vs stock (median 4), RE33 bump lam=1, n={len(a)}: amp8 {a.mean():.4f} ± {se(a):.4f}; stock {b.mean():.4f} ± {se(b):.4f}; amp8 − stock {np.mean(a-b):+.4f} ± {se(a-b):.4f};  ours − stock {np.mean(o-b):+.4f} ± {se(o-b):.4f};  ours − amp8 {np.mean(o-a):+.4f} ± {se(o-a):.4f}")
