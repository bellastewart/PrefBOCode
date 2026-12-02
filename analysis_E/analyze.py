"""Steps 2: per-cell statistics, paired differences, hitting times, cost-weighted effort, model error.
Group strictly by (dir, full task_key, budget, n_init_sim, c_D, method). Never pools tasks.
Outputs: cell_stats.csv, paired.csv, hitting.csv, hitting_paired.csv, e4_effort.csv, cell_summary.csv"""
import pandas as pd, numpy as np, os, json, itertools
from scipy import stats
O = os.path.dirname(os.path.abspath(__file__))
r = pd.read_csv(O + "/runs.csv"); c = pd.read_csv(O + "/ckpt.csv")
r.loc[r.a == "held_back", "a_coords"] = "held_back"
def tlabel(x):
    da = "held-back" if x.a == "held_back" else "bump" + x.a_coords.replace(" ", "")
    d = f"lift{int(x.lift_d)}" if x.lift_d else "native"
    return f"{x.problem} {da} lam={x.lam:g} {d} err={x.target_err:g}"
r["task"] = r.apply(tlabel, axis=1)
assert r.groupby("task").task_key.nunique().max() == 1 and r.groupby("task_key").task.nunique().max() == 1
r["d"] = np.where(r.lift_d > 0, r.lift_d, 4)
CK = ["exp", "dir", "task", "budget", "n_init_sim", "c_D"]          # a cell = CK + method
cc = c.merge(r[["rid", "seed", "method", "s", "best_corner", "bope_floor", "d"] + CK], on="rid")
cc["regret_s"] = cc.regret / cc.s
def se(x): return x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.nan
# ---- cell statistics at every checkpoint
g = cc.groupby(CK + ["method", "n_human"])
cs = g.agg(n=("regret", "size"), seeds=("seed", lambda x: ",".join(map(str, sorted(x)))), mean=("regret", "mean"), se=("regret", se), median=("regret", "median"),
           mean_s=("regret_s", "mean"), se_s=("regret_s", se), median_s=("regret_s", "median"), N_S=("N_S", "mean"), N_O=("N_O", "mean"), N_D=("N_D", "mean"),
           rmse_h=("rmse_h", "mean"), rmse_h_spread=("rmse_h_spread", "mean"), sd_h_spread=("sd_h_spread", "mean"), sd_h_uniform=("sd_h_uniform", "mean"),
           corr_a=("corr_a", "mean"), corr_U=("corr_U", "mean"), s=("s", "first"), best_corner=("best_corner", "first"), bope_floor=("bope_floor", "first"), d=("d", "first")).reset_index()
cs["best_corner_s"] = cs.best_corner / cs.s; cs["bope_floor_s"] = cs.bope_floor / cs.s
cs.to_csv(O + "/cell_stats.csv", index=False)
# ---- one line per cell (final)
r["limit_share"] = r.fit_limit / (r.fit_ok + r.fit_limit + r.fit_abnormal + r.fit_other).replace(0, np.nan)
fin = r.groupby(CK + ["method"]).agg(n=("seed", "size"), N_S=("N_S", "mean"), N_O_mean=("N_O", "mean"), N_O_med=("N_O", "median"), N_O_min=("N_O", "min"), N_O_max=("N_O", "max"),
        runs_zero_O=("N_O", lambda x: (x == 0).sum()), limit_share=("limit_share", "mean"), runs_with_limit=("fit_limit", lambda x: (x > 0).sum()),
        vertex_recs=("x_rec_on_vertex", "sum"), wall=("wall", "mean")).reset_index()
fin.to_csv(O + "/cell_summary.csv", index=False)
# ---- hitting times (first checkpoint with regret <= k*s ; and sustained = first checkpoint from which regret stays <= k*s)
rows = []
for rid, x in cc.sort_values("n_human").groupby("rid"):
    row = dict(rid=rid)
    for k in (1, 3):
        ok = (x.regret_s.values <= k)
        n = x.n_human.values; B = n[-1]
        row[f"hit{k}"] = n[ok][0] if ok.any() else np.inf
        bad = np.where(~ok)[0]
        row[f"sus{k}"] = n[0] if len(bad) == 0 else (n[bad[-1] + 1] if bad[-1] + 1 < len(n) else np.inf)
    rows.append(row)
