import sys, json, glob, os, collections, math
import numpy as np
tag = sys.argv[1]
def se(v): v = np.asarray(v, float); return v.std(ddof=1) / math.sqrt(len(v)) if len(v) > 1 else float("nan")
R = collections.defaultdict(dict)
for f in glob.glob(f"beta_sweep/{tag}/*.json"):
    k, b, s = os.path.basename(f)[:-5].split("__"); L = json.load(open(f))
    R[(k, float(b[4:]))][int(s[1:])] = L
any_ = next(iter(next(iter(R.values())).values())); s_ = any_["noise_scale_s"]
print(f"task {any_['task_key']}\n s={s_:.5f} refs={ {k: round(v, 4) for k, v in any_['refs'].items() if isinstance(v, float)} }")
betas = sorted({b for _, b in R})
print("final regret @60 (raw U; mean ± SE [median], n seeds) | regret@20 | @40 | mean N_S/N_O | mean n_plausible last 20 rounds | fit_status non-ok")
for k in ("ours_v2", "pbo_v2"):
    for b in betas:
        d = R.get((k, b), {}); 
        if not d: continue
        seeds = sorted(d); fin = [d[s]["final"]["regret"] for s in seeds]
        at = lambda n: np.mean([next(c["regret"] for c in d[s]["checkpoints"] if c["n_human"] == n) for s in seeds])
        npl = np.mean([np.mean([r["n_plausible"] for r in d[s]["rounds"][-20:]]) for s in seeds])
        bad = collections.Counter()
        for s in seeds:
            for kk, v in d[s]["fit_status"].items():
                if kk not in ("ok", "count"): bad[kk[:30]] += v
        print(f"  {k:8s} beta={b:<4g} {np.mean(fin):.4f} ± {se(fin):.4f} [{np.median(fin):.4f}] n={len(seeds)} | {at(20):.4f} | {at(40):.4f} | {np.mean([d[s]['counts']['N_S'] for s in seeds]):.0f}/{np.mean([d[s]['counts']['N_O'] for s in seeds]):.1f} | {npl:.0f} | {dict(bad)}")
print("paired ours − pbo at each (beta_ours, beta_pbo): mean ± SE (z) [ours better / n]")
for bo in betas:
    row = []
    for bp in betas:
        a, b = R.get(("ours_v2", bo), {}), R.get(("pbo_v2", bp), {}); c = sorted(set(a) & set(b))
        if len(c) < 2: row.append("   -   "); continue
        dd = [a[s]["final"]["regret"] - b[s]["final"]["regret"] for s in c]
        row.append(f"{np.mean(dd):+.4f}±{se(dd):.4f}({np.mean(dd)/se(dd):+.1f})[{sum(x<0 for x in dd)}/{len(c)}]")
    print(f"  ours beta={bo:<4g} vs pbo beta={betas}: " + " | ".join(row))
