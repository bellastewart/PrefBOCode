"""Read-only look at the wave-1 logs written so far."""
import glob, json, os
D = "/pscratch/sd/i/istewart/prefbo_runs/wave1"
fs = sorted(glob.glob(os.path.join(D, "*.json")))
print("files:", len(fs))
thr, neg, n = {}, [], 0
by = {}
for f in fs:
    L = json.load(open(f))
    n += 1
    thr[L["threads"]] = thr.get(L["threads"], 0) + 1
    m = min(c["regret"] for c in L["checkpoints"])
    if m < -1e-9:
        neg.append((os.path.basename(f), m))
    k = (L["task"]["problem"], L["task"]["lam"], L["cli"]["method"])
    by.setdefault(k, []).append((L["seed"], L["final"]["regret"] / L["noise_scale_s"], L["counts"], sum(v for kk, v in L.get("fit_status", {}).items() if kk.startswith("not_conv")), L.get("fit_failures")))
print("threads recorded:", thr, "; negative regrets:", neg)
for k, v in sorted(by.items()):
    v.sort()
    print(k, "n=%d" % len(v), "counts", v[0][2], "final regret/s by seed:", [round(x[1], 2) for x in v], "non-converged fits/run:", [x[3] for x in v][:5], "fit exceptions:", sum(x[4] or 0 for x in v))
