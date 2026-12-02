"""Read-only analysis of suite_baselines2 (round 2) with ours from suite_breadth and round-1 arms from suite_baselines.
Parts: completeness / integrity; comparisons asked; stuck runs; frozen-set arms against their floor; problem-level paired
comparisons (R100, AUC, R20) with exact Wilcoxon over the 8 problems and Holm; the predictions Q1-Q10 of notes/21.
Regret is rescored per task with u_best = max(cached u_opt, best U_rec in any log of the task) (RE35, one RE42 task)."""
import json, glob, os, sys, collections, itertools, pickle, numpy as np
from scipy.stats import wilcoxon
P = "/pscratch/sd/i/istewart/prefbo_runs/"
DIRS = {"suite_breadth": ["ours_v2_beta1", "pbo_v2_beta1", "sim_design_composite_v2_beta1"],
        "suite_baselines": ["residual_two_phase_lin", "residual_two_phase_trueg", "random_then_pick", "mobo_then_pick", "bope_then_pick"],
        "suite_baselines2": None}
R2 = ["mobo_pick_refine", "mobo_then_pick_sched", "bope_then_pick_k30", "bope_then_refine", "residual_two_phase_wlin", "residual_two_phase_wlin_sched",
      "residual_two_phase_lin_sched", "residual_two_phase_trueg_sched", "random_then_pick_chal", "ours_v2_beta1_simsfirst", "sim_design_composite_v2_beta1_simsfirst"]
T = json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']
idx = {t['short']: i for i, t in enumerate(T, 1)}; prob = {i: t['problem'] for i, t in enumerate(T, 1)}
PROBS = list(dict.fromkeys(prob.values()))
runs = {}; flags = collections.Counter(); codes = collections.Counter(); ubest = collections.defaultdict(lambda: -1e99); uopt = {}
for d, ms in DIRS.items():
    for p in glob.glob(P + d + "/*.json"):
        short, m = os.path.basename(p).split("__")[:2]
        if short not in idx or (ms is not None and m not in ms): continue
        try: L = json.load(open(p))
        except Exception: flags[f"{d}: unreadable"] += 1; continue
        ti, seed, s = idx[short], L["seed"], L["noise_scale_s"]; cps = L["checkpoints"]
        key = (m if d != "suite_baselines" or m != "mobo_then_pick_sched" else m + "_r1", ti, seed)
        uopt[ti] = L["u_opt"]; ubest[ti] = max(ubest[ti], max(c["U_rec"] for c in cps))
        c = L["counts"]; bs = L.get("baseline_settings", {})
        xr = {cc["n_human"]: np.array(cc["x_rec"]) for cc in cps}
        runs[key] = dict(U={cc["n_human"]: cc["U_rec"] for cc in cps}, s=s, N=(c["N_S"], c["N_O"], c["N_D"]), floor=[cc.get("candidate_floor") for cc in cps],
                         move=float(np.abs(xr[100] - xr[60]).max()) if 100 in xr and 60 in xr else np.nan, sched=L.get("schedule", ""), bs={k: v for k, v in bs.items() if k not in ("candidates", "candidate_regret")},
                         fit=L.get("fit_failures", 0), hyp=cps[-1].get("hyper", {}).get("pref", {}), diag=cps[-1].get("diag", {}), nq=sum(q["type"] in "OD" for q in L["queries"]),
                         first_sims=next((i for i, q in enumerate(L["queries"]) if q["type"] != "S"), len(L["queries"])))
        if d == "suite_baselines2":
            codes[L["code_version"]] += 1
            if [cc["n_human"] for cc in cps] != list(range(10, 101, 10)): flags[m + ": checkpoint grid"] += 1
            if c["N_O"] + c["N_D"] != 100: flags[m + f": comparisons asked != 100" + (" (task 4)" if ti == 4 else "")] += 1
            if runs[key]["nq"] != c["N_O"] + c["N_D"]: flags[m + ": counts != queries"] += 1
            if any(cc.get("candidate_floor") is not None and cc["candidate_floor"] > cc["regret"] + 1e-9 for cc in cps): flags[m + ": regret below candidate floor"] += 1
            if any(not np.isfinite(cc["regret"]) for cc in cps): flags[m + ": non-finite regret"] += 1
            if any(cc["regret"] < -1e-9 for cc in cps): flags[m + f": negative regret ({prob[ti]})"] += 1
            if L.get("fit_failures", 0): flags[m + ": fit_failures>0"] += 1
            if bs.get("acq_failures", 0) or bs.get("stage1_failures", 0): flags[m + ": acquisition/stage-1 failures"] += 1
