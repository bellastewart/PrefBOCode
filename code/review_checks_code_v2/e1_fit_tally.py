"""Fit-event tallies per method (and per design dimension) over the confirming-run directories as they stand (read-only)."""
import sys, json, glob, os, collections, time
agg = collections.defaultdict(collections.Counter); cv = collections.Counter(); bad = []
dirs = sorted(glob.glob("/pscratch/sd/i/istewart/prefbo_runs/v2_E*"))
nfail = sum(len(glob.glob(d + "/*.failed")) for d in dirs)
for d in dirs:
    for f in glob.glob(d + "/*.json"):
        try: L = json.load(open(f))
        except Exception as e: bad.append(f); continue
        m = os.path.basename(f).split("__")[1]; D = len(L["final"]["x_rec"]); a = agg[(m, D)]
        a["runs"] += 1; cv[L.get("code_version")] += 1
        if L.get("kind") == "oracle": continue
        nfit = L["budget"] * (2 if L.get("engine") == "v2" else 1); a["optimizer_starts"] += nfit
        for k, v in L.get("fit_status", {}).items():
            if k in ("ok",): continue
            if k == "count": a["exceptions(count)"] += v
            elif k.startswith("not_converged: STOP"): a["iter_limit"] += v
            elif k.startswith("not_converged: ABNORMAL"): a["abnormal"] += v
            else: a[k] += v
        if min(c["regret"] for c in L["checkpoints"]) < -1e-9: a["NEG_REGRET"] += 1
print(time.strftime("%H:%M:%S"), "dirs", len(dirs), "logs", sum(a["runs"] for a in agg.values()), "failed records", nfail, "unreadable", len(bad), "code versions", dict(cv))
for k in sorted(agg):
    a = agg[k]; extra = {x: a[x] for x in a if x not in ("runs", "optimizer_starts")}
    print(f"  {k[0]:38s} D={k[1]:<3d} runs={a['runs']:4d} starts={a['optimizer_starts']:6d} iter_limit={a['iter_limit']:5d} ({100*a['iter_limit']/max(a['optimizer_starts'],1):.1f}%) per run {a['iter_limit']/a['runs']:.1f} | other: { {x: v for x, v in extra.items() if x != 'iter_limit' and v} }")
