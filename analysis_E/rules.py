"""Step 3-4: decision rules applied literally and with the reviewer's corrections; scans used for the direct answers.
Writes rules_output.txt and several CSVs (rule_*.csv, scan_*.csv)."""
import pandas as pd, numpy as np, os
from scipy import stats
O = os.path.dirname(os.path.abspath(__file__))
P = pd.read_csv(O + "/paired.csv"); cs = pd.read_csv(O + "/cell_stats.csv"); F = pd.read_csv(O + "/cell_summary.csv")
H = pd.read_csv(O + "/hitting.csv"); HP = pd.read_csv(O + "/hitting_paired.csv"); r = pd.read_csv(O + "/runs.csv")
out = []
def W(*a):
    s = " ".join(str(x) for x in a); out.append(s)
def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for i, k in enumerate(o):
        run = max(run, (m - i) * p[k]); adj[k] = min(1, run)
    return adj
OP = "ours_v2_beta1 - pbo_v2_beta1"; OB = "ours_v2_beta1 - bope"; XP = "ours_v2_beta1_exacth - pbo_v2_beta1"
def fmt(q): return f"{q['mean']:+.4f}±{q['se']:.4f} ({q['mean_s']:+.2f}±{q['se_s']:.2f} s) t={q['t']:+.2f} p={q['p_t']:.4f} wilc p={q['p_wilcoxon']:.4f} [{int(q['A_better'])}/{int(q['B_better'])}/{int(q['ties'])}] n={int(q['n'])}"
# ---------------- E1
W("=== E1 decision rule: 'on both E1 tasks, ours − PBO v2 < 0 with |mean| ≥ 2 SE at λ=0 or λ=1, and ours − BOPE < 0 at λ=1' ===")
e1 = P[(P.exp == "E1") & (P.n_human == 60)]
for cmp in (OP, OB, "ours_v2_beta1 - pbo_eubo", "ours_v2_beta1 - sim_design_composite_v2_beta1"):
    for _, q in e1[e1.comparison == cmp].iterrows(): W(f"  {cmp:48s} {q.task:42s} {fmt(q)}")
x = e1[e1.comparison == OP].copy(); x["pass2se"] = (x["mean"] < 0) & (x.t.abs() >= 2)
b = e1[(e1.comparison == OB) & e1.task.str.contains("lam=1")]
for prob in ("RE37", "RE33"):
    xx = x[x.task.str.startswith(prob)]; bb = b[b.task.str.startswith(prob)]
    lit = xx.pass2se.any() and (bb["mean"] < 0).all()
    l1 = xx[xx.task.str.contains("lam=1")]; cor = l1.pass2se.any() and (bb["mean"] < 0).all()
    # multiplicity: two chances per task -> Bonferroni on the two p-values (one-sided direction required)
    pm = min(1, 2 * xx[xx["mean"] < 0].p_t.min()) if (xx["mean"] < 0).any() else 1.0
    W(f"  {prob}: literal PASS={lit} | two-chance Bonferroni p={pm:.3f} (pass at 0.05: {pm < 0.05}) | screening-corrected (λ=1 only) PASS={cor} (t={l1.t.iloc[0]:+.2f}, p={l1.p_t.iloc[0]:.3f})")
# ---------------- E2
W("\n=== E2 decision rule: 'ours − PBO v2 negative by ≥ 2 SE at some (d, N_S) AND exact-h better than PBO v2' (regret at 60) ===")
e2 = P[(P.exp == "E2") & (P.n_human == 60)]
a = e2[(e2.comparison == OP) | (e2.comparison.str.startswith("ours_v2_beta1[NS") & e2.comparison.str.endswith("pbo_v2_beta1[default]"))].copy()
a["holm16"] = holm(a.p_t.values); a["bonf16"] = np.minimum(1, a.p_t * len(a))
W(f"  chances (task × d × N_S): {len(a)}")
for _, q in a.sort_values(["task", "nisA"]).iterrows(): W(f"  {q.task:42s} NS_init={int(q.nisA):4d} {fmt(q)} | Holm-16 p={q.holm16:.4f} Bonf-16 p={q.bonf16:.4f}")
xh = e2[e2.comparison == XP].copy(); xh["holm6"] = holm(xh.p_t.values)
W("  exact-h − PBO v2:")
for _, q in xh.iterrows(): W(f"  {q.task:42s} {fmt(q)} | Holm-6 p={q.holm6:.4f}")
a.to_csv(O + "/rule_E2.csv", index=False)
for prob in ("RE37", "RE33"):
    aa = a[a.task.str.startswith(prob)]; hh = xh[xh.task.str.startswith(prob)]
    W(f"  {prob}: literal: cells with ours−PBO ≤ −2 SE: {int(((aa['mean']<0)&(aa.t.abs()>=2)).sum())}/{len(aa)}; exact-h mean better in {int((hh['mean']<0).sum())}/{len(hh)} d, by ≥2 SE in {int(((hh['mean']<0)&(hh.t.abs()>=2)).sum())}/{len(hh)}"
      f" | after Holm over 16: cells with p<0.05: {int(((aa['mean']<0)&(aa.holm16<0.05)).sum())}; exact-h Holm-6 p<0.05: {int(((hh['mean']<0)&(hh.holm6<0.05)).sum())}")