ht = pd.DataFrame(rows).merge(r[["rid", "seed", "method"] + CK], on="rid"); ht.to_csv(O + "/hitting_runs.csv", index=False)
def hsum(x, B):
    cens = np.isinf(x).sum(); med = np.median(np.where(np.isinf(x), 1e9, x))
    return pd.Series(dict(median=(med if med < 1e8 else np.inf), censored=cens, rmean=np.minimum(x, B).mean()))
hrows = []
for key, x in ht.groupby(CK + ["method"]):
    B = key[3]; row = dict(zip(CK + ["method"], key)); row["n"] = len(x)
    for col in ("hit1", "hit3", "sus1", "sus3"):
        h = hsum(x[col].values, B); row[col + "_median"] = h["median"]; row[col + "_cens"] = int(h["censored"]); row[col + "_rmean"] = h["rmean"]
    hrows.append(row)
pd.DataFrame(hrows).to_csv(O + "/hitting.csv", index=False)
# ---- paired comparisons.  A and B = (method, dir, n_init_sim, c_D) on the same task + budget
def cellruns(dir_, task, budget, nis, cD, method):
    return r[(r.dir == dir_) & (r.task == task) & (r.budget == budget) & (r.n_init_sim == nis) & (r.c_D == cD) & (r.method == method)]
PAIRS = [("ours_v2_beta1", "pbo_v2_beta1"), ("ours_v2_beta1", "pbo_eubo"), ("ours_v2_beta1", "bope"), ("ours_v2_beta1", "sim_design_composite_v2_beta1"),
         ("sim_design_composite_v2_beta1", "pbo_v2_beta1"), ("sim_design_composite_v2_beta1", "bope"), ("pbo_v2_beta1", "pbo_eubo"), ("pbo_v2_beta1", "bope"),
         ("ours_v2_beta1_exacth", "pbo_v2_beta1"), ("ours_v2_beta1_exacth", "ours_v2_beta1"), ("sim_design_composite_v2_beta1_exacth", "pbo_v2_beta1"),
         ("sim_design_composite_v2_beta1_exacth", "sim_design_composite_v2_beta1"), ("ours_v2_beta1_exacth", "sim_design_composite_v2_beta1_exacth"),
         ("ours_v2_beta1", "oracle")]
BASE = {"E2": "v2_E2_dim_NS0"}
def basedir(d):
    if d.startswith("v2_E2_dim_NS"): return "v2_E2_dim_NS0"
    if d.endswith("_NS10d"): return d[:-6]
    return d
comps = []   # (label, exp, task, budget, A cell, B cell)
for (exp, dir_, task, budget, nis, cD), x in r.groupby(CK):
    ms = set(x.method)
    for a, b in PAIRS:
        if a in ms and b in ms: comps.append((f"{a} - {b}", exp, task, budget, (dir_, nis, cD, a), (dir_, nis, cD, b)))
    bd = basedir(dir_)
    if bd != dir_:   # large-N_S arm against default-N_S arms of the same task and budget
        base = r[(r.dir == bd) & (r.task == task) & (r.budget == budget)]
        for a in ms:
            for b in ("pbo_v2_beta1", "pbo_eubo", a, "ours_v2_beta1_exacth") + (("bope",) if a != "bope" else ()):
                if b in set(base.method): comps.append((f"{a}[NS={nis}] - {b}[default]", exp, task, budget, (dir_, nis, cD, a), (bd, -1, 1.0, b)))
def paired_stats(dA, dB):
    n = len(dA); diff = dA - dB
    out = dict(n=n, mean=diff.mean(), se=se(diff), A_better=int((diff < 0).sum()), B_better=int((diff > 0).sum()), ties=int((diff == 0).sum()))
    out["t"] = out["mean"] / out["se"] if out["se"] and out["se"] > 0 else np.nan
    out["p_t"] = 2 * stats.t.sf(abs(out["t"]), n - 1) if np.isfinite(out["t"]) else np.nan
    try: out["p_wilcoxon"] = stats.wilcoxon(diff).pvalue if (diff != 0).any() else np.nan
    except Exception: out["p_wilcoxon"] = np.nan
    nz = out["A_better"] + out["B_better"]
    out["p_sign"] = stats.binomtest(out["A_better"], nz, 0.5).pvalue if nz > 0 else np.nan
    return out
