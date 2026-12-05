"""Copy the target_then_min entries of v15_ttm data caches into v15_ttm_btr (v15 copy of drivers/hidim/sync_caches.py) (as MOPTA08: the BtR copy's caches are synced from
the main copy before launch, so task key, u_opt, s are bit-identical). Existing entries common to both must be identical.
Prints sha256 of every cache file before/after."""
import hashlib, json, os
W = "/pscratch/sd/i/istewart/prefbo_runs/workcopies"
A, B = f"{W}/v15_ttm/pmpbo/data", f"{W}/v15_ttm_btr/pmpbo/data"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
for fn in ("optima.json", "outcome_ranges.json", "refs.json", "task_stats.json"):
    a, b = json.load(open(f"{A}/{fn}")), json.load(open(f"{B}/{fn}"))
    new = {k: v for k, v in a.items() if "target_then_min" in k}
    clash = [k for k in new if k in b and b[k] != new[k]]
    if clash:
        raise SystemExit(f"{fn}: differing entries {clash[:3]}")
    before = sha(f"{B}/{fn}")
    b.update(new)
    tmp = f"{B}/{fn}.tmp"
    json.dump(b, open(tmp, "w"), indent=1, sort_keys=True); os.replace(tmp, f"{B}/{fn}")
    print(fn, "added", len(new), "btr", before, "->", sha(f"{B}/{fn}"), "main", sha(f"{A}/{fn}"))