# does N_S help: ours[NS] - ours[default], exact - ours
W("\n  more simulation: ours[NS] − ours[default] and exact-h − ours at 60 comparisons")
m = e2[e2.comparison.str.contains(r"ours_v2_beta1\[NS=\d+\] - ours_v2_beta1\[default\]") | (e2.comparison == "ours_v2_beta1_exacth - ours_v2_beta1")]
for _, q in m.sort_values(["task", "nisA"]).iterrows(): W(f"  {q.comparison:52s} {q.task:42s} {fmt(q)}")
W(f"  sign of the mean over these {len(m)} cells: negative in {int((m['mean']<0).sum())}; |t|≥2 in {int((m.t.abs()>=2).sum())}; smallest p={m.p_t.min():.4f} -> Holm p={holm(m.p_t.values).min():.3f}; mean of means {m.mean_s.mean():+.2f} s")
# ---------------- E5
W("\n=== E5 pre-registered predictions (0.1.10) ===")
e5 = P[P.exp == "E5"]; c5 = cs[cs.exp == "E5"]
ARMS = {"d_a=1 (bump[1], λ=2)": "bump[1] lam=2", "d_a=2 (bump[0,1], λ=2)": "bump[0,1] lam=2", "d_a=4 (λ=2)": "bump[0,1,2,3] lam=2", "d_a=4 (λ=1)": "bump[0,1,2,3] lam=1", "held-back (fails screening)": "held-back lam=1"}
DL = {4: "native", 10: "lift10", 20: "lift20", 50: "lift50"}
rows = []
for arm, key in ARMS.items():
    for d, dl in DL.items():
        task = f"RE37 {key} {dl} err=0.3"
        for nh in (60, 150):
            row = dict(arm=arm, d=d, n_human=nh)
            for nm, cmp in (("ours-pbo", OP), ("exacth-pbo", XP), ("exacth-ours", "ours_v2_beta1_exacth - ours_v2_beta1"), ("ours-eubo", "ours_v2_beta1 - pbo_eubo"), ("ours-simD", "ours_v2_beta1 - sim_design_composite_v2_beta1"), ("ours-bope", OB)):
                q = e5[(e5.task == task) & (e5.comparison == cmp) & (e5.n_human == nh)].iloc[0]
                row[nm + "_s"] = q.mean_s; row[nm + "_se"] = q.se_s; row[nm + "_t"] = q.t; row[nm + "_p"] = q.p_t; row[nm + "_wins"] = f"{int(q.A_better)}/{int(q.B_better)}"
            for meth, nm in (("ours_v2_beta1", "ours"), ("pbo_v2_beta1", "pbo"), ("pbo_eubo", "eubo"), ("ours_v2_beta1_exacth", "exacth"), ("bope", "bope")):
                q = c5[(c5.task == task) & (c5.method == meth) & (c5.n_human == nh) & (c5.n_init_sim == -1)].iloc[0]
                row[nm] = q.mean_s; row[nm + "_sem"] = q.se_s
            rows.append(row)
