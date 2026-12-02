#!/usr/bin/env python
"""Summarise the d2 / d4 replay outputs (analysis/truss_diag/out) into per-cell tables (stdout)."""
import glob
import re
import numpy as np

OUT = "/global/u2/i/istewart/prefBO/analysis/truss_diag/out"
num = lambda s: [float(v) for v in re.findall(r"-?\d+\.\d+|-?\d+", s)]  # noqa: E731


def parse_d2(f):
    L = open(f).read().splitlines()
    if len(L) < 5:
        return None
    r = {}
    for line in L:
        m = re.match(r"\s+(x_rec|argmax with true h|x_opt|centre|rec\[[^\]]+\])\s+(.*)", line)
        if m:
            parts = m.group(2).split("|")
            a = num(parts[0])
            ht, hh_sd, gg, tg = num(parts[1]), num(parts[2]), num(parts[3]), num(parts[4])
            r[m.group(1)] = dict(nlb=a[0], reg=a[1], h=ht, hh=hh_sd[:3], sd=hh_sd[3:6], gh_hat=gg[0], gh_true=gg[1], a_hat=gg[2], U_hat=gg[3])
        m = re.match(r"  y in duel features: min \[(.*)\] max \[(.*)\]; ls_y \[(.*)\] s2", line)
        if m:
            r["ymax_duel"] = num(m.group(2))
            r["ls_y"] = num(m.group(3))
    return r


for cell in ["TRUSS72_chebyshev", "TRUSS72_target_then_min", "TRUSS120_target_then_min", "TRUSS120_chebyshev", "TRUSS25_chebyshev"]:
    print(f"\n=== {cell}")
    print("arm                              seed  regret  nLB | true h(x_rec) stress/disp | ĥ(x_rec) stress/disp (sd) | ĝ(ĥ)-ĝ(h) | â(x_rec)  Û(x_rec)-Û(x*) | regret of argmax with TRUE h | max y in duels | ls_y")
    for arm in ["ours_v3_knownS", "ours_v3", "sim_design_composite_v3_knownS"]:
        agg = []
        for s in range(10):
            fs = glob.glob(f"{OUT}/d2_{cell}_{arm}_s{s}.txt")
            r = parse_d2(fs[0]) if fs else None
            if not r or "x_rec" not in r:
                print(f"{arm:32s} s{s}  (missing)")
                continue
            x, o, t = r["x_rec"], r["x_opt"], r["argmax with true h"]
            over = max(x["hh"][1] - x["h"][1], x["hh"][2] - x["h"][2])
            agg.append((x["reg"], over, x["gh_hat"] - x["gh_true"], t["reg"], x["U_hat"] - o["U_hat"]))
            print(f"{arm:32s} s{s}  {x['reg']:7.1f} {int(x['nlb']):4d} | {x['h'][1]:7.2f} {x['h'][2]:7.2f} | {x['hh'][1]:6.2f} {x['hh'][2]:6.2f} ({x['sd'][1]:.2f},{x['sd'][2]:.2f}) | {x['gh_hat']-x['gh_true']:7.2f} | {x['a_hat']:6.2f}  {x['U_hat']-o['U_hat']:7.2f} | {t['reg']:7.1f} | {r.get('ymax_duel')} | {r.get('ls_y')}")
        if agg:
            A = np.array(agg)
            print(f"{arm:32s} MEAN regret {A[:,0].mean():.1f}; mean ĥ overshoot (max over stress/disp, normalised units) {A[:,1].mean():.2f}; "
                  f"mean ĝ(ĥ)-ĝ(h) at x_rec {A[:,2].mean():.2f} latent; mean regret if TRUE h replaces ĥ in the same final model {A[:,3].mean():.1f}; "
                  f"Û(x_rec)-Û(x*) mean {A[:,4].mean():.2f}")

print("\n=== d4: outcome-GP z-scores at the recommendation (all simulator arms; (ĥ-h)/sd for stress, disp)")
rows = {}
for f in sorted(glob.glob(f"{OUT}/d4_*.txt")):
    L = open(f).read().strip()
    if not L:
        continue
    m = re.match(r"(\S+)\s+(\S+)\s+s(\d) regret\s+(-?[\d.]+) nLB\s+(\d+) minY_S \[(.*?)\] \| rec: h \[(.*?)\] ĥ \[(.*?)\] sd \[(.*?)\] z \[(.*?)\]", L)
    if not m:
        continue
    cell, arm = m.group(1), m.group(2)
    reg, minY, h, hh, z = float(m.group(4)), num(m.group(6)), num(m.group(7)), num(m.group(8)), num(m.group(10))
    rows.setdefault((cell, arm), []).append((reg, min(minY[1:]), max(hh[1] - h[1], hh[2] - h[2]), max(z[1], z[2]), max(hh[1], hh[2])))
print("cell                       arm                              mean regret | share seeds regret>centre-ish(>50 s) | share seeds ĥ overshoot>2 | mean max z | mean max ĥ_stress/disp (physical max ~1.02)")
for (cell, arm), v in sorted(rows.items()):
    A = np.array(v)
    print(f"{cell:26s} {arm:32s} {A[:,0].mean():8.1f} | {np.mean(A[:,0]>50):.1f} | {np.mean(A[:,2]>2):.1f} | {A[:,3].mean():6.1f} | {A[:,4].mean():5.2f}  | corr(log regret, overshoot) {np.corrcoef(np.log(A[:,0]+1), A[:,2])[0,1] if A[:,2].std()>0 else float('nan'):.2f}")
