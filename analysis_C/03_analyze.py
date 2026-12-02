#!/usr/bin/env python
"""C1 constraints confirmation: all tables. Reads runs.csv / checkpoints.csv / optimum_check.json (01, 02).

Scoring. u_ref per hidden task = max(cached optimum of the MAIN key, cached optima of the variant keys, best feasible U
in any log, analyst's own optimum search). Regret = (u_ref - U_c(x_rec)) / s, with U_c recomputed from the
re-evaluated U, feasibility and violation. Two penalties are reported for the margin-20 runs: the run's own step
(Delta_20, the protocol's definition for that setting) and the main setting's step (Delta_5, a common yardstick).
Grouping: full task key x method x human setting; tasks are never pooled.

Outputs: table_main.csv, table_refs.csv, paired.csv, h1.csv, sensitivity.csv, curves.csv, tables.md
"""
import json
import os

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

OUT = os.path.dirname(os.path.abspath(__file__))
R = pd.read_csv(f"{OUT}/runs.csv")
C = pd.read_csv(f"{OUT}/checkpoints.csv")
oc = json.load(open(f"{OUT}/optimum_check.json"))
bl = json.load(open(f"{OUT}/best_feasible.json"))
TASKS = ["CRE23", "CRE31", "CRE32", "CRE24"]  # by feasible fraction, descending
EVAL = ["CRE31", "CRE32", "CRE24"]
FF = {p: R[R.problem == p].feasible_fraction.iloc[0] for p in TASKS}
METH = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "ours_v2_beta1_noverify", "ours_v2_beta1_nocon", "bope", "pbo_v2_beta1", "pbo_eubo",
        "pbo_v2_beta1_feasoracle", "oracle"]
md = []


