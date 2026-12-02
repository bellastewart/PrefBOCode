"""Read-only: DEVELOPMENT logs on lifted RE37 (v5_R3_dev; dev3/logs of the baselines agent). Per run: regret at 10..100,
split at 100, counts, simulations before the first design duel, schedule shape, stuck diagnostics (last 30 design duels:
share of the most repeated pair, plausible-set size, pair sup-distance, recommendation movement 60->100), fitted scale."""
import json, glob, os, numpy as np
D1 = "/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/"; D2 = "/global/u2/i/istewart/prefBO/baselines/dev3/logs/"
def show(p):
    L = json.load(open(p)); s = L["noise_scale_s"]; c = L["checkpoints"]; m = L["method"]["name"]
    r = [round(x["regret"] / s, 2) for x in c]; q = L["queries"]
    first_D = next((i for i, x in enumerate(q) if x["type"] == "D"), None); nS_before = sum(x["type"] == "S" for x in q[:first_D]) if first_D is not None else None
    Dq = [x for x in q if x["type"] == "D"][-30:]
    pairs = [frozenset((tuple(x["x1"]), tuple(x["x2"]))) for x in Dq]; top = max(pairs.count(p_) for p_ in set(pairs)) / len(pairs) if pairs else np.nan
    dist = np.mean([np.abs(np.array(x["x1"]) - np.array(x["x2"])).max() for x in Dq]) if Dq else np.nan
    rr = [x for x in L["rounds"] if x.get("action") == "D"][-30:]
    npl = np.mean([x["n_plausible"] for x in rr]) if rr else np.nan; nc = np.mean([x["n_cand"] for x in rr]) if rr else np.nan
    mv = float(np.abs(np.array(c[-1]["x_rec"]) - np.array(c[5]["x_rec"])).max())
    split = (round(c[-1].get("regret_gh", np.nan) / s, 2), round(c[-1].get("regret_a", np.nan) / s, 2))
    h = c[-1].get("hyper", {}).get("pref", {})
    print(f"{m:26s} s{L['seed']} d={len(c[-1]['x_rec']):2d} R={r} split(gh,a)={split} N={L['counts']} S_before_1stD={nS_before} | last30: top-pair {top:.2f} plaus {npl:.0f}/{nc:.0f} pair-dist {dist:.2f} | move60-100 {mv:.3f} | c={h.get('proxy_scale', '')}")
for p in sorted(glob.glob(D1 + "RE37_chebyshev_bump_lam3.12_L50_3231d8__ours_v3_knownS__*.json")) + sorted(glob.glob(D1 + "RE37_chebyshev_bump_lam3.12_L50_3231d8__sim_design_composite_v3_knownS__*.json"))[:3] + sorted(glob.glob(D2 + "*.json")):
    show(p)
