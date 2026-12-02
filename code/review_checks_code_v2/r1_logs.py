"""Recompute everything in notes/13 tables from the logs; integrity checks; fit-status counts.  usage: r1_logs.py DIR [DIR...]"""
import sys, json, glob, os, collections, math
import numpy as np
dirs = sys.argv[1:]
def se(v): v = np.asarray(v, float); return v.std(ddof=1) / math.sqrt(len(v)) if len(v) > 1 else float("nan")
tot_status = collections.defaultdict(lambda: collections.Counter()); issues = []
for d in dirs:
    files = sorted(glob.glob(os.path.join(d, "*.json"))); failed = glob.glob(os.path.join(d, "*.failed"))
    runs = collections.defaultdict(dict)
    for f in files:
        try: L = json.load(open(f))
        except Exception as e: issues.append(f"UNREADABLE {f}: {e}"); continue
        meth = L["method"]["name"] if isinstance(L["method"], dict) else L["method"]
        fn_meth = os.path.basename(f).split("__")[1]
        if meth != fn_meth: issues.append(f"method name mismatch {f}: {meth}")
        cell = (L["task_key"], L["budget"], L["method"].get("n_init_sim"), L["method"].get("c_D"))
        if L["seed"] in runs[cell].get(fn_meth, {}): issues.append(f"dup seed {f}")
        runs[cell].setdefault(fn_meth, {})[L["seed"]] = L
        # integrity
        cps = L["checkpoints"]; ce = L["method"]["checkpoint_every"]
        exp_n = [t for t in range(1, L["budget"] + 1) if t % ce == 0 or t == L["budget"]]
        if [c["n_human"] for c in cps] != exp_n: issues.append(f"checkpoint grid {f}")
        q = collections.Counter(x["type"] for x in L["queries"])
        c = L["counts"]
        if L.get("kind") != "oracle":
            if q.get("O", 0) != c["N_O"] or q.get("D", 0) != c["N_D"] or q.get("S", 0) != c["N_S"]: issues.append(f"query counts {f} {dict(q)} {c}")
            if c["N_O"] + c["N_D"] != L["budget"]: issues.append(f"human budget {f}")
        if min(x["regret"] for x in cps) < -1e-9: issues.append(f"NEGATIVE regret {min(x['regret'] for x in cps):.3e} {f}")
        st = L.get("fit_status", {})
        for k, v in st.items(): tot_status[fn_meth][k.split(":")[0] if not k.startswith("not_converged") else k[:60]] += v
        tot_status[fn_meth]["_runs"] += 1
        if L.get("fit_failures", 0): tot_status[fn_meth]["_fit_failures_field"] += L["fit_failures"]
    print(f"\n################ {d}: {len(files)} logs, {len(failed)} failed records")
    for cell in sorted(runs, key=str):
        ms = runs[cell]; any_log = next(iter(next(iter(ms.values())).values()))
        s = any_log["noise_scale_s"]; r = any_log.get("refs", {})
        print(f"\n== {cell[0][:60]}..{cell[0].split('}')[1]} b={cell[1]} n_init_sim={cell[2]} c_D={cell[3]} | s={s:.5f} u_opt={any_log['u_opt']:.5f} corner={r.get('best_corner_regret', float('nan')):.4f} floor={r.get('bope_floor', float('nan')):.4f}")
        for m in sorted(ms):
            sd = ms[m]; seeds = sorted(sd); fin = [sd[k]["final"]["regret"] for k in seeds]
            def at(n): 
                v = [next((c["regret"] for c in sd[k]["checkpoints"] if c["n_human"] == n), np.nan) for k in seeds]; return np.nanmean(v)
            cnt = np.mean([[sd[k]["counts"][x] for x in ("N_S", "N_O", "N_D")] for k in seeds], 0)
            print(f"  {m:38s} n={len(seeds)} seeds={seeds if len(seeds) < 8 else str(seeds[0]) + '..' + str(seeds[-1])} final {np.mean(fin):.4f} ± {se(fin):.4f} med {np.median(fin):.4f} | @20 {at(20):.4f} @40 {at(40):.4f} @60 {at(60):.4f} | N_S/O/D {cnt[0]:.0f}/{cnt[1]:.1f}/{cnt[2]:.1f}")
        base = [m for m in ms if m.startswith("ours_v2_beta1")][:1] or [m for m in ms if m.startswith("ours")][:1]
        pairs = [("ours_v2_beta1", "pbo_v2_beta1"), ("ours_v2_beta1", "pbo_eubo"), ("ours_v2_beta1", "sim_design_composite_v2_beta1"), ("ours_v2_beta1", "bope"), ("sim_design_composite_v2_beta1", "pbo_v2_beta1"),
                 ("ours_v2_beta1_exacth", "pbo_v2_beta1"), ("ours_v2_beta1_exacth", "ours_v2_beta1"), ("ours_v2_beta1", "ours_v2"), ("pbo_v2_beta1", "pbo_eubo")]
        for a, b in pairs:
            if a in ms and b in ms:
                common = sorted(set(ms[a]) & set(ms[b])); 
                if not common: continue
                dd = [ms[a][k]["final"]["regret"] - ms[b][k]["final"]["regret"] for k in common]
                flag = "" if len(ms[a]) == len(ms[b]) == len(common) else f"  [UNEQUAL seeds: {len(ms[a])} vs {len(ms[b])}, paired on {len(common)}]"
                z = np.mean(dd) / se(dd) if len(dd) > 1 and se(dd) > 0 else float('nan')
                print(f"     {a} − {b}: {np.mean(dd):+.4f} ± {se(dd):.4f}  ({z:+.1f} SE; first better {sum(x < 0 for x in dd)}/{len(dd)}){flag}")
print("\n################ fit status totals per method (all dirs)")
for m in sorted(tot_status): print(f"  {m:38s}", dict(tot_status[m]))
print("\n################ integrity issues:", len(issues))
for i in issues[:60]: print("  ", i)
