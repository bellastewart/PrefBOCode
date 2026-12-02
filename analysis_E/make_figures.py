"""Figures E_1..E_3 in the project's style (figures/style.py is imported, not copied). Mean ± 2 SE over seeds; regret in noise scales s."""
import sys, os, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "/global/u2/i/istewart/prefBO/figures"); import style
style.apply()
O = os.path.dirname(os.path.abspath(__file__)); FIG = "/global/u2/i/istewart/prefBO/figures/"
cs = pd.read_csv(O + "/cell_stats.csv")
XH = "ours_v2_beta1_exacth"
def kw(m):
    if m == XH:   # ablation, not in the style table: ours' colour, open marker, dotted (local to these figures)
        return dict(label="Ours v2 with exact $h$ (ablation)", color="#1f6fd0", marker="o", linestyle=":", zorder=7, markerfacecolor="white", markeredgecolor="#1f6fd0", markeredgewidth=0.8)
    return style.line_kwargs(m)
def refs(ax, x, floor=True, corner=True, floor_range=None):
    if corner:
        l, c, ls = style.REFS["best_corner_regret"]; ax.axhline(x.best_corner_s.iloc[0], color=c, linestyle=ls, linewidth=0.9, label=l, zorder=1)
    if floor and x.bope_floor_s.iloc[0] > 0:
        l, c, ls = style.REFS["bope_floor"]; ax.axhline(x.bope_floor_s.iloc[0], color=c, linestyle=ls, linewidth=0.9, label=l, zorder=1)
def legend(fig, axes, ncol=3, y=0.0):
    h, l = [], []
    for ax in np.ravel(axes):
        for hh, ll in zip(*ax.get_legend_handles_labels()):
            if ll not in l: h.append(hh); l.append(ll)
    order = [style.METHODS[m][0] for m in style.ORDER]
    idx = sorted(range(len(l)), key=lambda i: (order.index(l[i]) if l[i] in order else (50 if "exact" in l[i] else 99)))
    fig.legend([h[i] for i in idx], [l[i] for i in idx], loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol)
# ---------- Figure 1: E1 regret curves, native d, 20 seeds
M1 = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "bope", "pbo_eubo", "oracle"]
fig, axes = plt.subplots(2, 2, figsize=(style.FULL_W, 4.6), sharex=True)
for i, prob in enumerate(("RE37", "RE33")):
    for j, lam in enumerate((1, 0)):
        ax = axes[j, i]; x = cs[(cs.exp == "E1") & cs.task.str.startswith(prob) & cs.task.str.contains(f"lam={lam} ")]
        for m in M1:
            y = x[x.method == m].sort_values("n_human"); ax.plot(y.n_human, y.mean_s, **kw(m), markevery=2)
            ax.fill_between(y.n_human, np.maximum(y.mean_s - 2 * y.se_s, 1e-3), y.mean_s + 2 * y.se_s, color=kw(m)["color"], alpha=style.BAND_ALPHA, linewidth=0)
        refs(ax, x); ax.set_yscale("symlog", linthresh=0.1); ax.set_ylim(0, 30); ax.set_yticks([0, 0.1, 1, 3, 10]); ax.set_yticklabels(["0", "0.1", "1", "3", "10"])
        n = int(x.n.min())
        ax.set_title(f"{prob}, bump $a$ on 4 coords, $\\lambda={lam}$, $d=4$ ({n} seeds)" + ("" if lam else "\nfails the task-screening rule (not counted)"))
        if j == 1: ax.set_xlabel("human comparisons")
        if i == 0: ax.set_ylabel("simple regret / noise scale $s$")