prow, hprow = [], []
for label, exp, task, budget, A, B in comps:
    ra = cellruns(A[0], task, budget, A[1], A[2], A[3]); rb = cellruns(B[0], task, budget, B[1], B[2], B[3])
    common = sorted(set(ra.seed) & set(rb.seed))
    if not common: continue
    ca = cc[cc.rid.isin(ra[ra.seed.isin(common)].rid)].pivot(index="seed", columns="n_human", values="regret")
    cb = cc[cc.rid.isin(rb[rb.seed.isin(common)].rid)].pivot(index="seed", columns="n_human", values="regret")
    s = ra.s.iloc[0]
    base = dict(comparison=label, exp=exp, task=task, budget=budget, dirA=A[0], nisA=A[1], c_D=A[2], dirB=B[0], nisB=B[1], seeds=",".join(map(str, common)),
                nA_all=len(ra), nB_all=len(rb), s=s)
    for nh in sorted(set(ca.columns) & set(cb.columns)):
        st = paired_stats(ca[nh].loc[common].values, cb[nh].loc[common].values)
        st.update(base); st["n_human"] = nh; st["mean_s"] = st["mean"] / s; st["se_s"] = st["se"] / s if st["se"] == st["se"] else np.nan
        st["meanA"] = ca[nh].mean(); st["meanB"] = cb[nh].mean(); prow.append(st)
    ha = ht[ht.rid.isin(ra[ra.seed.isin(common)].rid)].set_index("seed").loc[common]; hb = ht[ht.rid.isin(rb[rb.seed.isin(common)].rid)].set_index("seed").loc[common]
    for col in ("hit1", "hit3", "sus1", "sus3"):
        xa = np.minimum(ha[col].values, budget); xb = np.minimum(hb[col].values, budget)
        st = paired_stats(xa, xb); st.update(base); st["metric"] = col
        st["medianA"] = np.median(np.where(np.isinf(ha[col].values), 1e9, ha[col].values)); st["medianB"] = np.median(np.where(np.isinf(hb[col].values), 1e9, hb[col].values))
        st["censA"] = int(np.isinf(ha[col].values).sum()); st["censB"] = int(np.isinf(hb[col].values).sum()); st["median_diff"] = np.median(xa - xb)
        # strictly comparable only: A earlier / B earlier with censoring respected (both censored = tie)
        hprow.append(st)
P = pd.DataFrame(prow); P.to_csv(O + "/paired.csv", index=False)
pd.DataFrame(hprow).to_csv(O + "/hitting_paired.csv", index=False)
# ---- E4: regret against cost-weighted effort E = N_O + c_D * N_D (regret of the last recommendation made within effort E; before first ckpt -> NaN)
e4 = cc[cc.exp == "E4"].copy(); e4["effort"] = e4.N_O + e4.c_D * e4.N_D
rows = []
for (task, cD), x in e4.groupby(["task", "c_D"]):
    for E in [cD * n for n in (10, 15, 20, 30, 40, 50, 60)]:
        per = {}
        for (m, seed), y in x.groupby(["method", "seed"]):
            y = y.sort_values("n_human"); ok = y[y.effort <= E + 1e-9]
            per[(m, seed)] = (ok.regret.iloc[-1] if len(ok) else np.nan, ok.n_human.iloc[-1] if len(ok) else 0, ok.N_O.iloc[-1] if len(ok) else 0)
        a = pd.Series({k[1]: v[0] for k, v in per.items() if k[0] == "ours_v2_beta1"}).sort_index(); b = pd.Series({k[1]: v[0] for k, v in per.items() if k[0] == "sim_design_composite_v2_beta1"}).sort_index()
        na = pd.Series({k[1]: v[1] for k, v in per.items() if k[0] == "ours_v2_beta1"}); no = pd.Series({k[1]: v[2] for k, v in per.items() if k[0] == "ours_v2_beta1"})
        common = sorted(set(a.dropna().index) & set(b.dropna().index)); st = paired_stats(a.loc[common].values, b.loc[common].values)
        s = x.s.iloc[0]
        st.update(dict(task=task, c_D=cD, effort=E, ours_mean=a.loc[common].mean(), ours_se=se(a.loc[common]), simd_mean=b.loc[common].mean(), simd_se=se(b.loc[common]),
                       ours_n_human=na.mean(), ours_N_O=no.mean(), s=s, mean_s=st["mean"] / s, se_s=st["se"] / s)); rows.append(st)
pd.DataFrame(rows).to_csv(O + "/e4_effort.csv", index=False)
print("cells:", len(fin), " paired rows:", len(P), " comparisons:", P.groupby(["comparison", "task", "budget", "dirA", "dirB"]).ngroups)
