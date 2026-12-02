"""Step 1: completeness vs task files; integrity / bug screen. Writes completeness.csv, integrity.txt."""
import pandas as pd, numpy as np, os, json
O = os.path.dirname(os.path.abspath(__file__))
r = pd.read_csv(O + "/runs.csv"); c = pd.read_csv(O + "/ckpt.csv"); e = pd.read_csv(O + "/expected.csv")
r["a_coords"] = r["a_coords"].fillna("null"); e["a_coords"] = e["a_coords"].fillna("null")
K = ["dir", "problem", "a", "a_coords", "lam", "lift_d", "target_err", "method", "budget", "n_init_sim", "c_D"]
out = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
# held-back logs: a_coords
P("a_coords values in logs:", r.groupby(["a", "a_coords"]).size().to_dict())
r.loc[r.a == "held_back", "a_coords"] = "null"
m = e.merge(r[K + ["seed", "rid"]], on=K + ["seed"], how="outer", indicator=True)
P("expected:", len(e), "present:", len(r), "matched:", (m._merge == "both").sum(), "missing:", (m._merge == "left_only").sum(), "unexpected:", (m._merge == "right_only").sum())
P("duplicates among present keys:", r.duplicated(K + ["seed"]).sum())
g = m.groupby(K, dropna=False).agg(expected=("_merge", lambda x: (x != "right_only").sum()), present=("_merge", lambda x: (x != "left_only").sum()),
                     missing_seeds=("seed", lambda x: sorted(x[m.loc[x.index, "_merge"] == "left_only"].tolist()))).reset_index()
g.to_csv(O + "/completeness.csv", index=False)
P("cells:", len(g), "complete:", (g.expected == g.present).sum())
P(g[g.expected != g.present].to_string())
P("\nper experiment:"); P(m.groupby("exp_x" if "exp_x" in m else "dir")._merge.value_counts().unstack().fillna(0).astype(int).to_string())
# seed sets equal within (dir, task, budget)?
TK = ["dir", "task_key", "budget"]
ss = r.groupby(TK + ["method", "n_init_sim", "c_D"]).seed.apply(lambda x: tuple(sorted(x)))
uneq = ss.groupby(level=[0, 1, 2]).nunique()
P("\n(dir,task,budget) groups with unequal seed sets across methods:", (uneq > 1).sum()); 
for k in uneq[uneq > 1].index: P("  ", k[0], k[1][:200], dict((kk[3:], len(v)) for kk, v in ss.loc[k].groupby(level=[0,1,2,3,4,5]).first().items()) if False else ss.loc[k].map(len).to_dict())
# ---------- integrity
P("\n=== INTEGRITY ===")
P("code versions:", r.code_version.value_counts().to_dict(), "threads:", r.threads.value_counts().to_dict(), "derived logs:", (r.derived.fillna("") != "").sum())
P("negative regret (final):", (r.final_regret < -1e-12).sum(), " (ckpt):", (c.regret < -1e-12).sum(), " min:", r.final_regret.min(), c.regret.min())
P("NaN regrets:", r.final_regret.isna().sum(), c.regret.isna().sum())
P("final != last checkpoint regret:", (np.abs(r.final_regret - r.last_ckpt_regret) > 1e-12).sum(), "; last ckpt n != budget:", (r.last_ckpt_n != r.budget).sum())
hum = r[r.method != "oracle"]
P("human queries != budget:", (hum.n_human_q != hum.budget).sum(), "; N_O+N_D != budget:", ((hum.N_O + hum.N_D) != hum.budget).sum())
P("n_ckpt grid:", r.groupby(["exp", "budget", "ckpt_every"]).n_ckpt.agg(["min", "max"]).to_string())
cc = c.merge(r[["rid", "method", "budget", "ckpt_every"]], on="rid")
P("checkpoint n_human off-grid:", ((cc.n_human % cc.ckpt_every) != 0).sum(), "; N_O+N_D != n_human (non-oracle):", ((cc.N_O + cc.N_D != cc.n_human) & (cc.method != "oracle")).sum())
P("pbo with simulations:", (r[r.method.str.startswith("pbo")].N_S > 0).sum(), "; bope with design duels:", (r[r.method == "bope"].N_D > 0).sum(),
  "; pbo with outcome duels:", (r[r.method.str.startswith("pbo")].N_O > 0).sum(), "; sim_design with outcome duels:", (r[r.method.str.startswith("sim_design")].N_O > 0).sum(),
  "; exacth with N_S>0:", (r[r.method.str.endswith("exacth")].N_S > 0).sum())
