"""Pilot-log forensics: shared prefixes, stuck recommendations, label calibration, recommendation-rule loss."""
import glob, json, sys, numpy as np, torch
sys.path.insert(0, ".")
import pmpbo
from pmpbo.task import Task, TaskConfig
from pmpbo.human import bt_prob
R = {}
for f in sorted(glob.glob("../results/pilot_re37/*.json")):
    L = json.load(open(f)); R[(L["task"]["lam"], L["cli"]["method"], L["seed"])] = L
tasks = {lam: Task(TaskConfig(lam=lam)) for lam in (0.0, 1.0)}
meths = sorted({k[1] for k in R})
print("threads in pilot logs:", {L["threads"] for L in R.values()}, "versions:", R[(0.0, "bope", 0)]["versions"])
print("min regret over all checkpoints:", min(c["regret"] for L in R.values() for c in L["checkpoints"]))
print("\n== (d) length of the common query prefix with bope (human queries O/D only; identical x, y and label), seed by seed")
def hq(L): return [(q["type"], tuple(q["x1"]), tuple(q["x2"]), q["label"]) for q in L["queries"] if q["type"] in "OD"]
for lam in (0.0, 1.0):
    for m in meths:
        if m in ("oracle",): continue
        out = []
        for s in range(5):
            a, b = hq(R[(lam, "bope", s)]), hq(R[(lam, m, s)])
            n = 0
            while n < min(len(a), len(b)) and a[n] == b[n]: n += 1
            out.append(n)
        print(f"lam={lam:g} {m:24s} common prefix with bope: {out}")
print("\n== same seed, lam=0 vs lam=1: common prefix of human queries (x only / x+label)")
for m in meths:
    if m == "oracle": continue
    o = []
    for s in range(5):
        a, b = hq(R[(0.0, m, s)]), hq(R[(1.0, m, s)])
        n = 0
        while n < 60 and a[n][:3] == b[n][:3]: n += 1
        k = 0
        while k < 60 and a[k] == b[k]: k += 1
        o.append((n, k))
    print(f"{m:24s} {o}")
print("\n== (b),(c) per-seed regret trajectory and x_rec at 20/40/60; number of distinct x_rec over checkpoints 40..60")
for lam in (0.0, 1.0):
    for m in ("pbo_eubo", "bope", "ours_two_phase", "ours_joint", "ours_joint_interleaved", "sim_design_composite", "separate_sum"):
        for s in range(5):
            L = R[(lam, m, s)]; cps = L["checkpoints"]
            reg = [round(c["regret"], 4) for c in cps]
            late = {tuple(np.round(c["x_rec"], 3)) for c in cps if c["n_human"] >= 40}
            print(f"lam={lam:g} {m:22s} s{s} regret@5..60={reg} x_rec@60={np.round(cps[-1]['x_rec'], 3).tolist()} distinct_x_rec(40..60)={len(late)}")
print("\n== label calibration: observed 'first chosen' rate vs Bradley-Terry probability recomputed from logged queries")
for lam in (0.0, 1.0):
    t = tasks[lam]
    for typ in "OD":
        P, Lb = [], []
        for (l, m, s), L in R.items():
            if l != lam or m == "oracle": continue
            for q in L["queries"]:
                if q["type"] != typ: continue
                with torch.no_grad():
                    if typ == "O": d = float(t.g(torch.tensor([q["y1"]])) - t.g(torch.tensor([q["y2"]])))
                    else: d = float(t.U(torch.tensor([q["x1"]])) - t.U(torch.tensor([q["x2"]])))
                P.append(bt_prob(d, t.s)); Lb.append(q["label"])
        P, Lb = np.array(P), np.array(Lb)
        z = (Lb.sum() - P.sum()) / np.sqrt((P * (1 - P)).sum())
        amb = (P > 0.05) & (P < 0.95)
        za = (Lb[amb].sum() - P[amb].sum()) / np.sqrt((P[amb] * (1 - P[amb])).sum())
        print(f"lam={lam:g} type {typ}: n={len(P)} observed first-rate={Lb.mean():.4f} expected={P.mean():.4f} z={z:+.2f}; ambiguous pairs (0.05<p<0.95): n={amb.sum()} obs={Lb[amb].mean():.3f} exp={P[amb].mean():.3f} z={za:+.2f}; labels agreeing with true order: {(Lb == (P > 0.5)).mean():.3f}")
print("\n== outcome-comparison vectors: predicted sample vs true h(x); range")
for lam in (1.0,):
    t = tasks[lam]
    for m in ("bope", "ours_joint"):
        Y, X, how = [], [], []
        for s in range(5):
            for q in R[(lam, m, s)]["queries"]:
                if q["type"] == "O":
                    Y += [q["y1"], q["y2"]]; X += [q["x1"], q["x2"]]; how += [q["how"]] * 2
        Y, X = torch.tensor(Y), torch.tensor(X); how = np.array(how)
        with torch.no_grad(): H = t.h(X)
        e = (Y - H).abs()
        eu = how == "eubo_zeta"
        with torch.no_grad(): gd = (t.g(Y) - t.g(H)).abs() / t.s
        print(f"{m}: n={len(Y)} eubo pts: mean|y-h(x)|={e[eu].mean():.3f} max={e[eu].max():.3f}; |g(y)-g(h(x))|/s median={gd[eu].median():.1f} max={gd[eu].max():.1f}; y range [{Y.min():.2f},{Y.max():.2f}] vs true h on those x [{H.min():.2f},{H.max():.2f}]; share of eubo y outside [0,1] in any coord: {((Y[eu] < 0) | (Y[eu] > 1)).any(-1).double().mean():.2f}; random pts err max={e[~eu].max():.1e}")
print("\n== recommendation rule: regret of x_rec vs regret of the best design the method itself touched (simulated or compared), final checkpoint, mean over seeds")
for lam in (0.0, 1.0):
    t = tasks[lam]
    for m in meths:
        a, b, c = [], [], []
        for s in range(5):
            L = R[(lam, m, s)]
            pts = [q["x"] for q in L["queries"] if q["type"] in "SU"] + [x for q in L["queries"] if q["type"] in "OD" for x in (q["x1"], q["x2"])]
            sims = [q["x"] for q in L["queries"] if q["type"] in "SU"]
            with torch.no_grad():
                best = L["u_opt"] - t.U(torch.tensor(pts)).max().item()
                bs = L["u_opt"] - t.U(torch.tensor(sims)).max().item() if sims else float("nan")
            a.append(L["final"]["regret"]); b.append(best); c.append(bs)
        print(f"lam={lam:g} {m:24s} rec={np.mean(a):.4f} best_touched={np.mean(b):.4f} best_simulated={np.nanmean(c) if not all(np.isnan(c)) else float('nan'):.4f} per-seed rec={np.round(a, 4).tolist()} best_touched={np.round(b, 4).tolist()}")
print("\n== fit status per run"); 
for m in meths:
    if m == "oracle": continue
    agg = {}
    for (l, mm, s), L in R.items():
        if mm == m:
            for k, v in L["fit_status"].items(): agg[k] = agg.get(k, 0) + v
    print(m, agg)