shift = {ti: max(0.0, ubest[ti] - uopt[ti]) for ti in uopt}
def reg(r, n): return (max(uopt[r["ti"]], ubest[r["ti"]]) - r["U"][n]) / r["s"]
for (m, ti, seed), r in runs.items():
    r["ti"] = ti; r["r"] = np.array([reg(r, n) for n in range(10, 101, 10)]) if len(r["U"]) == 10 else None
out = []; pr = lambda *a: (out.append(" ".join(str(x) for x in a)), print(*a, flush=True))
pr("## files in suite_baselines2:", len(glob.glob(P + "suite_baselines2/*.json")), "json;", len(glob.glob(P + "suite_baselines2/*.failed")), ".failed;", len(glob.glob(P + "suite_baselines2/*.tmp")), ".tmp; code versions", dict(codes))
pr("## rescoring shifts (s) for tasks whose cached optimum was beaten:", {f"{ti} {prob[ti]}": round(v / [r["s"] for (m, t, _), r in runs.items() if t == ti][0], 3) for ti, v in shift.items() if v > 0})
pr("## completeness (cells with 20 seeds / 24):")
for m in R2:
    n = [sum((m, ti, sd) in runs for sd in range(20)) for ti in range(1, 25)]
    pr(f"   {m:42s} runs {sum(n):3d}/480; complete tasks {sum(x == 20 for x in n)}/24" + ("" if sum(n) == 480 else f"; missing by task {dict((ti + 1, 20 - x) for ti, x in enumerate(n) if x < 20)}"))
pr("## flags:"); [pr("   ", k, v) for k, v in sorted(flags.items())]
# ---- parity: comparisons, simulations
pr("## parity (all runs present): method | N_O+N_D mean [min-max] | N_O mean | N_S mean [min-max] | simulations before first comparison mean")
for m in ["ours_v2_beta1", "pbo_v2_beta1", "residual_two_phase_lin", "residual_two_phase_trueg"] + R2:
    v = [r for (mm, ti, sd), r in runs.items() if mm == m]
    if not v: continue
    h = [r["N"][1] + r["N"][2] for r in v]; ns = [r["N"][0] for r in v]
    pr(f"   {m:42s} | {np.mean(h):6.1f} [{min(h)}-{max(h)}] | {np.mean([r['N'][1] for r in v]):5.1f} | {np.mean(ns):5.1f} [{min(ns)}-{max(ns)}] | {np.mean([r['first_sims'] for r in v]):5.1f}")
