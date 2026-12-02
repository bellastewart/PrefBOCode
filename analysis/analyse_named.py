#!/usr/bin/env python
"""Independent analysis of the named baselines (Theiner et al. AR1, BOAP) against their pre-registration
(notes/32 section 7 = NAMED_LEDGER entry 3).  Reads result JSONs directly (no summarize_v2 / compact_tables / cost_table).

    python analysis/analyse_named.py  > analysis/analyse_named.out

Outputs (analysis/named_out/): runs.csv (one row per run, all arms used), reconcile.txt, native_task.csv,
native_problem.csv, heldout_cell.csv, heldout_paired.csv, acceptance.csv.
Regret unit: s (noise scale), = raw regret / noise_scale_s.  'ours' = ours_v2_beta1 on native tasks (suite_breadth),
ours_v3_knownS on held-out cells (v5_heldout_knownS), as pre-registered.
"""
import glob, json, os, re, shlex, sys
from collections import Counter, defaultdict
import numpy as np
import pandas as pd
from scipy import stats

R = "/pscratch/sd/i/istewart/prefbo_runs"
P = "/global/u2/i/istewart/prefBO"
OUT = f"{P}/analysis/named_out"
os.makedirs(OUT, exist_ok=True)
TASKS = {"native": f"{P}/baselines/tasks_named/N_native.tasks",
         "heldout_boap": f"{P}/baselines/tasks_named/N_heldout.tasks",
         "heldout_theiner": f"{P}/baselines/tasks_named/N_heldout_theiner_FAILED_ACCEPTANCE.tasks"}
NAMED_NAT = ["theiner_ar1_lin", "theiner_ar1_trueg", "boap_lin", "boap_trueg"]
NAMED_HO = ["theiner_ar1_lin", "theiner_ar1_trueg", "theiner_ar1_knownS_lin", "theiner_ar1_knownS_trueg",
            "boap_lin", "boap_trueg", "boap_knownS_lin", "boap_knownS_trueg"]
COMP_NAT = {"suite_breadth": ["ours_v2_beta1", "pbo_v2_beta1", "bope", "pbo_eubo"]}
COMP_HO = {"v5_heldout_knownS": ["ours_v3_knownS", "pbo_v3_knownS", "bope", "sim_design_composite_v3_knownS", "ours_v3"],
           "v5_heldout_knownS_baselines": ["residual_two_phase_lin", "residual_two_phase_trueg"],
           "v5_K7_residual_knownS": ["residual_two_phase_lin_knownS", "residual_two_phase_trueg_knownS"]}
FNRE = re.compile(r"^(?P<short>.+?)__(?P<method>[A-Za-z0-9_]+)__b(?P<b>\d+)__s(?P<seed>\d+)\.json$")


