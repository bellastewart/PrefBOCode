"""a5: figures H_1 (regret vs d per problem, main arms) and H_2 (g∘h / a decomposition) in the project style.
Mean ± 2 SE over seeds 0-9 at 100 comparisons (rescored). Reference levels per cell: nominal cost of ignoring a (10 s, BOPE floor),
cube-centre and best-corner regret (frozen_heldout.json). The style module has no entries for the v3/knownS/residual arms, so they
are defined here from the same colour families (ours: blue solid; sim+design: green; PBO: orange; BOPE: gold; others muted)."""
import sys, json, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/global/u2/i/istewart/prefBO/figures'); import style
style.apply()
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout'; FIG = '/global/u2/i/istewart/prefBO/figures'
R = pd.read_csv(f'{OUT}/runs_rescored.csv'); R = R[R.dir.isin(['v5_heldout_knownS', 'v5_heldout_knownS_baselines']) & (R.n == 100)]
fz = json.load(open('/global/u2/i/istewart/prefBO/results_v5/frozen_heldout.json')); HO = {(c['problem'], c['d']): c for c in fz['heldout_cells']}
R = R[[(p, d) in HO and HO[(p, d)]['g'] == g for p, d, g in zip(R.problem, R.D, R.g)]]
M = {  # label, colour, marker, linestyle, zorder
    'ours_v3_knownS': ('Ours v3, told S', '#1f6fd0', 'o', '-', 10),
    'sim_design_composite_v3_knownS': ('Sim. + design comparisons v3, told S (no outcome duels)', '#3aa58d', 'v', '--', 9),
    'ours_v3': ('Ours v3, not told S', '#6a4ce2', 'D', '-.', 8),
    'pbo_v3_knownS': ('PBO v3, told S (additive kernel)', '#e8590c', 's', '--', 7),
    'pbo_v3': ('PBO v3, not told S', '#f0a35e', 's', ':', 6),
    'residual_two_phase_trueg': ('Residual two-phase, true g (not told S)', '#6f7a86', 'P', ':', 5),
    'bope': ('BOPE', '#b8922e', '^', '--', 4),
}
PROBS = ['RE34', 'RE41', 'RE42', 'RE61', 'RE35', 'RE33']
def ms(p, m, col='regret'):
    ds = sorted(d for (q, d) in HO if q == p); mu, s2 = [], []
    for d in ds:
        x = R[(R.problem == p) & (R.D == d) & (R.method == m)].sort_values('seed')[col].values; assert len(x) == 10
        mu.append(x.mean()); s2.append(2 * x.std(ddof=1) / np.sqrt(10))
    return np.array(ds), np.array(mu), np.array(s2)
# ---- H_1
fig, axs = plt.subplots(2, 3, figsize=(style.FULL_W, 4.3), sharex=False)
for ax, p in zip(axs.flat, PROBS):
    ds = sorted(d for (q, d) in HO if q == p)
    for key, lab, col, ls in (('cost_s', 'cost of ignoring a (nominal BOPE floor)', '#999999', (0, (5, 2, 1, 2))), ('centre_s', 'cube centre', '#bbbbbb', '-'), ('corner_s', 'best cube corner', '#555555', ':')):
        ax.plot(ds, [HO[(p, d)][key] for d in ds], color=col, ls=ls, lw=0.8, marker=None, label=lab, zorder=1)
    for m, (lab, col, mk, ls, z) in M.items():
        x, mu, e = ms(p, m)
        ax.plot(x, mu, color=col, marker=mk, ls=ls, zorder=z, label=lab, markeredgecolor='white', markeredgewidth=0.4)
        ax.fill_between(x, np.maximum(mu - e, 0.03), mu + e, color=col, alpha=style.BAND_ALPHA, lw=0)
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_ylim(0.05, 60); ax.set_xticks(ds); ax.set_xticklabels([str(d) for d in ds]); ax.minorticks_off()
    sep = 'multimodal g∘h' if p == 'RE35' else ('no d = 50 cell' if p == 'RE33' else 'unimodal, separable')
    ax.set_title(f'{p} ({sep})', fontsize=7)
    ax.set_xlabel('design dimension d (first = native)')
for ax in axs[:, 0]: ax.set_ylabel('regret at 100 comparisons (s)')
h, l = axs[0, 0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.13), fontsize=6.3)
fig.suptitle('Held-out lifted tasks: regret vs d, mean ± 2 SE over seeds 0–9 (budget 100); grey: method-free reference levels', fontsize=8, y=1.0)
fig.tight_layout(); fig.savefig(f'{FIG}/H_1_regret_vs_d.png'); plt.close(fig)
# ---- H_2
fig, axs = plt.subplots(2, 3, figsize=(style.FULL_W, 4.1))
for ax, p in zip(axs.flat, PROBS):
    for m in ('ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS'):
        lab, col, mk, ls, z = M[m]
        for part, pls, pname in (('gh', '-', 'g∘h part'), ('a', ':', 'a part')):
            x, mu, e = ms(p, m, part)
            ax.plot(x, mu, color=col, marker=mk if part == 'gh' else None, ls=pls, zorder=z, label=f'{lab.split(" (")[0]}: {pname}', markeredgecolor='white', markeredgewidth=0.4)
            ax.fill_between(x, mu - e, mu + e, color=col, alpha=style.BAND_ALPHA, lw=0)
    x, mu, e = ms(p, 'bope', 'gh'); ax.plot(x, mu, color='#b8922e', ls='--', marker='^', lw=1.0, label='BOPE: g∘h part', markeredgecolor='white', markeredgewidth=0.4)
    ax.axhline(0, color='#555555', lw=0.6, ls='-'); ax.axhline(1, color='#999999', lw=0.6, ls=(0, (5, 2, 1, 2)), label='1 s')
    ds = sorted(d for (q, d) in HO if q == p)
    ax.set_xscale('log'); ax.set_xticks(ds); ax.set_xticklabels([str(d) for d in ds]); ax.minorticks_off(); ax.set_ylim(-2.5, 7.5)
    ax.set_title(p + (' (multimodal g∘h)' if p == 'RE35' else ''), fontsize=7); ax.set_xlabel('design dimension d')
fig.supylabel('regret part at 100 comparisons (s)', fontsize=8)
h, l = axs[0, 0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.12), fontsize=6.3)
fig.suptitle('Regret = g∘h part + a part; mean ± 2 SE over seeds 0–9. BOPE g∘h part < 0 at low d: it maximises g∘h and ignores a', fontsize=8, y=1.0)
fig.tight_layout(); fig.savefig(f'{FIG}/H_2_decomposition.png'); plt.close(fig)
print('written', f'{FIG}/H_1_regret_vs_d.png', f'{FIG}/H_2_decomposition.png')