T = pd.DataFrame(rows); T.to_csv(O + "/rule_E5.csv", index=False)
W("P1a: regret (in s) by d — PBO grows? ours flat (within 2 SE of its d=4 value; Welch on the two cells, different tasks)?")
for arm in ARMS:
    for nh in (60, 150):
        t = T[(T.arm == arm) & (T.n_human == nh)].set_index("d")
        s = f"  {arm:28s} @{nh:3d}: ours " + " → ".join(f"{t.loc[d,'ours']:.2f}±{t.loc[d,'ours_sem']:.2f}" for d in DL) + " | PBO v2 " + " → ".join(f"{t.loc[d,'pbo']:.2f}±{t.loc[d,'pbo_sem']:.2f}" for d in DL) + " | PBO-EUBO " + " → ".join(f"{t.loc[d,'eubo']:.2f}" for d in DL)
        z = [(t.loc[d, "ours"] - t.loc[4, "ours"]) / np.hypot(t.loc[d, "ours_sem"], t.loc[4, "ours_sem"]) for d in (10, 20, 50)]
        W(s + " | ours vs its d=4 value, z at d=10/20/50: " + "/".join(f"{v:+.1f}" for v in z))
W("P1b + failure criterion: ours − PBO v2 (s units) at d=20, 50; exact-h − PBO v2")
for arm in ARMS:
    for d in (10, 20, 50):
        t = T[(T.arm == arm) & (T.d == d)].set_index("n_human")
        W(f"  {arm:28s} d={d:2d}: ours−PBO @60 {t.loc[60,'ours-pbo_s']:+.2f}±{t.loc[60,'ours-pbo_se']:.2f} (t={t.loc[60,'ours-pbo_t']:+.1f}, p={t.loc[60,'ours-pbo_p']:.3f}, {t.loc[60,'ours-pbo_wins']}) @150 {t.loc[150,'ours-pbo_s']:+.2f}±{t.loc[150,'ours-pbo_se']:.2f} (t={t.loc[150,'ours-pbo_t']:+.1f}, p={t.loc[150,'ours-pbo_p']:.3f}, {t.loc[150,'ours-pbo_wins']})"
          f" || exact-h−PBO @60 {t.loc[60,'exacth-pbo_s']:+.2f}±{t.loc[60,'exacth-pbo_se']:.2f} (t={t.loc[60,'exacth-pbo_t']:+.1f}) @150 {t.loc[150,'exacth-pbo_s']:+.2f}±{t.loc[150,'exacth-pbo_se']:.2f} (t={t.loc[150,'exacth-pbo_t']:+.1f})"
          f" || exact-h−ours @60 {t.loc[60,'exacth-ours_s']:+.2f}±{t.loc[60,'exacth-ours_se']:.2f} @150 {t.loc[150,'exacth-ours_s']:+.2f}±{t.loc[150,'exacth-ours_se']:.2f}")
core = T[T.arm.isin(list(ARMS)[:2]) & T.d.isin([20, 50])]
W(f"  P1b cells (d_a∈{{1,2}} × d∈{{20,50}} × budget∈{{60,150}}) = {len(core)}: ours−PBO ≤ −2 SE in {int(((core['ours-pbo_t']<=-2)).sum())}; Holm-8 p<0.05 in {int((holm(core['ours-pbo_p'].values)<0.05).sum())}; smallest p={core['ours-pbo_p'].min():.4f} (Holm {holm(core['ours-pbo_p'].values).min():.3f})")
W("    " + "; ".join(f"{a.split(' ')[0]} d={d} @{n}: t={t:+.1f} Holm p={h:.3f}" for a, d, n, t, h in zip(core.arm, core.d, core.n_human, core['ours-pbo_t'], holm(core['ours-pbo_p'].values))))
W(f"  exact-h−PBO on the same 8 cells: ≤ −2 SE in {int((core['exacth-pbo_t']<=-2).sum())}; Holm-8 p<0.05 in {int((holm(core['exacth-pbo_p'].values)<0.05).sum())}")
allE = T[T.d > 4]
W(f"  exact-h−PBO, all 30 lifted E5 cells (5 arms × 3 d × 2 budgets): mean<0 in {int((allE['exacth-pbo_s']<0).sum())}, ≤ −2 SE in {int((allE['exacth-pbo_t']<=-2).sum())}, ≥ +2 SE in {int((allE['exacth-pbo_t']>=2).sum())}; ours−PBO: mean<0 in {int((allE['ours-pbo_s']<0).sum())}, ≤ −2 SE in {int((allE['ours-pbo_t']<=-2).sum())}, ≥ +2 SE in {int((allE['ours-pbo_t']>=2).sum())}")
W(f"  P3 exact-h−ours, all 40 E5 cells: mean ≤ 0 in {int((T['exacth-ours_s']<=0).sum())}, ≤ −2 SE in {int((T['exacth-ours_t']<=-2).sum())}, ≥ +2 SE in {int((T['exacth-ours_t']>=2).sum())}; mean of means {T['exacth-ours_s'].mean():+.2f} s; lifted only: {allE['exacth-ours_s'].mean():+.2f} s")
W("P2: is the gap (ours − PBO v2) smaller at d_a=4 than at d_a∈{1,2} at λ=2?  per-seed gap, Welch between arms (different tasks, same seeds)")
runs = r[r.exp == "E5"]; ck = pd.read_csv(O + "/ckpt.csv").merge(runs[["rid", "seed", "method", "task_key", "a", "a_coords", "lam", "lift_d", "n_init_sim", "s"]], on="rid")
def gaps(a_coords, a, lam, d, nh):
    x = ck[(ck.a == a) & (ck.lam == lam) & (ck.lift_d == (0 if d == 4 else d)) & (ck.n_human == nh) & (ck.n_init_sim == -1)]
    if a == "bump": x = x[x.a_coords == a_coords]
    o = x[x.method == "ours_v2_beta1"].set_index("seed"); p = x[x.method == "pbo_v2_beta1"].set_index("seed")
    return ((o.regret - p.regret) / o.s).dropna().values
