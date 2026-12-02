"""Markdown appendix tables for notes/19 (every cell; raw units and noise scales)."""
import pandas as pd, numpy as np, os
O = os.path.dirname(os.path.abspath(__file__))
cs = pd.read_csv(O + "/cell_stats.csv"); F = pd.read_csv(O + "/cell_summary.csv"); H = pd.read_csv(O + "/hitting.csv")
SH = {"ours_v2_beta1": "ours", "sim_design_composite_v2_beta1": "sim+design", "pbo_v2_beta1": "PBO v2", "pbo_eubo": "PBO-EUBO", "bope": "BOPE", "oracle": "oracle", "ours_v2_beta1_exacth": "ours exact-h", "sim_design_composite_v2_beta1_exacth": "sim+design exact-h"}
L = []
CK = ["exp", "dir", "task", "budget", "n_init_sim", "c_D"]
CH = {"E1": [20, 40, 60], "E2": [20, 40, 60], "E3": [20, 40, 60, 120], "E4": [20, 40, 60], "E5": [30, 60, 100, 150]}
def hm(v, c, n): return ("cens." if not np.isfinite(v) else f"{v:.0f}") + f" ({int(c)}/{int(n)} cens.)"
for exp in ("E1", "E2", "E3", "E4", "E5"):
    L.append(f"\n### {exp}: every cell\n")
    L.append("Regret: mean ± SE in raw U units [mean ± SE in s; median in s]. Comparisons to ≤ 1 s / ≤ 3 s: median of the first checkpoint reaching it (runs censored at budget).\n")
    L.append("| task | setting | method | seeds | " + " | ".join(f"regret @{n}" for n in CH[exp]) + " | to ≤1 s | to ≤3 s | N_S / N_O / N_D | BOPE floor (s) | best corner (s) |")
    L.append("|" + " --- |" * (9 + len(CH[exp])))
    x = cs[cs.exp == exp]
    for key, g in x.groupby(CK + ["method"], sort=True):
        setting = key[1].replace("v2_", "") + (f", N_S init {key[4]}" if key[4] > 0 else "") + (f", c_D={key[5]:g}" if exp == "E4" else "")
        vals = []
        for n in CH[exp]:
            q = g[g.n_human == n].iloc[0]; vals.append(f"{q['mean']:.4f} ± {q.se:.4f} [{q.mean_s:.2f} ± {q.se_s:.2f}; {q.median_s:.2f}]")
        q = g[g.n_human == key[3]].iloc[0]
        h = H[(H.dir == key[1]) & (H.task == key[2]) & (H.budget == key[3]) & (H.n_init_sim == key[4]) & (H.c_D == key[5]) & (H.method == key[6])].iloc[0]
        f = F[(F.dir == key[1]) & (F.task == key[2]) & (F.budget == key[3]) & (F.n_init_sim == key[4]) & (F.c_D == key[5]) & (F.method == key[6])].iloc[0]
        L.append(f"| {key[2].replace(' err=0.3','')} | {setting} | {SH[key[6]]} | {int(q.n)} | " + " | ".join(vals) + f" | {hm(h.hit1_median, h.hit1_cens, h.n)} | {hm(h.hit3_median, h.hit3_cens, h.n)} | {f.N_S:.0f} / {f.N_O_mean:.1f} / {key[3]-f.N_O_mean if key[6]!='oracle' else 0:.1f} | {q.bope_floor_s:.1f} | {q.best_corner_s:.1f}{'' if True else ''} |")
open(O + "/tables_appendix.md", "w").write("\n".join(L)); print(len(L))
