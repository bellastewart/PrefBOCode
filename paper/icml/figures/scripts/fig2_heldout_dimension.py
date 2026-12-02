"""Fig. 2 (full width): final regret at 100 comparisons vs design dimension d (native, 10, 20, 50) on the five held-out
problems. Mean +/- 2 SE over seeds (paired seeds 0-9). Regret in noise scales s. Reads the per-run JSON logs directly.

RE35 native: the cached optimum was beaten (analysis_heldout a1b/a3); all arms of that cell are shifted by the same
+0.0943 s, which reproduces analysis_heldout/runs_rescored.csv exactly and extends it to the K6 / K7 arms.
K7 arms (residual_two_phase_{lin,trueg}_knownS) are drawn only when all 460 logs are readable.
Reference: thin grey line = regret of argmax g∘h (what a method that ignores a converges to), per cell, from the logs.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullLocator, LogLocator, NullFormatter  # noqa: E402

import logs  # noqa: E402
import style  # noqa: E402

OUTDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
K7 = ['residual_two_phase_lin_knownS', 'residual_two_phase_trueg_knownS']
K7_EXPECTED = 460


def load_all():
    main = logs.load('v5_heldout_knownS', ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'pbo_v3', 'bope'])
    k6 = logs.load('v5_K6_baselines', ['bope_then_refine_knownS'])
    k7 = logs.load('v5_K7_residual_knownS', K7)
    n_k7 = k7[k7.n == -1].file.nunique() if len(k7) else 0
    k7_complete = n_k7 >= K7_EXPECTED
    parts = [main, k6] + ([k7] if k7_complete else [])
    df = logs.rescore_native_optima(pd.concat(parts, ignore_index=True))
    return df, k7_complete, n_k7


def main():
    df, k7_complete, n_k7 = load_all()
    methods = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope_then_refine_knownS'] + \
              (K7 if k7_complete else []) + ['pbo_v3_knownS', 'pbo_v3', 'bope']
    refs = logs.cell_refs('v5_heldout_knownS')
    fin = df[(df.n == 100) & df.problem.isin(PROBS)]
    agg = (fin.groupby(['problem', 'lift_d', 'd', 'method']).regret
           .agg(mean='mean', se=lambda x: x.std(ddof=1) / np.sqrt(len(x)), n='count').reset_index())
    agg.to_csv(os.path.join(OUTDIR, 'scripts', 'data_fig2.csv'), index=False)
    seeds = agg.groupby('method').n.agg(['min', 'max'])
    print('seeds per cell:\n', seeds)

    style.apply_icml()
    fig, axs = plt.subplots(1, 5, figsize=(style.FULL_W, 1.6), sharey=True, gridspec_kw=dict(wspace=0.12))
    for ax, p in zip(axs, PROBS):
        r = refs[refs.problem == p].sort_values('d')
        shift = df[(df.problem == p)].groupby('lift_d').rescored_shift.first()
        floor = r.bope_floor.values + shift.reindex(r.lift_d).fillna(0).values
        ax.plot(r.d, floor, color=style.REF_GREY, lw=0.8, ls=(0, (4, 2)), zorder=1, marker=None)
        for m in methods:
            a = agg[(agg.problem == p) & (agg.method == m)].sort_values('d')
            if a.empty:
                continue
            kw = style.lkw(m)
            ax.fill_between(a.d, a['mean'] - 2 * a.se, a['mean'] + 2 * a.se, color=kw['color'], alpha=0.11,
                            lw=0, zorder=kw['zorder'] - 0.5)
            ax.plot(a.d, a['mean'], **kw)
        d0 = int(r.d.min())
        m_out = int(r.m.iloc[0]) - 1
        g = r.g.iloc[0].replace('chebyshev', 'Chebyshev').replace('target_then_min', 'target-then-min')
        ax.set_title(f'{p} ($d_0$={d0}, $m$={m_out})\n{g} $g$', fontsize=8, linespacing=1.1)
        ax.set_xscale('log')
        ax.xaxis.set_major_locator(FixedLocator([d0, 10, 20, 50]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xticklabels([f'{d0}', '10', '20', '50'])
        ax.set_xlim(d0 * 0.85, 50 * 1.18)
        ax.set_xlabel('design dimension $d$')
        ax.grid(True, which='major', axis='both')
    ax0 = axs[0]
    ax0.set_yscale('log')
    ax0.set_ylim(0.07, 60)
    ax0.yaxis.set_major_locator(FixedLocator([0.1, 0.3, 1, 3, 10, 30]))
    ax0.yaxis.set_minor_locator(NullLocator())
    ax0.set_yticklabels(['0.1', '0.3', '1', '3', '10', '30'])
    ax0.set_ylabel('regret after 100 comparisons\n[noise scales $s$, log scale]')
    axs[1].text(7 * 1.02, 10.0 * 0.86, r'argmax of $g\circ h$ (ignores $a$)', color='#666666', fontsize=7, ha='left', va='top')
    handles, labels = axs[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, -0.06), ncol=3, labelspacing=0.25, borderpad=0.3,
               frameon=True, edgecolor='#cccccc', fancybox=False)
    style.save(fig, os.path.join(OUTDIR, 'fig2_heldout_dimension'), width=style.FULL_W)
    print('K7 complete:', k7_complete, f'({n_k7}/{K7_EXPECTED} readable logs)')
    print(agg[agg.lift_d == 50].pivot_table(index='method', columns='problem', values='mean').round(2))


if __name__ == '__main__':
    main()