legend(fig, axes, ncol=2, y=0.02); fig.tight_layout(); fig.savefig(FIG + "E_1_native_regret_curves.png"); plt.close(fig)
# ---------- Figure 2: E5, regret against d at 60 and 150 comparisons
ARMS = [("bump[1] lam=2", "$d_a=1$, $\\lambda=2$"), ("bump[0,1] lam=2", "$d_a=2$, $\\lambda=2$"), ("bump[0,1,2,3] lam=2", "$d_a=4$, $\\lambda=2$"), ("held-back lam=1", "held-back $a$, $\\lambda=1$\n(fails screening)")]
M2 = ["ours_v2_beta1", XH, "pbo_v2_beta1", "pbo_eubo", "bope"]; DS = [4, 10, 20, 50]
fig, axes = plt.subplots(2, 4, figsize=(style.FULL_W, 4.3), sharex=True, sharey=True)
for j, (key, lab) in enumerate(ARMS):
    for i, nh in enumerate((60, 150)):
        ax = axes[i, j]; x = cs[(cs.exp == "E5") & cs.task.str.contains(key, regex=False) & (cs.n_human == nh) & (cs.n_init_sim == -1)]
        for m in M2:
            y = x[x.method == m].sort_values("d"); pos = np.arange(len(y))
            ax.errorbar(pos, y.mean_s, yerr=2 * y.se_s, capsize=1.5, elinewidth=0.7, **kw(m))
        y = x[x.method == "bope"].sort_values("d"); pos = np.arange(len(y))
        l, c, ls = style.REFS["best_corner_regret"]; ax.plot(pos, y.best_corner_s, color=c, linestyle=ls, linewidth=0.9, label=l, zorder=1)
        l, c, ls = style.REFS["bope_floor"]; ax.plot(pos, y.bope_floor_s, color=c, linestyle=ls, linewidth=0.9, label=l + " (cached point)", zorder=1)
        ax.set_yscale("symlog", linthresh=0.3); ax.set_ylim(0, 45); ax.set_yticks([0, 0.3, 1, 3, 10, 30]); ax.set_yticklabels(["0", "0.3", "1", "3", "10", "30"])
        ax.set_xticks(pos); ax.set_xticklabels([str(d) for d in DS])
        if i == 0: ax.set_title(lab)
        if i == 1: ax.set_xlabel("design dimension $d$")
        if j == 0: ax.set_ylabel(f"regret / $s$ at {nh} comp.")
legend(fig, axes, ncol=3, y=0.02); fig.suptitle("E5: lifted RE37 (a different task at each $d$), 10 seeds per point, mean $\\pm$ 2 SE", y=0.995, fontsize=8)
fig.tight_layout(); fig.savefig(FIG + "E_2_dimension_E5.png"); plt.close(fig)
# ---------- Figure 3: E2, regret at 60 against initial simulations
fig, axes = plt.subplots(2, 3, figsize=(style.FULL_W, 4.0), sharey="row")
NS = {10: [(-1, "2(d+1)"), (100, "10d"), (300, "30d")], 20: [(-1, "2(d+1)"), (200, "10d"), (600, "30d")], 50: [(-1, "2(d+1)"), (500, "10d")]}
for i, prob in enumerate(("RE37", "RE33")):
    for j, d in enumerate((10, 20, 50)):
        ax = axes[i, j]; x = cs[(cs.exp == "E2") & cs.task.str.startswith(prob) & cs.task.str.contains(f"lift{d} ") & (cs.n_human == 60)]
        pos = np.arange(len(NS[d]))
        for m in ("ours_v2_beta1", "sim_design_composite_v2_beta1"):
            y = [x[(x.method == m) & (x.n_init_sim == n)].iloc[0] for n, _ in NS[d]]
            ax.errorbar(pos, [q.mean_s for q in y], yerr=[2 * q.se_s for q in y], capsize=1.5, elinewidth=0.7, **kw(m))
        for m in ("pbo_v2_beta1", XH):   # no simulator / exact simulator: horizontal levels with a 2 SE band
            q = x[(x.method == m) & (x.n_init_sim == -1)].iloc[0]; k = kw(m); k.pop("marker"); [k.pop(a, None) for a in ("markerfacecolor", "markeredgecolor", "markeredgewidth")]
            ax.axhline(q.mean_s, **k); ax.axhspan(q.mean_s - 2 * q.se_s, q.mean_s + 2 * q.se_s, color=k["color"], alpha=style.BAND_ALPHA, linewidth=0)
        refs(ax, x, floor=False); ax.set_xticks(pos); ax.set_xticklabels([l for _, l in NS[d]]); ax.set_xlim(-0.4, 2.4); ax.set_ylim(0, 8.5)
        ax.set_title(f"{prob}, lifted $d={d}$ (BOPE: {x[(x.method=='bope')&(x.n_init_sim==-1)].mean_s.iloc[0]:.0f} $s$)")
        if i == 1: ax.set_xlabel("initial simulations")
        if j == 0: ax.set_ylabel("regret / $s$ at 60 comp.")
legend(fig, axes, ncol=2, y=0.02); fig.suptitle("E2: regret at 60 comparisons against initial simulations; 10 seeds per point, mean $\\pm$ 2 SE; BOPE is off scale", y=0.995, fontsize=8); fig.tight_layout(); fig.savefig(FIG + "E_3_simulation_budget_E2.png"); plt.close(fig)
print("ok")
