"""Verdicts on Q1-Q10 of notes/21 (round 2) from a1_round2.pkl, plus the size of the stuck-run effect."""
import pickle, numpy as np, collections
d = pickle.load(open("a1_round2.pkl", "rb")); res, runs = d["res"], d["runs"]
O = "ours_v2_beta1"; B3 = "residual_two_phase_"
def cnt(D, f): return sum(bool(f(v)) for v in D.values()), len(D)
def show(D): return ", ".join(f"{k} {v:+.2f}" for k, v in D.items())
def line(q, txt, ok): print(f"{q}: {txt} -> {'HOLDS' if ok else 'FAILS'}")
D = res[("mobo_pick_refine", "R100")]; a, n = cnt(D, lambda v: abs(v) < 0.3); b = cnt(D, lambda v: v <= -0.3)[0]; c = cnt(D, lambda v: v >= 0.3)[0]
line("Q1", f"R100 ours - mobo_pick_refine: |D_p|<0.3 on {a}/{n}; ours better by >=0.3 on {b}, worse on {c} [{show(D)}]", a >= 6)
D = res[("mobo_pick_refine", "AUC")]; a, n = cnt(D, lambda v: v <= -0.5); line("Q2", f"AUC: ours better by >=0.5 on {a}/{n} [{show(D)}]", a >= 6)
D = res[("mobo_pick_refine", "pbo_v2_beta1", "AUC")]; a, n = cnt(D, lambda v: v > 0); line("Q3", f"AUC mobo_pick_refine - pbo_v2_beta1 > 0 on {a}/{n} [{show(D)}]", a >= 5)
D = res[("bope_then_refine", "R100")]; a, n = cnt(D, lambda v: abs(v) < 0.3); b = cnt(D, lambda v: v <= -0.3)[0]; c = cnt(D, lambda v: v >= 0.3)[0]
line("Q4a", f"R100 ours - bope_then_refine: |D_p|<0.3 on {a}/{n}; ours better by >=0.3 on {b}, worse on {c} [{show(D)}]", a >= 6)
D = res[("bope_then_refine", "AUC")]; a, n = cnt(D, lambda v: v <= -0.5); line("Q4b", f"AUC: ours better by >=0.5 on {a}/{n} [{show(D)}]", a >= 6)
D = res[("bope_then_pick_k30", "R100")]; a, n = cnt(D, lambda v: v <= -0.3); line("Q5", f"R100: ours better than k30 by >=0.3 on {a}/{n} [{show(D)}]", a >= 5)
D = res[("ours_v2_beta1_simsfirst", O, "R20")]; a, n = cnt(D, lambda v: abs(v) < 0.5); b = cnt(D, lambda v: v <= -0.5)[0]
line("Q6", f"R20 simsfirst - ours: |D_p|<0.5 on {a}/{n}; simsfirst better by >=0.5 on {b} [{show(D)}]", a >= 5)
D = res[(B3 + "trueg", "R20")]; a, n = cnt(D, lambda v: v >= 0.5); D2 = res[(B3 + "trueg_sched", B3 + "trueg", "AUC")]; a2, n2 = cnt(D2, lambda v: abs(v) < 0.3); w2 = cnt(D2, lambda v: v >= 0.3)[0]
line("Q7a", f"R20: trueg better than ours by >=0.5 on {a}/{n} [{show(D)}]", a >= 5); line("Q7b", f"AUC trueg_sched within 0.3 of trueg on {a2}/{n2}; worse by >=0.3 on {w2} [{show(D2)}]", a2 >= 6)
D = res[(B3 + "lin_sched", B3 + "lin", "AUC")]; a, n = cnt(D, lambda v: v >= 0.3); line("Q8", f"AUC lin_sched worse than lin by >=0.3 on {a}/{n} [{show(D)}]", a >= 5)
# ---- stuck-run arithmetic
def stuck(r): return r["r"] is not None and r["r"][-1] >= 1.0 and np.abs(r["r"][5:] - r["r"][-1]).max() < 0.25 and r["move"] < 0.05
print("\narm | stuck runs | mean R100 all | mean R100 of stuck | mean R100 of the others | contribution of stuck runs to the mean (s)")
for m in [O, "pbo_v2_beta1", B3 + "lin", B3 + "lin_sched", B3 + "wlin", B3 + "wlin_sched", B3 + "trueg", B3 + "trueg_sched", "bope_then_refine", "mobo_pick_refine", "ours_v2_beta1_simsfirst"]:
    v = [r for (mm, ti, sd), r in runs.items() if mm == m and r["r"] is not None]
    if not v: continue
    st = [r["r"][-1] for r in v if stuck(r)]; ot = [r["r"][-1] for r in v if not stuck(r)]
    print(f"{m:36s} | {len(st):3d}/{len(v)} | {np.mean(st + ot):.2f} | {np.mean(st) if st else float('nan'):.2f} | {np.mean(ot):.2f} | {np.mean(st + ot) - np.mean(ot):+.2f}")
print("\nbope_then_refine fitted scale c (median, 10-90 %):", np.round(np.percentile([r["bs"].get("proxy_scale_final", np.nan) for (m, ti, sd), r in runs.items() if m == "bope_then_refine"] or [np.nan], [50, 10, 90]), 2))
for m in ("mobo_pick_refine",):
    v = [r["bs"] for (mm, ti, sd), r in runs.items() if mm == m]
    if v: print("mobo_pick_refine n_pick used:", collections.Counter(b.get("n_pick") for b in v), "front size range", min(b["n_front"] for b in v), max(b["n_front"] for b in v), "stage-1 failures", sum(b.get("stage1_failures", 0) for b in v))