# ---- stuck runs
def stuck(r): return r["r"] is not None and r["r"][-1] >= 1.0 and np.abs(r["r"][5:] - r["r"][-1]).max() < 0.25 and r["move"] < 0.05
pr("## stuck runs (R100 >= 1 s, regret within 0.25 s of R100 at every checkpoint 60..100, recommendation moved < 0.05 in sup norm from 60 to 100): method | total | by problem | runs with R100 >= 3 s")
for m in ["ours_v2_beta1", "pbo_v2_beta1", "sim_design_composite_v2_beta1", "ours_v2_beta1_simsfirst", "residual_two_phase_lin", "residual_two_phase_lin_sched", "residual_two_phase_trueg", "residual_two_phase_trueg_sched",
          "residual_two_phase_wlin", "residual_two_phase_wlin_sched", "bope_then_refine", "mobo_pick_refine"]:
    v = [(ti, r) for (mm, ti, sd), r in runs.items() if mm == m]
    if not v: continue
    byp = collections.Counter(prob[ti] for ti, r in v if stuck(r)); tot = collections.Counter(prob[ti] for ti, r in v)
    pr(f"   {m:42s} | {sum(byp.values()):3d}/{len(v)} | " + ", ".join(f"{p} {byp[p]}/{tot[p]}" for p in PROBS if tot[p]) + f" | {sum(r['r'][-1] >= 3 for _, r in v if r['r'] is not None)}")
pr("## stuck runs by task for the two arms in question: " + "; ".join(f"{m.replace('residual_two_phase_', '')}: " + str({ti: sum(stuck(runs[(m, ti, sd)]) for sd in range(20) if (m, ti, sd) in runs) for ti in range(1, 25)}) for m in ("residual_two_phase_wlin", "residual_two_phase_lin_sched", "residual_two_phase_wlin_sched")))
# ---- frozen-set arms against their floor
pr("## frozen-set arms: method | mean R100 - mean floor over tasks (range) | runs > 1 s above floor | mean floor range | (R20 - floor at 20) mean")
for m in ["random_then_pick", "random_then_pick_chal", "mobo_then_pick", "mobo_then_pick_sched", "bope_then_pick", "bope_then_pick_k30"]:
    g = []; n1 = n = 0; fl = []; g20 = []
    for ti in range(1, 25):
        v = [runs[(m, ti, sd)] for sd in range(20) if (m, ti, sd) in runs and runs[(m, ti, sd)]["floor"][-1] is not None]
        if not v or ti == 4 and "mobo" in m: continue
        f = np.array([(r["floor"][-1] + shift[ti]) / r["s"] for r in v]); rr = np.array([r["r"][-1] for r in v])
        g.append((rr - f).mean()); n1 += int((rr - f > 1).sum()); n += len(v); fl.append(f.mean())
        f20 = np.array([(r["floor"][1] + shift[ti]) / r["s"] if r["floor"][1] is not None else np.nan for r in v]); g20.append(np.nanmean(np.array([r["r"][1] for r in v]) - f20))
    if g: pr(f"   {m:24s} | {np.mean(g):.2f} ({min(g):.2f}..{max(g):.2f}) | {n1}/{n} | {min(fl):.2f}..{max(fl):.2f} | {np.nanmean(g20):.2f}; tasks within 0.3 s of floor at 20: {int(np.sum(np.array(g20) < 0.3))}/{len(g20)}")
# ---- paired comparisons
def metric(r, k): return r["r"][-1] if k == "R100" else (r["r"][1] if k == "R20" else np.minimum(r["r"], 10).mean())
def task_diff(a, b, k, ti):
    d = [metric(runs[(a, ti, sd)], k) - metric(runs[(b, ti, sd)], k) for sd in range(20) if (a, ti, sd) in runs and (b, ti, sd) in runs]
    return (np.mean(d), np.std(d, ddof=1) / np.sqrt(len(d)), len(d)) if len(d) == 20 else None
def prob_diff(a, b, k):
    D = {}
    for p in PROBS:
        v = [task_diff(a, b, k, ti) for ti in range(1, 25) if prob[ti] == p]
        if all(x is not None for x in v): D[p] = float(np.mean([x[0] for x in v]))
    return D
def wil(D):
    v = np.array(list(D.values()))
    if len(v) < 6 or np.all(v == 0): return np.nan
    return float(wilcoxon(v, mode="exact").pvalue)
def level(m, k):
    v = [np.mean([metric(runs[(m, ti, sd)], k) for sd in range(20)]) for ti in range(1, 25) if all((m, ti, sd) in runs for sd in range(20))]
    return (np.mean(v), len(v)) if v else (np.nan, 0)
