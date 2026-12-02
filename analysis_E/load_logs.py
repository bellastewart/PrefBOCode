"""Read every confirming-run log directly (one JSON per run) into two flat tables.
runs.csv  : one row per run.   ckpt.csv : one row per (run, checkpoint).
Nothing from the project's summary scripts is used. Read-only on the run directories."""
import json, glob, os, hashlib, shlex, sys
import pandas as pd
R = "/pscratch/sd/i/istewart/prefbo_runs/"
TASKDIR = "/global/u2/i/istewart/prefBO/results_v2/slurm_tasks/"
OUT = os.path.dirname(os.path.abspath(__file__))
EXP = {"v2_E1_confirm": "E1", "v2_E3_noise": "E3"}
for n in (0, 100, 200, 300, 500, 600): EXP[f"v2_E2_dim_NS{n}"] = "E2"
for c in (1, 2, 4, 8): EXP[f"v2_E4_cost{c}"] = "E4"
for a in ("da1", "da2", "da4", "da4_lam2", "heldback"):
    EXP[f"v2_E5_{a}"] = "E5"; EXP[f"v2_E5_{a}_NS10d"] = "E5"

def h(o): return hashlib.sha1(json.dumps(o, sort_keys=True).encode()).hexdigest()[:12]

def main():
    runs, ck, bad = [], [], []
    for d, exp in sorted(EXP.items()):
        files = sorted(glob.glob(R + d + "/*"))
        for f in files:
            if not f.endswith(".json"):
                bad.append((f, "non-json file")); continue
            try: L = json.load(open(f))
            except Exception as e:
                bad.append((f, f"unreadable: {e}")); continue
            t, m = L["task"], L["method"]
            fs = L.get("fit_status", {}) or {}
            nlim = sum(v for k, v in fs.items() if "ITERATIONS REACHED" in k)
            nabn = sum(v for k, v in fs.items() if "ABNORMAL" in k)
            nother = sum(v for k, v in fs.items() if k not in ("count", "ok") and "ITERATIONS REACHED" not in k and "ABNORMAL" not in k)
            hq = [q for q in L["queries"] if q["type"] != "S"]
            selfd = sum(1 for q in hq if q["type"] == "D" and q.get("x1") == q.get("x2"))
            rid = len(runs)
            cps = L["checkpoints"]
            runs.append(dict(
                rid=rid, dir=d, exp=exp, file=os.path.basename(f), task_key=L["task_key"],
                problem=t["problem"], a=t["a"], a_coords=json.dumps(t.get("a_coords")), lam=t["lam"],
                lift_d=t.get("lift_d") or 0, pad_d=t.get("pad_d") or 0, target_err=t["target_err"],
                method=m["name"], kind=L.get("kind"), budget=L["budget"], seed=L["seed"],
                n_init_sim=m.get("n_init_sim") if m.get("n_init_sim") is not None else -1,
                c_S=m["c_S"], c_O=m["c_O"], c_D=m["c_D"], beta=m.get("beta"), ckpt_every=m["checkpoint_every"],
                s=L["noise_scale_s"], u_opt=L["u_opt"], final_regret=L["final"]["regret"],
                N_S=L["counts"]["N_S"], N_O=L["counts"]["N_O"], N_D=L["counts"]["N_D"],
                best_corner=L["refs"]["best_corner_regret"], best_corner_exact=L["refs"]["best_corner_exact"],
                bope_floor=L["refs"]["bope_floor"], sd_latent=L["refs"]["sd_latent"],
                code_version=L.get("code_version"), threads=L.get("threads"), wall=L["timing"]["total"],
                fit_ok=fs.get("ok", 0), fit_limit=nlim, fit_abnormal=nabn, fit_other=nother,
                fit_failures=L.get("fit_failures", 0), derived=L.get("derived_from", ""),
                n_ckpt=len(cps), last_ckpt_n=cps[-1]["n_human"], last_ckpt_regret=cps[-1]["regret"],
                hash_queries=h([(q["type"], q.get("x1"), q.get("x2"), q.get("y1"), q.get("y2"), q.get("label")) for q in hq]),
                hash_recs=h([c["x_rec"] for c in cps]), n_human_q=len(hq), self_duels=selfd,
                x_rec_on_vertex=all(v in (0.0, 1.0) for v in L["final"]["x_rec"]),
            ))
            for c in cps:
                dg = c.get("diag") or {}
                ck.append(dict(rid=rid, n_human=c["n_human"], N_S=c["N_S"], N_O=c["N_O"], N_D=c["N_D"], regret=c["regret"],
                               rmse_h=dg.get("rmse_h"), rmse_h_spread=dg.get("rmse_h_spread"), sd_h_spread=dg.get("sd_h_spread"),
                               sd_h_uniform=dg.get("sd_h_uniform"), corr_a=dg.get("corr_a"), corr_U=dg.get("corr_U"),
                               slope_a=dg.get("slope_a"), corr_gh=dg.get("corr_gh")))
    runs = pd.DataFrame(runs); ck = pd.DataFrame(ck)
    runs.to_csv(OUT + "/runs.csv", index=False); ck.to_csv(OUT + "/ckpt.csv", index=False)
    print(len(runs), "runs,", len(ck), "checkpoints,", len(bad), "bad files"); [print("BAD", b) for b in bad]

    # expected runs from the task files
    exp_rows = []
    for tf, e in [("E1_confirm", "E1"), ("E2_dim_NS", "E2"), ("E3_noise_budget", "E3"), ("E4_cost", "E4"),
                  ("E5_theorem_regime", "E5"), ("E5_optional_heldback_fails_rule", "E5")]:
        for line in open(TASKDIR + tf + ".tasks"):
            a = shlex.split(line)
            if not a: continue
            g = {}
            i = 0
            while i < len(a):
                k = a[i]; j = i + 1; v = []
                while j < len(a) and not a[j].startswith("--"): v.append(a[j]); j += 1
                g[k] = v; i = j
            exp_rows.append(dict(taskfile=tf, exp=e, dir=os.path.basename(g["--out"][0]), problem=g["--problem"][0], a=g["--a"][0],
                                 a_coords=json.dumps([int(x) for x in g["--a-coords"]]) if "--a-coords" in g else "null",
                                 lam=float(g["--lam"][0]), lift_d=int(g.get("--lift-d", [0])[0]), target_err=float(g["--target-err"][0]),
                                 method=g["--method"][0], seed=int(g["--seed"][0]), budget=int(g["--budget"][0]),
                                 n_init_sim=int(g.get("--n-init-sim", [-1])[0]), c_D=float(g.get("--c-D", [1])[0])))
    pd.DataFrame(exp_rows).to_csv(OUT + "/expected.csv", index=False)
    print(len(exp_rows), "expected runs")
main()