def p(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- task lines
def parse_line(l):
    t = shlex.split(l)
    d, k = {}, None
    for tok in t:
        if tok.startswith("--"):
            k = tok[2:]; d[k] = []
        else:
            d[k].append(tok)
    ac = tuple(int(x) for x in d.get("a-coords", []))
    return dict(problem=d["problem"][0], g=d["g"][0], a=d["a"][0], a_coords=ac, lam=float(d["lam"][0]),
                lift_d=int(d["lift-d"][0]) if "lift-d" in d else None, method=d["method"][0], seed=int(d["seed"][0]),
                out=d["out"][0], line=l.strip())


def key_of(problem, g, a, ac, lam, lift_d, method, seed):
    return (problem, g, a, tuple(ac) if a == "bump" else (), round(float(lam), 6), lift_d, method, int(seed))


# ---------------------------------------------------------------- run loading
def theiner_accept(L, s):
    """Criteria A0-A6 of baselines/named_dev/acceptance_named.py (same logic, numpy)."""
    D = len(L["final"]["x_rec"]); name = L["method"]["name"]; native = L["task"].get("lift_d") is None
    ks = "knownS" in name; cp = {c["n_human"]: c for c in L["checkpoints"]}
    Q = [q for q in L["queries"] if q["type"] == "D"]; Rr = L["rounds"]; cS = L["counts"].get("S", L["counts"].get("N_S"))
    v = {}
    v["A0"] = float(not (len(Q) == 100 and cS == 2 * (D + 1) + 50 and L["schedule"].startswith("S" * cS + "D") and L["fit_failures"] == 0))
    X1 = np.array([q["x1"] for q in Q]); X2 = np.array([q["x2"] for q in Q])
    dist = np.abs(X1 - X2).max(1); far = dist > 0.9
    st = best = 0
    for i in range(1, len(Q)):
        sh = Q[i]["x1"] in (Q[i-1]["x1"], Q[i-1]["x2"]) or Q[i]["x2"] in (Q[i-1]["x1"], Q[i-1]["x2"])
        st = st + 1 if (far[i] and sh) else 0; best = max(best, st)
    rep = 0
    for i in range(50, 100):
        same = (np.abs(X1[:i] - X1[i]).max(-1) < 1e-3) & (np.abs(X2[:i] - X2[i]).max(-1) < 1e-3)
        swap = (np.abs(X1[:i] - X2[i]).max(-1) < 1e-3) & (np.abs(X2[:i] - X1[i]).max(-1) < 1e-3)
        rep += bool((same | swap).any())
    u = [r["u_D"] for r in Rr]
    v.update(A1=far.mean(), A2=best, A3=rep / 50, A4=float(np.median(u[90:100]) / max(np.median(u[:10]), 1e-12)),
             A5=max(cp[n]["regret"] for n in (70, 80, 90, 100)) / s - cp[60]["regret"] / s, A6=cp[100]["regret_a"] / s)
    lim = dict(A0=0, A1=0.40, A2=5, A3=0.50, A4=0.5, A5=1.0, A6=3.0 if (ks or native) else np.inf)
    fails = [k for k in v if not v[k] <= lim[k]]
    # one-coordinate far duels (diagnosis of NAMED_LEDGER entry 7): far duels whose other coordinates differ by < 0.1 on average
    onec = 0
    for i in np.where(far)[0]:
        dd = np.abs(X1[i] - X2[i]); j = dd.argmax(); rest = np.delete(dd, j)
        onec += (rest.mean() if len(rest) else 0) < 0.1
    v["far_onecoord_share"] = onec / max(far.sum(), 1)
    return v, fails


def boap_accept(L):
    c = L["counts"]; D = len(L["final"]["x_rec"]); name = L["method"]["name"]
    native = L["task"].get("lift_d") is None; ks = "knownS" in name
    cp = {x["n_human"]: x for x in L["checkpoints"]}
    v = dict(B0=float(not (c["N_P"] == 100 and c["N_O"] == c["N_D"] == 0 and c["N_S"] == 2 * (D + 1) + 50 and L["fit_failures"] == 0)),
             B1=L["baseline_settings"]["duplicate_proposals"] / max(len(L["rounds"]), 1),
             B2=cp[100].get("diag", {}).get("corr_a_rank", np.nan))
    fails = [k for k, ok in (("B0", v["B0"] == 0), ("B1", v["B1"] <= 0.2),
                             ("B2", (v["B2"] >= 0.5) if (ks or native) else True)) if not ok]
    v["arm_h_share"] = L["baseline_settings"].get("arm_h_share", np.nan)
    return v, fails


def load(path, group):
    m = FNRE.match(os.path.basename(path))
    L = json.load(open(path)); s = L["noise_scale_s"]; t = L["task"]; cl = L.get("cli", {})
    cp = {c["n_human"]: c for c in L["checkpoints"]}
    name = L["method"]["name"] if isinstance(L.get("method"), dict) else cl.get("method")
    row = dict(group=group, dir=os.path.basename(os.path.dirname(path)), file=os.path.basename(path), short=m["short"],
               method=name, fn_method=m["method"], seed=int(L["seed"]), fn_seed=int(m["seed"]), budget=L["budget"],
               problem=t["problem"], g=t["g"], a=t["a"], lam=t["lam"], lift_d=t.get("lift_d"),
               d=len(L["final"]["x_rec"]), s=s, code=L.get("code_version"), fit_failures=L.get("fit_failures", np.nan),
               t_total=L.get("timing", {}).get("total", np.nan),
               key=key_of(cl.get("problem", t["problem"]), cl.get("g", t["g"]), cl.get("a", t["a"]), cl.get("a_coords", t["a_coords"]),
                          cl.get("lam", t["lam"]), cl.get("lift_d", t.get("lift_d")), cl.get("method", name), cl.get("seed", L["seed"])))
    for n in (10, 20, 40, 60, 100):
        if n in cp:
            row[f"R{n}"] = cp[n]["regret"] / s
    row["gh100"] = cp[100].get("regret_gh", np.nan) / s; row["a100"] = cp[100].get("regret_a", np.nan) / s
    row["min_ckpt_regret"] = min(c["regret"] for c in L["checkpoints"]) / s
    if name.startswith("theiner"):
        v, f = theiner_accept(L, s)
        row.update({k: v[k] for k in v}); row["accept_fail"] = ",".join(f); row["accept"] = not f
        row["n_far"] = None
    elif name.startswith("boap"):
        v, f = boap_accept(L)
        row.update(v); row["accept_fail"] = ",".join(f); row["accept"] = not f
    return row


def main():
    # ---------------- reconciliation
    p("=" * 100); p("1. RECONCILIATION")
    tasks = {}
    for nm, f in TASKS.items():
        lines = [l for l in open(f) if l.strip()]
        T = [parse_line(l) for l in lines]
        keys = [key_of(t["problem"], t["g"], t["a"], t["a_coords"], t["lam"], t["lift_d"], t["method"], t["seed"]) for t in T]
        dup = [k for k, c in Counter(keys).items() if c > 1]
        p(f"{nm}: {len(lines)} lines, {len(set(keys))} distinct, duplicates {len(dup)}; methods {dict(Counter(t['method'] for t in T))}")
        tasks[nm] = dict(zip(keys, T))
    rows = []
    named_files = sorted(glob.glob(f"{R}/suite_named/*.json")) + sorted(glob.glob(f"{R}/v5_named/*.json"))
    for f in named_files:
        rows.append(load(f, "named"))
    for dd, ms in {**COMP_NAT, **COMP_HO}.items():
        for mth in ms:
            for f in sorted(glob.glob(f"{R}/{dd}/*__{mth}__b100__s*.json")):
                if FNRE.match(os.path.basename(f))["method"] == mth:
                    rows.append(load(f, "comp"))
    df = pd.DataFrame(rows)
    df.drop(columns=["key"]).to_csv(f"{OUT}/runs.csv", index=False)
    nm = df[df.group == "named"]
    p(f"named JSONs: suite_named {sum(nm.dir == 'suite_named')}, v5_named {sum(nm.dir == 'v5_named')}")
    p(f"filename/method/seed consistency mismatches: {int(((nm.method != nm.fn_method) | (nm.seed != nm.fn_seed)).sum())}")
    p(f"code versions (named): {dict(Counter(nm.code))}; budget values {dict(Counter(nm.budget))}")
    p(f"fit_failures>0 (named): {int((nm.fit_failures > 0).sum())}")
    # reconcile per output directory (the 6 native held-out cells occur in both N_native and N_heldout*)
    DIRS = {"native": "suite_named", "heldout_boap": "v5_named", "heldout_theiner": "v5_named"}
    rk = {d: Counter(nm[nm.dir == d].key) for d in ("suite_named", "v5_named")}
    p("duplicate result keys within a directory: " + ", ".join(f"{d} {sum(c > 1 for c in rk[d].values())}" for d in rk))
    p(f"keys present in both directories (same task line in N_native and N_heldout*): {len(set(rk['suite_named']) & set(rk['v5_named']))}")
    exp = {d: set() for d in rk}
    for k in tasks:
        exp[DIRS[k]] |= set(tasks[k])
    for d in rk:
        p(f"result JSONs in {d} with no task line for that directory: {len(set(rk[d]) - exp[d])}")
    miss = defaultdict(list)
    for k in tasks:
        for kk, t in tasks[k].items():
            if kk not in rk[DIRS[k]]:
                miss[k].append(t)
    rec = []
    for f in TASKS:
        p(f"  {f}: expected {len(tasks[f])}, found {len(tasks[f]) - len(miss[f])}, missing {len(miss[f])}")
        for t in sorted(miss[f], key=lambda t: (t['problem'], t['g'], t['method'], t['seed'])):
            p(f"     MISSING {t['problem']} {t['g']} lam={t['lam']} lift={t['lift_d']} {t['method']} seed {t['seed']}")
            rec.append(t["line"])
    # cross-check with the driver's FAILED lines (stderr went to named_A.log)
    failed = [l.split("FAILED: ", 1)[1].strip() for l in open(f"{R}/slurm_logs/named_A.log") if l.startswith("FAILED: ")]
    failed += [l.split("FAILED: ", 1)[1].strip() for l in open(f"{R}/slurm_logs/named_B.log") if l.startswith("FAILED: ")]
    p(f"FAILED lines in named_A.log + named_B.log: {len(failed)}; 'Killed' lines: "
      f"{sum('Killed' in l for l in open(f'{R}/slurm_logs/named_A.log'))}")
    p(f"set(missing) == set(FAILED): {set(rec) == set(failed)}")
    if rec:
        open(f"{P}/baselines/tasks_named/N_native_missing.tasks", "w").write("\n".join(sorted(rec)) + "\n")
        p(f"wrote {len(rec)} lines to baselines/tasks_named/N_native_missing.tasks")
    # comparison arms completeness
    co = df[df.group == "comp"]
    p("comparison arms (runs): " + ", ".join(f"{d}/{m} {n}" for (d, m), n in co.groupby(['dir', 'method']).size().items()))

    # timing of named arms
    p("\nwall/CPU per run (timing.total, s): median [max] by arm and native/lifted")
    for (m, lifted), g in nm.groupby(["method", nm.lift_d.notna()]):
        p(f"  {m:28s} {'lifted' if lifted else 'native'}  n={len(g):4d}  median {g.t_total.median():7.1f}  max {g.t_total.max():7.1f}")
    th = nm[(nm.method == "theiner_ar1_trueg") & (nm.dir == "suite_named")]
    p("theiner_ar1_trueg native: runs present per task (of 20): " +
      ", ".join(f"{a}/{b} {n}" for (a, b), n in th.groupby(['problem', 'g']).size().items()))
    p("timing of theiner_ar1_trueg on RE41 (survivors) vs other tasks: median %.0f vs %.0f s" %
      (th[th.problem == "RE41"].t_total.median(), th[th.problem != "RE41"].t_total.median()))

    # negative regrets
    neg = df[df.min_ckpt_regret < -1e-6]
    p(f"\nnegative checkpoint regrets: {len(neg)} runs; " + ", ".join(f"{a}|{b}|{c}: min {v:.3f}" for (a, b, c), v in
                                                              neg.groupby(['short', 'method', 'dir']).min_ckpt_regret.min().items()))

    # ---------------- helpers
    def se(x):
        x = np.asarray(x, float); x = x[~np.isnan(x)]
        return x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.nan

    def wil(x, alt="two-sided"):
        x = np.asarray(x, float); x = x[x != 0]
        if len(x) < 2:
            return np.nan
        return stats.wilcoxon(x, alternative=alt).pvalue

    def paired(A, B, metric, keycols=("short", "seed")):
        a = A.set_index(list(keycols))[metric]; b = B.set_index(list(keycols))[metric]
        j = pd.concat([a.rename("A"), b.rename("B")], axis=1, join="inner")
        return j

    # ---------------- native
    p("\n" + "=" * 100); p("2. NATIVE BREADTH (24 tasks, 8 problems, seeds 0-19); ours = ours_v2_beta1 (suite_breadth)")
    nat = df[(df.lift_d.isna()) & (df.dir.isin(["suite_named", "suite_breadth"]))]
    ours = nat[nat.method == "ours_v2_beta1"]
    task_rows, prob_rows = [], []
    for m in NAMED_NAT + ["pbo_v2_beta1", "bope", "pbo_eubo"]:
        A = nat[nat.method == m]
        for metric in ("R100", "R20", "gh100", "a100"):
            j = paired(A, ours, metric)
            j["D"] = j.A - j.B
            j = j.reset_index()
            j["problem"] = j.short.str.split("_").str[0]
            for sh, g in j.groupby("short"):
                task_rows.append(dict(method=m, metric=metric, short=sh, problem=g.problem.iloc[0], n=len(g), arm=g.A.mean(),
                                      arm_se=se(g.A), ours=g.B.mean(), D=g.D.mean(), D_se=se(g.D), arm_better=int((g.D < 0).sum()),
                                      ours_better=int((g.D > 0).sum())))
    TT = pd.DataFrame(task_rows); TT.to_csv(f"{OUT}/native_task.csv", index=False)
    for (m, metric, pr), g in TT.groupby(["method", "metric", "problem"]):
        # per-seed problem-level difference: average over the problem's tasks within a seed (available pairs)
        A = nat[(nat.method == m) & (nat.problem == pr)]; B = ours[ours.problem == pr]
        j = paired(A, B, metric).reset_index(); j["D"] = j.A - j.B
        ps = j.groupby("seed").D.mean()
        prob_rows.append(dict(method=m, metric=metric, problem=pr, n_tasks=len(g), n_pairs=int(g.n.sum()), arm=g.arm.mean(), ours=g.ours.mean(),
                              D_p=g.D.mean(), D_p_seed_se=se(ps), seeds_arm_better=int((ps < 0).sum()), seeds_ours_better=int((ps > 0).sum()),
                              p_two=wil(ps.values)))
    PP = pd.DataFrame(prob_rows); PP.to_csv(f"{OUT}/native_problem.csv", index=False)
    for m in NAMED_NAT + ["pbo_v2_beta1", "bope", "pbo_eubo"]:
        for metric in ("R100", "R20"):
            g = PP[(PP.method == m) & (PP.metric == metric)].set_index("problem")
            p(f"\n{m}  {metric}: per problem  arm | ours | D_p = arm - ours (± seed-SE)  [seeds arm better/ours better]")
            for pr, r in g.iterrows():
                p(f"   {pr:5s} tasks {r.n_tasks} pairs {r.n_pairs:3d}  {r.arm:7.2f} | {r.ours:6.2f} | {r.D_p:+7.2f} ± {r.D_p_seed_se:.2f}  [{r.seeds_arm_better}/{r.seeds_ours_better}]")
            Dp = g.D_p.values
            p(f"   pooled over 8 problems: mean D_p {Dp.mean():+.2f} ± {se(Dp):.2f} (problem-level SE; 95% t-CI "
              f"[{Dp.mean() - stats.t.ppf(.975, 7) * se(Dp):+.2f}, {Dp.mean() + stats.t.ppf(.975, 7) * se(Dp):+.2f}]); "
              f"problems arm ahead {int((Dp < 0).sum())}/8, |D_p|<0.3: {int((abs(Dp) < 0.3).sum())}/8, D_p<=-0.5: {int((Dp <= -0.5).sum())}/8, "
              f"D_p>=+0.3: {int((Dp >= 0.3).sum())}/8, D_p<=-0.3: {int((Dp <= -0.3).sum())}/8, D_p>=+3: {int((Dp >= 3).sum())}/8")
        tt = TT[(TT.method == m) & (TT.metric == "R100")]
        p(f"   tasks: mean R100 >= 5 s on {int((tt.arm >= 5).sum())}/{len(tt)}; arm better (mean) on {int((tt.D < 0).sum())}/{len(tt)} tasks;"
          f" seed-level wins arm/ours {int(tt.arm_better.sum())}/{int(tt.ours_better.sum())}")
    # native per task table for named arms R100
    p("\nNative per task, R100 mean ± SE (n): ours_v2_beta1 | theiner_lin | theiner_trueg | boap_lin | boap_trueg")
    piv = TT[TT.metric == "R100"]
    for sh in sorted(piv.short.unique()):
        r = piv[piv.short == sh].set_index("method")
        o = r.iloc[0]
        cells = " | ".join(f"{r.loc[m, 'arm']:6.2f}±{r.loc[m, 'arm_se']:.2f}({int(r.loc[m, 'n'])})" for m in NAMED_NAT)
        p(f"  {sh:42s} {o.ours:5.2f} | {cells}")
    p("\nNative decomposition, mean over 24 tasks of R100 = g∘h + a (s):")
    for m in NAMED_NAT + ["ours_v2_beta1"]:
        A = nat[nat.method == m]
        p(f"  {m:20s} R100 {A.R100.mean():6.2f} = {A.gh100.mean():6.2f} + {A.a100.mean():6.2f}   (n={len(A)})")

    # ---------------- held-out
    p("\n" + "=" * 100); p("3. HELD-OUT (23 cells, seeds 0-9); ours = ours_v3_knownS")
    ho = df[df.dir.isin(["v5_named"] + list(COMP_HO))]
    ARMS = NAMED_HO + [m for ms in COMP_HO.values() for m in ms]
    ours = ho[ho.method == "ours_v3_knownS"]
    cells = ho[["short", "problem", "d", "lift_d"]].drop_duplicates().sort_values(["problem", "d"])
    cell_rows, pair_rows = [], []
    for _, c in cells.iterrows():
        for m in ARMS:
            A = ho[(ho.short == c.short) & (ho.method == m)]
            if not len(A):
                continue
            j = paired(A, ours[ours.short == c.short], "R100").reset_index(); D = j.A - j.B
            jg = paired(A, ours[ours.short == c.short], "R20").reset_index(); D20 = jg.A - jg.B
            cell_rows.append(dict(short=c.short, problem=c.problem, d=c.d, lifted=pd.notna(c.lift_d), method=m, n=len(A),
                                  R100=A.R100.mean(), R100_se=se(A.R100), R100_med=A.R100.median(), R100_max=A.R100.max(), gh=A.gh100.mean(), a=A.a100.mean(),
                                  R20=A.R20.mean(), D=D.mean(), D_se=se(D), arm_better=int((D < 0).sum()), ours_better=int((D > 0).sum()),
                                  n_pairs=len(D), D20=D20.mean(),
                                  accept=A.accept.mean() if "accept" in A and A.accept.notna().any() else np.nan))
    C = pd.DataFrame(cell_rows); C.to_csv(f"{OUT}/heldout_cell.csv", index=False)
    C["dlev"] = np.where(C.lifted, C.d.astype(str), "native")

    p("\nd = 50, per problem: R100 mean ± SE = g∘h + a   [D vs ours mean ± SE; seeds arm better/ours better]")
    show = NAMED_HO + ["ours_v3_knownS", "pbo_v3_knownS", "residual_two_phase_lin", "residual_two_phase_trueg",
                       "residual_two_phase_lin_knownS", "residual_two_phase_trueg_knownS", "sim_design_composite_v3_knownS", "bope"]
    c50 = C[C.d == 50]
    for pr in ["RE34", "RE35", "RE41", "RE42", "RE61"]:
        p(f"  {pr}")
        for m in show:
            r = c50[(c50.problem == pr) & (c50.method == m)]
            if len(r):
                r = r.iloc[0]
                p(f"    {m:32s} {r.R100:6.2f} ± {r.R100_se:4.2f} = {r.gh:6.2f} + {r.a:5.2f}   max {r.R100_max:6.2f}  "
                  f"[D {r.D:+6.2f} ± {r.D_se:4.2f}; {r.arm_better}/{r.ours_better}]  acc {r.accept if pd.notna(r.accept) else '-'}")

    p("\nd = 50 pooled over the five problems (per-seed mean over problems, then mean ± SE over 10 seeds; and over problems):")
    pooled50 = {}
    for m in show:
        A = ho[(ho.method == m) & (ho.d == 50)]
        j = paired(A, ours[ours.d == 50], "R100").reset_index(); j["D"] = j.A - j.B
        ps = j.groupby("seed").D.mean(); pp = j.groupby("short").D.mean()
        jg = paired(A, ours[ours.d == 50], "gh100").reset_index(); jga = paired(A, ours[ours.d == 50], "a100").reset_index()
        pooled50[m] = (ps.mean(), se(ps), pp)
        p(f"  {m:32s} R100 {A.R100.mean():6.2f}  D {ps.mean():+6.2f} ± {se(ps):4.2f} (seeds {int((ps > 0).sum())}/10 ours better, "
          f"one-sided p(D>0) {wil(ps.values, 'greater'):.3g}); problems ours better {int((pp > 0).sum())}/5; "
          f"problem-level SE {se(pp.values):.2f}; D parts g∘h {(jg.A - jg.B).mean():+.2f}, a {(jga.A - jga.B).mean():+.2f}; "
          f"min/max problem D {pp.min():+.2f}/{pp.max():+.2f}")

    p("\nPer d level, pooled D = arm - ours_v3_knownS (mean over cells of per-cell mean D; SE across per-seed pooled values) [cells ours better / n]:")
    pr_rows = []
    for m in [x for x in show if x != "ours_v3_knownS"]:
        line = f"  {m:32s}"
        for dl in ["native", "10", "20", "50"]:
            cc = C[(C.method == m) & (C.dlev == dl)]
            sub = ho[(ho.method == m)]
            cs = set(cc.short)
            j = paired(sub[sub.short.isin(cs)], ours[ours.short.isin(cs)], "R100").reset_index(); j["D"] = j.A - j.B
            ps = j.groupby("seed").D.mean()
            pr_rows.append(dict(method=m, dlev=dl, n_cells=len(cc), D=cc.D.mean(), D_seed_se=se(ps), cells_ours_better=int((cc.D > 0).sum()),
                                arm_R100=cc.R100.mean(), ours_R100=(cc.R100 - cc.D).mean()))
            line += f" | {dl:>6s}: {cc.D.mean():+6.2f} ± {se(ps):4.2f} [{int((cc.D > 0).sum())}/{len(cc)}]"
        p(line)
    PR = pd.DataFrame(pr_rows); PR.to_csv(f"{OUT}/heldout_paired.csv", index=False)

    p("\nPer cell R100 means (all named arms + main comparators):")
    cols = ["ours_v3_knownS", "pbo_v3_knownS", "residual_two_phase_lin_knownS", "residual_two_phase_trueg_knownS"] + NAMED_HO
    p("  " + " ".join(f"{x[:14]:>14s}" for x in ["cell"] + cols))
    for sh in cells.short:
        r = C[C.short == sh].set_index("method")
        p("  " + f"{sh[:30]:30s} " + " ".join(f"{r.loc[m, 'R100']:14.2f}" if m in r.index else f"{'-':>14s}" for m in cols))

    # known-S minus plain, BOAP and Theiner, pooled over all 23 cells
    p("\nknown-S - plain (pooled over 23 cells, paired by cell/seed): R100")
    for fam in ("boap", "theiner_ar1"):
        for px in ("lin", "trueg"):
            A = ho[ho.method == f"{fam}_knownS_{px}"]; B = ho[ho.method == f"{fam}_{px}"]
            j = paired(A, B, "R100").reset_index(); j["D"] = j.A - j.B
            ps = j.groupby("seed").D.mean(); pc = j.groupby("short").D.mean()
            p(f"  {fam}_knownS_{px} - {fam}_{px}: {j.D.mean():+.2f} ± {se(ps):.2f} (seed SE), cells knownS better {int((pc < 0).sum())}/23;"
              f" at d=50: {pc[[s for s in pc.index if '_L50_' in s]].mean():+.2f}; native {pc[[s for s in pc.index if '_dnat_' in s]].mean():+.2f}")

    # acceptance on held-out and native runs
    p("\n" + "=" * 100); p("4. TRACE ACCEPTANCE (criteria of acceptance_named.py, recomputed; B3 not recomputed)")
    acc_rows = []
    for (m, dl), g in nm.assign(dlev=np.where(nm.lift_d.notna(), nm.lift_d.fillna(0).astype(int).astype(str), np.where(nm.dir == "suite_named", "native24", "native6"))).groupby(["method", "dlev"]):
        fl = Counter(x for s_ in g.accept_fail for x in s_.split(",") if x)
        acc_rows.append(dict(method=m, dlev=dl, n=len(g), pass_rate=g.accept.mean(), fails=dict(fl),
                             far_onecoord_share=g.far_onecoord_share.mean() if "far_onecoord_share" in g else np.nan,
                             A1=g.A1.mean() if "A1" in g else np.nan, A3=g.A3.mean() if "A3" in g else np.nan))
    A_ = pd.DataFrame(acc_rows); A_.to_csv(f"{OUT}/acceptance.csv", index=False)
    for _, r in A_.iterrows():
        extra = f" mean A1 {r.A1:.2f} A3 {r.A3:.2f} one-coord share of far duels {r.far_onecoord_share:.2f}" if r.method.startswith("theiner") else ""
        p(f"  {r.method:26s} {r.dlev:>6s} n={r.n:4d} pass {r.pass_rate:5.2f} fails {r.fails}{extra}")
    th50 = nm[(nm.method == "theiner_ar1_knownS_trueg") & (nm.lift_d == 50)]
    p("  theiner_ar1_knownS_trueg d=50: R100 of passing vs failing runs: %.2f (n=%d) vs %.2f (n=%d)" %
      (th50[th50.accept.astype(bool)].R100.mean(), th50.accept.sum(), th50[~th50.accept.astype(bool)].R100.mean(), (~th50.accept.astype(bool)).sum()))
    bo = nm[nm.method.str.startswith("boap")]
    p("  BOAP: mean rank-GP corr with a at 100: " + ", ".join(f"{m} {g.B2.mean():.2f}" for m, g in bo.groupby("method")) +
      "; arm h share " + ", ".join(f"{m} {g.arm_h_share.mean():.2f}" for m, g in bo.groupby("method")))

    # ---------------- extra checks
    p("\n" + "=" * 100); p("5. EXTRA CHECKS")
    a = nm[nm.dir == "suite_named"].set_index(["short", "method", "seed"]); b = nm[nm.dir == "v5_named"].set_index(["short", "method", "seed"])
    j = a[["R100", "R20", "gh100"]].join(b[["R100", "R20", "gh100"]], rsuffix="_ho", how="inner")
    p(f"determinism: {len(j)} runs exist in both suite_named and v5_named; max |R100 diff| {np.nanmax(np.abs(j.R100 - j.R100_ho)):.3g}, "
      f"max |R20 diff| {np.nanmax(np.abs(j.R20 - j.R20_ho)):.3g}; identical: {int((np.abs(j.R100 - j.R100_ho) < 1e-12).sum())}")
    # RE41 native per task, theiner_ar1_trueg vs ours
    tt = TT[(TT.method == "theiner_ar1_trueg") & (TT.problem == "RE41")]
    for _, r in tt.iterrows():
        p(f"  RE41 task {r.short} {r.metric}: n {r.n} arm {r.arm:.2f} ours(same seeds) {r.ours:.2f} D {r.D:+.2f} ± {r.D_se:.2f}")
    # ours on all 20 seeds vs on the surviving seeds only (selection by OOM)
    for sh in tt.short.unique():
        sv = nat[(nat.method == "theiner_ar1_trueg") & (nat.short == sh)].seed
        o = nat[(nat.method == "ours_v2_beta1") & (nat.short == sh)]
        l = nat[(nat.method == "theiner_ar1_lin") & (nat.short == sh)]
        p(f"  {sh}: ours R100 all seeds {o.R100.mean():.2f} vs survivor seeds {o[o.seed.isin(sv)].R100.mean():.2f} vs killed seeds {o[~o.seed.isin(sv)].R100.mean():.2f};"
          f" theiner_lin all {l.R100.mean():.2f} survivors {l[l.seed.isin(sv)].R100.mean():.2f} killed {l[~l.seed.isin(sv)].R100.mean():.2f}")
    # N1 R20 sensitivity: without RE41
    g = PP[(PP.method == "theiner_ar1_trueg") & (PP.metric == "R20")]
    p(f"N1 R20 count D_p<=-0.5 without RE41: {int((g[g.problem != 'RE41'].D_p <= -0.5).sum())}/7; RE41 from chebyshev task only: "
      f"{TT[(TT.method == 'theiner_ar1_trueg') & (TT.metric == 'R20') & (TT.short.str.startswith('RE41_chebyshev'))].D.iloc[0]:+.2f}")
    # BOAP known-S identical to plain?
    for px in ("lin", "trueg"):
        a = ho[ho.method == f"boap_knownS_{px}"].set_index(["short", "seed"]); b = ho[ho.method == f"boap_{px}"].set_index(["short", "seed"])
        jj = a[["R100", "arm_h_share"]].join(b[["R100", "arm_h_share"]], rsuffix="_plain", how="inner")
        same = np.abs(jj.R100 - jj.R100_plain) < 1e-12
        p(f"boap_knownS_{px} vs boap_{px}: identical R100 in {int(same.sum())}/{len(jj)} runs; arm-h share in identical runs (knownS/plain) "
          f"{jj[same].arm_h_share.mean():.3f}/{jj[same].arm_h_share_plain.mean():.3f}, in differing runs {jj[~same].arm_h_share.mean():.3f}/{jj[~same].arm_h_share_plain.mean():.3f}")
    # Theiner known-S at d=50: R100 by acceptance pass/fail and by problem
    for m in ("theiner_ar1_knownS_trueg", "theiner_ar1_knownS_lin"):
        t5 = nm[(nm.method == m) & (nm.lift_d == 50)].copy(); t5["acc"] = t5.accept.astype(bool)
        p(f"{m} d=50 pass/fail by problem: " + "; ".join(f"{pr} pass {int(g.acc.sum())}/10 R100 pass {g[g.acc].R100.mean():.2f} fail {g[~g.acc].R100.mean():.2f}" for pr, g in t5.groupby("problem")))
    # early regret R20 at d=50 vs ours
    p("R20 at d=50 pooled (arm, ours): " + ", ".join(f"{m} {ho[(ho.method == m) & (ho.d == 50)].R20.mean():.2f}" for m in show))


if __name__ == "__main__":
    main()