P("beta by method:", r.groupby("method").beta.unique().to_dict())
P("s constant within task_key:", r.groupby("task_key").s.nunique().max(), "u_opt:", r.groupby("task_key").u_opt.nunique().max(), "refs:", r.groupby("task_key").bope_floor.nunique().max(), r.groupby("task_key").best_corner.nunique().max())
# identical trajectories
P("\n-- identical human-query sequences between different runs (hash of all human queries + labels):")
d = r[r.method != "oracle"]
grp = d.groupby("hash_queries").filter(lambda x: len(x) > 1)
rows = []
for hq, x in grp.groupby("hash_queries"):
    rows.append((tuple(sorted(x.dir.unique())), tuple(sorted(x.method.unique())), x.task_key.nunique(), x.seed.nunique(), len(x), x.final_regret.nunique(), x.N_O.max()))
t = pd.DataFrame(rows, columns=["dirs", "methods", "n_tasks", "n_seeds", "n_runs", "n_distinct_final_regret", "max_N_O"])
P(t.groupby(["dirs", "methods", "n_tasks", "n_seeds", "n_distinct_final_regret"]).agg(groups=("n_runs", "size"), runs=("n_runs", "sum"), max_N_O=("max_N_O", "max")).to_string())
P("\n-- identical final regret (to 1e-15) between different methods on the same task+seed+dir, regret>0:")
d2 = r[(r.final_regret > 1e-9)].copy(); d2["fr"] = d2.final_regret.round(15)
x = d2.groupby(["dir", "task_key", "seed", "budget", "fr"]).method.apply(lambda v: tuple(sorted(v)))
x = x[x.map(len) > 1]; P(x.value_counts().to_string())
P("\n-- zero final regret exactly / below 1e-9, by exp, task, method:")
z = r[r.final_regret < 1e-9].groupby(["exp", "problem", "lam", "lift_d", "method"]).size(); P(z.to_string())
P("\n-- self duels:"); sd = r[r.self_duels > 0].groupby(["dir", "problem", "a", "lam", "lift_d", "method"]).agg(runs=("rid", "size"), duels=("self_duels", "sum")); P(sd.to_string())
P("\n-- fit status: abnormal / other / fit_failures:"); P(r.groupby(["exp", "method"])[["fit_abnormal", "fit_other", "fit_failures"]].sum().query("fit_abnormal>0 or fit_other>0 or fit_failures>0").to_string())
P("\n-- regret larger than range plausible? max regret/s by exp:"); r["rs"] = r.final_regret / r.s; P(r.groupby("exp").rs.max().to_string())
P("\n-- BOPE: identical queries at lam=0 and lam=1 in E1 (expected, BOPE never sees a):")
b = r[(r.exp == "E1") & (r.method == "bope")].pivot_table(index=["problem", "seed"], columns="lam", values="hash_queries", aggfunc="first"); P((b[0.0] == b[1.0]).groupby(level=0).agg(["sum", "size"]).to_string())
P("\n-- E1 lam=1 vs E4 c_D=1 (same task/method/budget/seed; code is deterministic so these should be identical):")
a1 = r[(r.exp == "E1") & (r.lam == 1)].set_index(["task_key", "method", "seed"]); a4 = r[r.dir == "v2_E4_cost1"].set_index(["task_key", "method", "seed"])
j = a4.join(a1, lsuffix="_4", rsuffix="_1", how="inner"); P("pairs:", len(j), "identical queries:", (j.hash_queries_4 == j.hash_queries_1).sum(), "identical final regret:", (j.final_regret_4 == j.final_regret_1).sum())
P("\n-- E3 target 0.3 vs E1 lam=1 first 60 comparisons (different budget -> same trajectory expected up to 60?):")
c3 = cc.merge(r[["rid", "exp", "task_key", "seed", "target_err"]], on="rid")
x3 = c3[(c3.exp == "E3") & (c3.n_human == 60)].set_index(["task_key", "method", "seed"]).regret; x1 = c3[(c3.exp == "E1") & (c3.n_human == 60)].set_index(["task_key", "method", "seed"]).regret
jj = pd.concat([x3, x1], axis=1, keys=["e3", "e1"]).dropna(); P("pairs:", len(jj), "identical regret@60:", (jj.e3 == jj.e1).groupby(level=1).agg(["sum", "size"]).to_string())
open(O + "/integrity.txt", "w").write("\n".join(out))