pr("## levels (mean over complete tasks; s): method | tasks | R20 | R100 | AUC")
for m in ["ours_v2_beta1", "pbo_v2_beta1", "sim_design_composite_v2_beta1", "residual_two_phase_lin", "residual_two_phase_trueg", "random_then_pick", "mobo_then_pick", "bope_then_pick"] + R2:
    pr(f"   {m:42s} | {level(m, 'R100')[1]:2d} | {level(m, 'R20')[0]:5.2f} | {level(m, 'R100')[0]:5.2f} | {level(m, 'AUC')[0]:5.2f}")
FAM = ["mobo_pick_refine", "bope_then_refine", "bope_then_pick_k30", "residual_two_phase_lin", "residual_two_phase_wlin", "residual_two_phase_trueg"]
EXTRA = ["residual_two_phase_lin_sched", "residual_two_phase_wlin_sched", "residual_two_phase_trueg_sched", "random_then_pick_chal", "ours_v2_beta1_simsfirst", "sim_design_composite_v2_beta1_simsfirst", "pbo_v2_beta1"]
res = {}
pr("## ours_v2_beta1 minus baseline, per problem (D_p; negative = ours better), exact two-sided Wilcoxon over problems")
pr("   baseline | metric | " + " | ".join(PROBS) + " | mean | problems ours better/worse | p exact | n problems")
for b in FAM + EXTRA:
    for k in ("R100", "AUC", "R20"):
        D = prob_diff("ours_v2_beta1", b, k); res[(b, k)] = D
        if not D: pr(f"   {b:40s} | {k:4s} | incomplete"); continue
        v = list(D.values())
        pr(f"   {b:40s} | {k:4s} | " + " | ".join(f"{D[p]:+.2f}" if p in D else "  –  " for p in PROBS) + f" | {np.mean(v):+.2f} | {sum(x < 0 for x in v)}/{sum(x > 0 for x in v)} | {wil(D):.4f} | {len(v)}")
for k in ("R100", "AUC", "R20"):
    ps = sorted((wil(res[(b, k)]), b) for b in FAM if len(res[(b, k)]) == 8)
    adj, run_ = [], 0.0
    for i, (p, b) in enumerate(ps): run_ = max(run_, min(1.0, p * (len(ps) - i))); adj.append((b, p, run_))
    pr(f"## Holm within {k} over {len(ps)} complete comparisons of the family: " + "; ".join(f"{b.replace('residual_two_phase_', 'B3_')} p={p:.4f} adj={a:.3f}" for b, p, a in adj))