for d in (20, 50):
    for nh in (60, 150):
        g4 = gaps("[0, 1, 2, 3]", "bump", 2.0, d, nh); ghb = gaps(None, "held_back", 1.0, d, nh)
        for nm, ac in (("d_a=1", "[1]"), ("d_a=2", "[0, 1]")):
            g = gaps(ac, "bump", 2.0, d, nh); tt = stats.ttest_ind(g, g4, equal_var=False); t2 = stats.ttest_ind(g, ghb, equal_var=False)
            W(f"  d={d} @{nh}: gap {nm} {g.mean():+.2f} vs d_a=4(λ=2) {g4.mean():+.2f}: difference {g.mean()-g4.mean():+.2f} (Welch t={tt.statistic:+.2f}, p={tt.pvalue:.2f}) | vs held-back {ghb.mean():+.2f}: {g.mean()-ghb.mean():+.2f} (t={t2.statistic:+.2f}, p={t2.pvalue:.2f})")
# ---------------- scans
W("\n=== scan: ours − PBO v2, every cell and checkpoint (default N_S arms) ===")
sc = P[(P.comparison == OP)].copy()
sc["cellid"] = sc.exp + "|" + sc.task + "|" + sc.budget.astype(str) + "|" + sc.dirA
# drop duplicated runs: E4 has no PBO; E3 err=0.3 first 60 are the same runs as E1 lam=1 -> keep but flag
for exp, x in sc.groupby("exp"):
    W(f"  {exp}: cells {x.cellid.nunique()}, cell×checkpoint {len(x)}: ours better ≥2 SE in {int((x.t<=-2).sum())}, PBO better ≥2 SE in {int((x.t>=2).sum())}; at final budget: {int((x[x.n_human==x.budget].t<=-2).sum())} / {int((x[x.n_human==x.budget].t>=2).sum())} of {x.cellid.nunique()}")