def W(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    md.append(s)


def mse(v):
    v = np.asarray(v, float)
    v = v[~np.isnan(v)]
    if len(v) == 0:
        return np.nan, np.nan
    return v.mean(), (v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan)


def f(v, n=2):
    m, se = mse(v)
    return "–" if np.isnan(m) else f"{m:.{n}f} ± {se:.{n}f}"


# ------------------------------------------------------------------ reference optimum and rescoring
uref, dmain = {}, {}
W("## A. Optimum used for scoring\n")
W("| task | cached u_opt (main key) | cached u_opt (margin-20 / U-only keys) | best feasible U in any of the 840 logs | analyst's search (02_optimum_check.py) | u_ref used | shift applied to logged regrets: main / variants (s) |")
W("| --- | --- | --- | --- | --- | --- | --- |")
for p in TASKS:
    g = R[R.problem == p]
    hid = g.hidden.iloc[0]
    s = g.s.iloc[0]
    um = g[g.setting == "main"].u_opt.iloc[0]
    uv = sorted(g[g.setting != "main"].u_opt.unique())
    uref[p] = max([um, *uv, bl[hid]["U"], oc[hid]["analyst_best_feasible_U"]])
    dmain[p] = g[g.setting == "main"].pen_delta.iloc[0]
    W(f"| {p} | {um:.9f} | {', '.join(f'{u:.9f}' for u in uv)} | {bl[hid]['U']:.9f} ({(bl[hid]['U'] - um) / s:+.4f} s) | {oc[hid]['analyst_best_feasible_U']:.9f} "
      f"({(oc[hid]['analyst_best_feasible_U'] - um) / s:+.5f} s) | {uref[p]:.9f} | {(uref[p] - um) / s:+.4f} / {', '.join(f'{(uref[p] - u) / s:+.4f}' for u in uv)} |")
C["u_ref"] = C.problem.map(uref)
C["d_main"] = C.problem.map(dmain)
pen = lambda D: np.where(C.feasible, 0.0, D * (1 + C.violation / (C.violation + C.v_med)))  # noqa: E731
C["reg"] = (C.u_ref - (C.U - pen(C.pen_delta))) / C.s  # run's own penalty step
C["reg5"] = (C.u_ref - (C.U - pen(C.d_main))) / C.s  # main setting's penalty step (common yardstick)
C["regfeas"] = np.where(C.feasible, (C.u_ref - C.U) / C.s, np.nan)
C["raw_gap"] = (C.u_ref - C.U) / C.s  # u_ref - U (unpenalised)
W(f"\nSmallest rescored regret in any run and checkpoint: {C.reg.min():+.5f} s. Negative values: {(C.reg < 0).sum()}.\n")
C.to_csv(f"{OUT}/checkpoints_rescored.csv", index=False)


def cell(p, m, setting="main"):
    return C[(C.problem == p) & (C.method == m) & (C.setting == setting)]


def at(p, m, n, setting="main", col="reg"):
    c = cell(p, m, setting)
    return c[c.n_human == n].set_index("seed")[col].sort_index()


def paired(a, b):
    """a, b: Series indexed by seed. Returns dict (difference a - b; negative = a better)."""
    idx = a.index.intersection(b.index)
    d = (a[idx] - b[idx]).values
    m, se = mse(d)
    try:
        pw = wilcoxon(d, alternative="two-sided", zero_method="wilcox").pvalue if np.any(d != 0) else 1.0
    except ValueError:
        pw = np.nan
    return dict(n=len(d), mean=m, se=se, z=m / se if se and se > 0 else np.nan, a_better=int((d < 0).sum()), b_better=int((d > 0).sum()), ties=int((d == 0).sum()),
                median=float(np.median(d)), wilcoxon_p=pw)


def pf(r):
    return f"{r['mean']:+.2f} ± {r['se']:.2f} ({r['z']:+.1f} SE; {r['a_better']}/{r['b_better']}; p={r['wilcoxon_p']:.2g})"


def holm(ps):
    ps = np.asarray(ps, float)
    o = np.argsort(ps)
    adj = np.empty(len(ps))
    run = 0.0
    for k, i in enumerate(o):
        run = max(run, (len(ps) - k) * ps[i])
        adj[i] = min(1.0, run)
    return adj


# ------------------------------------------------------------------ B. per task and method
rows, refs = [], []
W("## B. Per task and method (main setting: penalised human, margin 5 s; 15 seeds 0–14 in every cell)\n")
W("Regret under U_c in units of s, mean ± SE over 15 seeds (median). inf@n = share of the 15 recommendations at n comparisons that are infeasible. "
  "'first feasible' = first checkpoint (grid of 5) with a feasible recommendation, median over seeds [number of seeds with none by 60]. "
  "'feasible from' = checkpoint after which every recommendation stayed feasible. Design-duel share = design duels with at least one infeasible design / design duels, pooled over seeds.\n")
for p in TASKS:
    g = R[(R.problem == p) & (R.setting == "main")]
    s = g.s.iloc[0]
    shift = (uref[p] - g.u_opt.iloc[0]) / s
    rf = dict(task=p, feasible_fraction=FF[p], s=s, delta_s=g.pen_delta.iloc[0] / s, constraint_gain_s=g.constraint_gain.iloc[0] / s,
              bope_floor_s=g.bope_floor.iloc[0] / s + shift, best_feasible_corner_s=(g.best_feasible_corner.iloc[0] / s + shift) if pd.notna(g.best_feasible_corner.iloc[0]) else np.nan,
              random_feasible_60_s=g.random_feasible_60.iloc[0] / s + shift, random_120_s=g.random_120.iloc[0] / s + shift)
    refs.append(rf)
    W(f"### {p}{' (DEVELOPMENT task)' if p == 'CRE23' else ''} — feasible fraction {100 * FF[p]:.2f} %, s = {s:.4g}, Δ = {rf['delta_s']:.1f} s, constraint gain {rf['constraint_gain_s']:.1f} s\n")
    W(f"References (regret, s): BOPE floor {rf['bope_floor_s']:.1f}; best feasible corner {'none feasible' if np.isnan(rf['best_feasible_corner_s']) else format(rf['best_feasible_corner_s'], '.1f')}; "
      f"best of 60 random feasible designs {rf['random_feasible_60_s']:.1f}; best of 120 random designs under U_c {rf['random_120_s']:.1f}.\n")
    W("| method | regret@20 | regret@40 | regret@60 | inf@20 / @40 / @60 | inf. over 12 checkpoints | feasible-regret@60 (n feasible) | first feasible (median) [never] | feasible from (median) [not at 60] | design duels w. infeasible design (≤20 / 21–40 / 41–60 / all) | outcome duels (n; share w. infeasible design behind) | simulations: total (init / search / verify / other); share feasible |")
    W("|" + " --- |" * 12)
    for m in METH:
        c = cell(p, m)
        r = g[g.method == m]
        reg = {n: at(p, m, n) for n in (20, 40, 60)}
        inf = {n: 1 - c[c.n_human == n].feasible.mean() for n in (20, 40, 60)}
        rfs = at(p, m, 60, col="regfeas").dropna()
        dd = lambda a: (f"{r[a + '_inf'].sum() / r[a].sum():.2f}" if r[a].sum() else "–")  # noqa: E731
        ddall = r.n_design_duels_infeasible.sum() / r.n_design_duels.sum() if r.n_design_duels.sum() else np.nan
        other = r.sims.mean() - r.sims_init.mean() - r.feas_search.mean() - r.feas_verify.mean()
        row = dict(task=p, method=m, n_seeds=len(r), feasible_fraction=FF[p])
        for n in (20, 40, 60):
            row[f"regret{n}_mean"], row[f"regret{n}_se"] = mse(reg[n])
            row[f"regret{n}_median"] = float(np.median(reg[n]))
            row[f"infeasible_rec{n}"] = inf[n]
        row.update(infeasible_rec_all=1 - c.feasible.mean(), feasible_regret60_mean=mse(rfs)[0], feasible_regret60_se=mse(rfs)[1], n_feasible60=len(rfs),
                   first_feasible_median=r.first_feasible_rec.fillna(99).median(), n_never_feasible=int(r.first_feasible_rec.isna().sum()),
                   feasible_from_median=r.feasible_from.fillna(99).median(), n_not_feasible_at60=int(r.feasible_from.isna().sum()),
                   dd_share_all=ddall, dd_share_le20=r.dd_le20_inf.sum() / max(r.dd_le20.sum(), 1) if r.dd_le20.sum() else np.nan,
                   dd_share_41_60=r.dd_41_60_inf.sum() / r.dd_41_60.sum() if r.dd_41_60.sum() else np.nan,
                   dd_share_seed_mean=mse(r.n_design_duels_infeasible / r.n_design_duels.replace(0, np.nan))[0],
                   dd_share_seed_se=mse(r.n_design_duels_infeasible / r.n_design_duels.replace(0, np.nan))[1],
                   n_design_duels=r.n_design_duels.mean(), n_outcome_duels=r.n_outcome_duels.mean(),
                   od_share=r.n_outcome_duels_infeasible.sum() / r.n_outcome_duels.sum() if r.n_outcome_duels.sum() else np.nan,
                   sims=r.sims.mean(), sims_init=r.sims_init.mean(), sims_search=r.feas_search.mean(), sims_verify=r.feas_verify.mean(), sims_other=other,
                   sims_feasible_share=r.sims_feasible.sum() / r.sims.sum() if r.sims.sum() else np.nan, wall_s=r.wall_s.mean())
        rows.append(row)
        med = lambda v: ("none" if v == 99 else f"{v:.0f}")  # noqa: E731
        W(f"| {m} | {f(reg[20])} ({np.median(reg[20]):.2f}) | {f(reg[40])} ({np.median(reg[40]):.2f}) | {f(reg[60])} ({np.median(reg[60]):.2f}) | "
          f"{inf[20]:.2f} / {inf[40]:.2f} / {inf[60]:.2f} | {row['infeasible_rec_all']:.2f} | {f(rfs) if len(rfs) else '–'} ({len(rfs)}) | "
          f"{med(row['first_feasible_median'])} [{row['n_never_feasible']}] | {med(row['feasible_from_median'])} [{row['n_not_feasible_at60']}] | "
          f"{dd('dd_le20')} / {dd('dd_21_40')} / {dd('dd_41_60')} / {'–' if np.isnan(ddall) else format(ddall, '.2f')} | "
          f"{r.n_outcome_duels.mean():.1f}; {'–' if np.isnan(row['od_share']) else format(row['od_share'], '.2f')} | "
          f"{r.sims.mean():.1f} ({r.sims_init.mean():.0f} / {r.feas_search.mean():.1f} / {r.feas_verify.mean():.1f} / {other:.1f}); {'–' if np.isnan(row['sims_feasible_share']) else format(row['sims_feasible_share'], '.2f')} |")
    W("")
T = pd.DataFrame(rows)
T.to_csv(f"{OUT}/table_main.csv", index=False)
RF = pd.DataFrame(refs)
RF.to_csv(f"{OUT}/table_refs.csv", index=False)
cur = C.groupby(["setting", "problem", "method", "n_human"]).agg(mean=("reg", "mean"), se=("reg", lambda v: v.std(ddof=1) / np.sqrt(len(v))), median=("reg", "median"),
                                                                   n=("reg", "size"), infeasible=("feasible", lambda v: 1 - v.mean()), mean_reg5=("reg5", "mean")).reset_index()
cur.to_csv(f"{OUT}/curves.csv", index=False)

# ------------------------------------------------------------------ C. H1
W("## C. H1 applied literally (final regret at 60 comparisons; paired on the 15 equal seeds; difference = ours − other, negative = ours better)\n")
W("Cell format: mean difference ± SE (difference / SE; seeds favouring ours / favouring the other; two-sided Wilcoxon signed-rank p).\n")
prs, h1 = [], []
ours = "ours_v2_beta1"
for p in TASKS:
    o = at(p, ours, 60)
    mp = {m: at(p, m, 60).mean() for m in ("pbo_v2_beta1", "pbo_eubo")}
    bp = min(mp, key=mp.get)
    for other in ["pbo_v2_beta1", "pbo_eubo", "bope", "pbo_v2_beta1_feasoracle", "sim_design_composite_v2_beta1", "ours_v2_beta1_nocon", "ours_v2_beta1_noverify", "oracle"]:
        for n in (20, 40, 60):
            prs.append(dict(task=p, a=ours, b=other, n_human=n, **paired(at(p, ours, n), at(p, other, n))))
    for a_, b_ in [("pbo_v2_beta1_feasoracle", "pbo_v2_beta1"), ("pbo_v2_beta1_feasoracle", "pbo_eubo"), ("sim_design_composite_v2_beta1", "pbo_v2_beta1"),
                   ("sim_design_composite_v2_beta1", "bope"), ("sim_design_composite_v2_beta1", "pbo_v2_beta1_feasoracle"), ("bope", "pbo_v2_beta1"), ("bope", "pbo_eubo"),
                   ("ours_v2_beta1_nocon", "pbo_v2_beta1"), ("ours_v2_beta1_nocon", "bope"), ("pbo_v2_beta1", "pbo_eubo"), ("ours_v2_beta1_noverify", "ours_v2_beta1_nocon")]:
        for n in (20, 40, 60):
            prs.append(dict(task=p, a=a_, b=b_, n_human=n, **paired(at(p, a_, n), at(p, b_, n))))
    rp, rb = paired(o, at(p, bp, 60)), paired(o, at(p, "bope", 60))
    h1.append(dict(task=p, feasible_fraction=FF[p], best_pbo=bp, ours_regret=o.mean(), best_pbo_regret=mp[bp], bope_regret=at(p, "bope", 60).mean(),
                   **{f"vsPBO_{k}": v for k, v in rp.items()}, **{f"vsBOPE_{k}": v for k, v in rb.items()}))
PR = pd.DataFrame(prs)
H = pd.DataFrame(h1)
ev = H.task.isin(EVAL)
# both legs are needed (intersection-union test): p = max of the two p-values if both differences favour ours, else 1
H["p_both"] = np.where((H.vsPBO_mean < 0) & (H.vsBOPE_mean < 0), np.maximum(H.vsPBO_wilcoxon_p, H.vsBOPE_wilcoxon_p), 1.0)
H.loc[ev, "p_both_holm3"] = holm(H.loc[ev, "p_both"].values)
H.loc[ev, "vsPBO_p_holm3"] = holm(H.loc[ev, "vsPBO_wilcoxon_p"].values)
H.loc[ev, "vsBOPE_p_holm3"] = holm(H.loc[ev, "vsBOPE_wilcoxon_p"].values)
six = holm(np.concatenate([H.loc[ev, "vsPBO_wilcoxon_p"].values, H.loc[ev, "vsBOPE_wilcoxon_p"].values]))
H.loc[ev, "vsPBO_p_holm6"], H.loc[ev, "vsBOPE_p_holm6"] = six[:3], six[3:]


def verdict(r):
    a = r.vsPBO_mean <= -2 * r.vsPBO_se
    b = r.vsBOPE_mean <= -2 * r.vsBOPE_se
    if a and b:
        return "supported (both legs ≤ −2 SE)"
    if not a:
        return "NOT supported (PBO leg within 2 SE of zero or positive" + ("; BOPE leg holds)" if b else "; BOPE leg fails too)")
    return "PBO leg holds, BOPE leg fails: H1 not supported as stated"


H["verdict_protocol_2se"] = H.apply(verdict, axis=1)
H.to_csv(f"{OUT}/h1.csv", index=False)
PR.to_csv(f"{OUT}/paired.csv", index=False)
W("| task | feasible | ours | better PBO variant (by mean) | BOPE | ours − better PBO | ours − BOPE | Holm p over the 3 evaluation tasks: PBO leg / BOPE leg / both legs (max p) | Holm p over all 6 leg tests: PBO / BOPE | verdict by protocol 0.6 (≤ −2 SE on both) |")
W("|" + " --- |" * 10)
for _, r in H.iterrows():
    rp = {k[6:]: r[k] for k in r.index if k.startswith("vsPBO_")}
    rb = {k[7:]: r[k] for k in r.index if k.startswith("vsBOPE_")}
    dev = r.task == "CRE23"
    hp = "development task, outside the family" if dev else f"{r.vsPBO_p_holm3:.2g} / {r.vsBOPE_p_holm3:.2g} / {r.p_both_holm3:.2g}"
    h6 = "–" if dev else f"{r.vsPBO_p_holm6:.2g} / {r.vsBOPE_p_holm6:.2g}"
    W(f"| {r.task}{' (dev.)' if dev else ''} | {100 * r.feasible_fraction:.2f} % | {r.ours_regret:.2f} | {r.best_pbo} {r.best_pbo_regret:.2f} | {r.bope_regret:.2f} | {pf(rp)} | {pf(rb)} | {hp} | {h6} | {r.verdict_protocol_2se} |")
W("\nAgainst each PBO variant separately and at earlier checkpoints (ours − other):\n")
W("| task | other | @20 | @40 | @60 |")
W("| --- | --- | --- | --- | --- |")
for p in TASKS:
    for other in ("pbo_v2_beta1", "pbo_eubo", "bope"):
        q = PR[(PR.task == p) & (PR.a == ours) & (PR.b == other)].set_index("n_human")
        W(f"| {p} | {other} | {pf(q.loc[20])} | {pf(q.loc[40])} | {pf(q.loc[60])} |")

# regime
W("\n## D. Regime prediction (gap ours − PBO against the feasible fraction)\n")
W("| task | feasible | ours − better PBO @60 | ours − pbo_v2_beta1 @60 | ours − pbo_eubo @60 | ours − pbo_v2_beta1 @20 | ours − pbo_v2_beta1 @40 |")
W("|" + " --- |" * 7)
for p in TASKS:
    q = lambda b, n: PR[(PR.task == p) & (PR.a == ours) & (PR.b == b) & (PR.n_human == n)].iloc[0]  # noqa: E731
    bp = H[H.task == p].best_pbo.iloc[0]
    W(f"| {p} | {100 * FF[p]:.2f} % | {pf(q(bp, 60))} | {pf(q('pbo_v2_beta1', 60))} | {pf(q('pbo_eubo', 60))} | {pf(q('pbo_v2_beta1', 20))} | {pf(q('pbo_v2_beta1', 40))} |")

# ------------------------------------------------------------------ E. attribution
W("\n## E. Attribution (paired, 15 seeds; first − second; negative = first better)\n")
W("| task | ours − PBO+feasibility oracle | ours − sim+design (no outcome duels) | ours − nocon | ours − noverify | feas.-oracle PBO − pbo_v2 | sim+design − pbo_v2 | share of the pbo_v2→ours gap closed by the feasibility oracle | nocon − pbo_v2 |")
W("|" + " --- |" * 9)
for p in TASKS:
    q = lambda a, b, n=60: PR[(PR.task == p) & (PR.a == a) & (PR.b == b) & (PR.n_human == n)].iloc[0]  # noqa: E731
    gap = at(p, "pbo_v2_beta1", 60).mean() - at(p, ours, 60).mean()
    closed = (at(p, "pbo_v2_beta1", 60).mean() - at(p, "pbo_v2_beta1_feasoracle", 60).mean()) / gap
    W(f"| {p} | {pf(q(ours, 'pbo_v2_beta1_feasoracle'))} | {pf(q(ours, 'sim_design_composite_v2_beta1'))} | {pf(q(ours, 'ours_v2_beta1_nocon'))} | {pf(q(ours, 'ours_v2_beta1_noverify'))} | "
      f"{pf(q('pbo_v2_beta1_feasoracle', 'pbo_v2_beta1'))} | {pf(q('sim_design_composite_v2_beta1', 'pbo_v2_beta1'))} | {100 * closed:.0f} % (gap {gap:.2f} s) | {pf(q('ours_v2_beta1_nocon', 'pbo_v2_beta1'))} |")
W("\nSame at 20 and 40 comparisons (ours − other):\n")
W("| task | other | @20 | @40 |")
W("| --- | --- | --- | --- |")
for p in TASKS:
    for other in ("pbo_v2_beta1_feasoracle", "sim_design_composite_v2_beta1", "ours_v2_beta1_nocon", "ours_v2_beta1_noverify"):
        q = PR[(PR.task == p) & (PR.a == ours) & (PR.b == other)].set_index("n_human")
        W(f"| {p} | {other} | {pf(q.loc[20])} | {pf(q.loc[40])} |")
W("\nBOPE in detail (is its deficit the unmeasured part?). 'floor' = regret of the feasible maximiser of g∘h (what a method blind to a converges to).\n")
W("| task | BOPE floor | BOPE regret@60 | BOPE infeasible@60 | BOPE feasible-regret@60 (n) | BOPE − floor | ours − BOPE | sim+design − BOPE | nocon − BOPE | feas.-oracle PBO (no outcome model) − BOPE: see paired.csv | ours outcome duels / 60 |")
W("|" + " --- |" * 11)
for p in TASKS:
    q = lambda a, b, n=60: PR[(PR.task == p) & (PR.a == a) & (PR.b == b) & (PR.n_human == n)].iloc[0]  # noqa: E731
    b60 = at(p, "bope", 60)
    fl = RF[RF.task == p].bope_floor_s.iloc[0]
    bf = at(p, "bope", 60, col="regfeas").dropna()
    W(f"| {p} | {fl:.1f} | {f(b60)} ({np.median(b60):.2f}) | {T[(T.task == p) & (T.method == 'bope')].infeasible_rec60.iloc[0]:.2f} | {f(bf)} ({len(bf)}) | {f(b60 - fl)} | "
      f"{pf(q(ours, 'bope'))} | {pf(q('sim_design_composite_v2_beta1', 'bope'))} | {pf(q('ours_v2_beta1_nocon', 'bope'))} | | {T[(T.task == p) & (T.method == ours)].n_outcome_duels.iloc[0]:.1f} |")

# boundary / exact hits
W("\nRecommendations at 60 comparisons that sit on the cube boundary (coordinates within 1e-3 of 0 or 1) and exact hits (regret < 0.05 s):\n")
W("| task | optimum coords on boundary | method | mean # boundary coords of x_rec | runs with regret < 0.05 s | runs with regret < 1 s |")
W("|" + " --- |" * 6)
for p in TASKS:
    hid = R[R.problem == p].hidden.iloc[0]
    d = len(oc[hid]["x_cached"])
    for m in METH:
        c = cell(p, m)
        c = c[c.n_human == 60]
        W(f"| {p} | {oc[hid]['n_coords_on_boundary_cached']} of {d} | {m} | {c.on_boundary.mean():.1f} | {(c.reg < 0.05).sum()}/15 | {(c.reg < 1).sum()}/15 |")

# ------------------------------------------------------------------ F. sensitivity to the human model
W("\n## F. Sensitivity to the human model\n")
W("Regret under the run's own penalty step ('own Δ') and under the main setting's step ('Δ₅', common yardstick; identical for feasible recommendations). "
  "Differences between settings are unpaired (different task keys): difference of means ± SE of the difference (Welch).\n")
W("| task | method | setting | Δ / s | regret@60 own Δ | regret@60 Δ₅ | median (Δ₅) | regret@20 Δ₅ | regret@40 Δ₅ | inf@20 / @40 / @60 | feasible-regret@60 (n) | design duels w. infeasible | setting − main, regret@60 Δ₅ (Welch) |")
W("|" + " --- |" * 13)
sens = []
for p in TASKS:
    for m in ("pbo_v2_beta1", "pbo_eubo", ours):
        base = at(p, m, 60, "main", "reg5")
        for st in ("main", "margin20", "uonly"):
            c = cell(p, m, st)
            if not len(c):
                continue
            r = R[(R.problem == p) & (R.method == m) & (R.setting == st)]
            a60, o60 = at(p, m, 60, st, "reg5"), at(p, m, 60, st, "reg")
            rfs = at(p, m, 60, st, "regfeas").dropna()
            inf = [1 - c[c.n_human == n].feasible.mean() for n in (20, 40, 60)]
            dd = r.n_design_duels_infeasible.sum() / r.n_design_duels.sum()
            dm = a60.mean() - base.mean()
            dse = np.sqrt(a60.var(ddof=1) / len(a60) + base.var(ddof=1) / len(base))
            sens.append(dict(task=p, method=m, setting=st, delta_s=r.pen_delta.iloc[0] / r.s.iloc[0], regret60_own_mean=o60.mean(), regret60_own_se=mse(o60)[1],
                             regret60_d5_mean=a60.mean(), regret60_d5_se=mse(a60)[1], regret60_d5_median=a60.median(), regret20_d5_mean=at(p, m, 20, st, "reg5").mean(),
                             regret40_d5_mean=at(p, m, 40, st, "reg5").mean(), inf20=inf[0], inf40=inf[1], inf60=inf[2], feasible_regret60=mse(rfs)[0], n_feasible60=len(rfs),
                             dd_share=dd, diff_vs_main=dm, diff_vs_main_se=dse))
            W(f"| {p} | {m} | {st} | {r.pen_delta.iloc[0] / r.s.iloc[0]:.1f} | {f(o60)} | {f(a60)} | {a60.median():.2f} | {f(at(p, m, 20, st, 'reg5'))} | {f(at(p, m, 40, st, 'reg5'))} | "
              f"{inf[0]:.2f} / {inf[1]:.2f} / {inf[2]:.2f} | {f(rfs) if len(rfs) else '–'} ({len(rfs)}) | {dd:.2f} | {'' if st == 'main' else f'{dm:+.2f} ± {dse:.2f}'} |")
pd.DataFrame(sens).to_csv(f"{OUT}/sensitivity.csv", index=False)
W("\nH1's PBO leg re-applied inside the margin-20 setting (ours, pbo_v2, pbo_eubo all run there; paired on seeds; regret under own Δ₂₀ and under Δ₅):\n")
W("| task | better PBO (by mean, own Δ) | ours − better PBO, own Δ₂₀ | ours − better PBO, Δ₅ yardstick | ours − pbo_v2 (Δ₅) | ours − pbo_eubo (Δ₅) |")
W("|" + " --- |" * 6)
m20 = []
for p in TASKS:
    mp = {m: at(p, m, 60, "margin20").mean() for m in ("pbo_v2_beta1", "pbo_eubo")}
    bp = min(mp, key=mp.get)
    a_ = paired(at(p, ours, 60, "margin20"), at(p, bp, 60, "margin20"))
    b_ = paired(at(p, ours, 60, "margin20", "reg5"), at(p, bp, 60, "margin20", "reg5"))
    c_ = paired(at(p, ours, 60, "margin20", "reg5"), at(p, "pbo_v2_beta1", 60, "margin20", "reg5"))
    d_ = paired(at(p, ours, 60, "margin20", "reg5"), at(p, "pbo_eubo", 60, "margin20", "reg5"))
    m20.append(dict(task=p, best_pbo=bp, **{f"own_{k}": v for k, v in a_.items()}, **{f"d5_{k}": v for k, v in b_.items()}))
    W(f"| {p} | {bp} | {pf(a_)} | {pf(b_)} | {pf(c_)} | {pf(d_)} |")
pd.DataFrame(m20).to_csv(f"{OUT}/h1_margin20.csv", index=False)
W("\nU-only human: PBO (uonly) against ours (main setting), unpaired difference of means at 60 (ours − PBO; Welch SE), and against PBO in the main setting:\n")
W("| task | method | ours(main) − PBO(U-only) | PBO(U-only) − PBO(main) |")
W("| --- | --- | --- | --- |")
for p in TASKS:
    o = at(p, ours, 60)
    for m in ("pbo_v2_beta1", "pbo_eubo"):
        u, b = at(p, m, 60, "uonly"), at(p, m, 60)
        w = lambda x, y: f"{x.mean() - y.mean():+.2f} ± {np.sqrt(x.var(ddof=1) / len(x) + y.var(ddof=1) / len(y)):.2f}"  # noqa: E731
        W(f"| {p} | {m} | {w(o, u)} | {w(u, b)} |")
open(f"{OUT}/tables.md", "w").write("\n".join(md) + "\n")