allp = sorted((wil(res[(b, k)]), b, k) for b in FAM for k in ("R100", "AUC", "R20") if len(res[(b, k)]) == 8)
run_ = 0.0; s_ = []
for i, (p, b, k) in enumerate(allp): run_ = max(run_, min(1.0, p * (len(allp) - i))); s_.append(f"{b.replace('residual_two_phase_', 'B3_')}/{k} {run_:.3f}")
pr(f"## Holm over all {len(allp)} (family x 3 metrics): " + "; ".join(s_))
# ---- other pairs for the predictions and the sims-first question
pr("## other paired contrasts (first minus second), per problem")
PAIRS = [("mobo_pick_refine", "pbo_v2_beta1", "AUC"), ("mobo_pick_refine", "pbo_v2_beta1", "R100"), ("ours_v2_beta1_simsfirst", "ours_v2_beta1", "R20"), ("ours_v2_beta1_simsfirst", "ours_v2_beta1", "AUC"), ("ours_v2_beta1_simsfirst", "ours_v2_beta1", "R100"),
         ("sim_design_composite_v2_beta1_simsfirst", "sim_design_composite_v2_beta1", "R20"), ("sim_design_composite_v2_beta1_simsfirst", "sim_design_composite_v2_beta1", "AUC"),
         ("residual_two_phase_trueg", "ours_v2_beta1", "R20"), ("residual_two_phase_trueg", "ours_v2_beta1_simsfirst", "R20"), ("residual_two_phase_trueg", "ours_v2_beta1_simsfirst", "AUC"),
         ("residual_two_phase_trueg_sched", "ours_v2_beta1", "R20"), ("residual_two_phase_trueg_sched", "ours_v2_beta1", "AUC"), ("residual_two_phase_trueg_sched", "residual_two_phase_trueg", "AUC"), ("residual_two_phase_trueg_sched", "residual_two_phase_trueg", "R20"),
         ("residual_two_phase_lin", "ours_v2_beta1_simsfirst", "R20"), ("residual_two_phase_lin", "ours_v2_beta1_simsfirst", "AUC"), ("residual_two_phase_lin_sched", "ours_v2_beta1", "R20"), ("residual_two_phase_lin_sched", "ours_v2_beta1", "AUC"),
         ("residual_two_phase_lin_sched", "residual_two_phase_lin", "AUC"), ("residual_two_phase_lin_sched", "residual_two_phase_lin", "R100"), ("residual_two_phase_wlin", "residual_two_phase_lin", "AUC"), ("residual_two_phase_wlin", "residual_two_phase_lin", "R100"),
         ("residual_two_phase_wlin_sched", "residual_two_phase_wlin", "AUC"), ("random_then_pick_chal", "random_then_pick", "R100"), ("mobo_then_pick_sched", "mobo_then_pick", "R100"), ("bope_then_refine", "bope_then_pick_k30", "R100")]
for a, b, k in PAIRS:
    D = prob_diff(a, b, k); res[(a, b, k)] = D
    if not D: pr(f"   {a} - {b} | {k} | incomplete"); continue
    v = list(D.values())
    pr(f"   {a.replace('residual_two_phase_', 'B3_')} - {b.replace('residual_two_phase_', 'B3_')} | {k} | " + " | ".join(f"{p} {D[p]:+.2f}" for p in PROBS if p in D) + f" | mean {np.mean(v):+.2f} | neg/pos {sum(x < 0 for x in v)}/{sum(x > 0 for x in v)} | p {wil(D):.4f}")
# ---- per-task tables needed for Q9, Q10
bad = [1, 2, 14, 15, 16, 20, 21, 23]
q9 = {ti: task_diff("residual_two_phase_wlin", "residual_two_phase_lin", "AUC", ti) for ti in bad}
pr("## Q9 per badly guessed task, AUC wlin - lin (mean, se):", {ti: (round(v[0], 2), round(v[1], 2)) if v else None for ti, v in q9.items()})
w = [r for (m, ti, sd), r in runs.items() if m == "residual_two_phase_wlin" and r["r"] is not None]
if w: pr(f"## Q9: wlin runs with R100 > 3 s: {sum(r['r'][-1] > 3 for r in w)}/{len(w)}; lin (round 1): {sum(r['r'][-1] > 3 for (m, ti, sd), r in runs.items() if m == 'residual_two_phase_lin')}/480; ours: {sum(r['r'][-1] > 3 for (m, ti, sd), r in runs.items() if m == 'ours_v2_beta1')}/480")
q10 = {ti: task_diff("random_then_pick_chal", "random_then_pick", "R100", ti) for ti in range(1, 25)}
if all(q10.values()): pr("## Q10 part 2: tasks with |R100 chal - round 1| < 0.2 s:", sum(abs(v[0]) < 0.2 for v in q10.values()), "/24; differences", [round(v[0], 2) for v in q10.values()])
pickle.dump({"runs": {k: {kk: vv for kk, vv in v.items() if kk in ("r", "N", "s", "bs", "hyp", "diag", "move", "first_sims")} for k, v in runs.items()}, "res": res}, open("a1_round2.pkl", "wb"))
open("a1_round2.out", "w").write("\n".join(out) + "\n")