W("  cells/checkpoints where PBO v2 is ahead by ≥ 2 SE:")
for _, q in sc[sc.t >= 2].iterrows(): W(f"    {q.exp} {q.task} b={q.budget} @{q.n_human}: {fmt(q)}")
sc.to_csv(O + "/scan_ours_vs_pbo.csv", index=False)
W("\n=== scan: ours − sim+design (outcome duels), every cell (final budget) ===")
sd = P[(P.comparison == "ours_v2_beta1 - sim_design_composite_v2_beta1")]
fin = sd[sd.n_human == sd.budget]
W(f"  cells {len(fin)}: ours better ≥2 SE in {int((fin.t<=-2).sum())}, sim+design better ≥2 SE in {int((fin.t>=2).sum())}; mean<0 in {int((fin['mean']<0).sum())}; all checkpoints: {int((sd.t<=-2).sum())} / {int((sd.t>=2).sum())} of {len(sd)}")
for _, q in fin[fin.t.abs() >= 2].iterrows(): W(f"    {q.exp} {q.dirA} {q.task} b={q.budget}: {fmt(q)}")
W(f"  smallest p at final: {fin.p_t.min():.4f} → Holm over {len(fin)} cells: {holm(fin.p_t.values).min():.3f}")
W("\n=== outcome duels asked by ours (N_O of budget), per experiment ===")
fo = F[F.method == "ours_v2_beta1"]
for (exp, b, cD), x in fo.groupby(["exp", "budget", "c_D"]): W(f"  {exp} budget {b} c_D={cD:g}: cells {len(x)}, mean N_O per cell from {x.N_O_mean.min():.1f} to {x.N_O_mean.max():.1f} (min run {x.N_O_min.min()}, max run {x.N_O_max.max()}); runs with zero outcome duels: {int(x.runs_zero_O.sum())}/{int(x.n.sum())}")
W("\n=== ours vs BOPE at final budget, by cost of ignoring a (cached floor, s) ===")
ob = P[(P.comparison == OB) & (P.n_human == P.budget) & (P.nisA == -1)].merge(cs[(cs.method == "bope")][["dir", "task", "budget", "n_human", "n_init_sim", "mean_s", "bope_floor_s", "best_corner_s"]].rename(columns={"dir": "dirA", "n_init_sim": "nisA", "mean_s": "bope_regret_s"}), on=["dirA", "task", "budget", "n_human", "nisA"])
ob = ob[ob.c_D == 1.0]
for _, q in ob.sort_values("bope_floor_s").iterrows():
    W(f"  {q.exp} {q.task:44s} b={q.budget:3d} floor {q.bope_floor_s:5.1f} s, BOPE regret {q.bope_regret_s:5.2f} s: ours−BOPE {q.mean_s:+6.2f}±{q.se_s:.2f} s (t={q.t:+.1f}) seeds ours/BOPE better {int(q.A_better)}/{int(q.B_better)} n={int(q.n)}; recovered {100*(-q.mean_s)/q.bope_regret_s if q.bope_regret_s>0 else float('nan'):.0f}% of BOPE's regret")
ob.to_csv(O + "/scan_ours_vs_bope.csv", index=False)
W("\n=== comparisons to reach regret ≤ 1 s / ≤ 3 s : ours vs PBO v2 (first hit; censored at budget; paired difference with censored = budget) ===")
hp = HP[(HP.comparison == OP)]
for _, q in hp[hp.metric.isin(["hit1", "hit3"])].sort_values(["exp", "task", "metric"]).iterrows():
    ma = "censored" if q.medianA > 1e8 else f"{q.medianA:.0f}"; mb = "censored" if q.medianB > 1e8 else f"{q.medianB:.0f}"
    W(f"  {q.exp} {q.task:44s} b={q.budget:3d} {q.metric}: median ours {ma} (cens {int(q.censA)}/{int(q.n)}) PBO {mb} (cens {int(q.censB)}/{int(q.n)}); paired diff {q['mean']:+.1f}±{q.se:.1f} comparisons (t={q.t:+.1f}), ours earlier/PBO earlier/tie {int(q.A_better)}/{int(q.B_better)}/{int(q.ties)}")
x = hp[hp.metric == "hit1"]; W(f"  ≤1 s: {len(x)} cells; ours earlier by ≥2 SE in {int((x.t<=-2).sum())}, PBO earlier by ≥2 SE in {int((x.t>=2).sum())}; mean of paired means {x['mean'].mean():+.1f} comparisons")
x = hp[hp.metric == "hit3"]; W(f"  ≤3 s: {len(x)} cells; ours earlier by ≥2 SE in {int((x.t<=-2).sum())}, PBO earlier by ≥2 SE in {int((x.t>=2).sum())}; mean of paired means {x['mean'].mean():+.1f} comparisons")
W("\n=== iteration-limit stops, E5 and E2 (share of optimiser starts; runs with ≥1 stop) ===")
r["d"] = np.where(r.lift_d > 0, r.lift_d, 4); r["lim"] = r.fit_limit / (r.fit_ok + r.fit_limit + r.fit_abnormal + r.fit_other).replace(0, np.nan)
for exp in ("E5", "E2"):
    x = r[(r.exp == exp)].groupby(["method", "d"]).agg(share=("lim", "mean"), runs=("fit_limit", lambda v: f"{int((v>0).sum())}/{len(v)}"))
    W(exp); W(x.assign(share=(100 * x.share).round(1)).unstack("d").to_string())
x = r[r.exp.isin(["E1", "E3", "E4"])]; W(f"E1/E3/E4: total limit stops {int(x.fit_limit.sum())} in {int((x.fit_limit>0).sum())} runs of {len(x)}")
open(O + "/rules_output.txt", "w").write("\n".join(out)); print("\n".join(out))
