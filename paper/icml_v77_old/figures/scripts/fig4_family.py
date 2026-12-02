"""Fig. 4 (full width): regret vs human comparisons (checkpoints every 10) at d = 50 for the family of simulator +
told-S hybrids and preference-only BO told S. Mean +/- 2 SE over seeds 0-9.

Panel rule (stated, applied by the script): among the five held-out problems, the problems with the largest, the median
and the smallest gap btr - ours (bope_then_refine_knownS minus ours_v3_knownS, regret at 100 comparisons, d = 50),
ordered largest -> smallest; plus a pooled panel (per seed, mean over the five problems).
K7 arms (residual_two_phase_{lin,trueg}_knownS) are drawn only when all 460 logs are readable.
K6b sensitivity arm (bope_then_refine_knownS_o40, v5_K6b_btr_o40) drawn as a lighter BtR when all 230 logs are readable.
Reference: thin grey line = regret of argmax g∘h (ignoring a), ~10 s by construction of the tasks.
No oracle (BO on true U) arm was run on the held-out cells, so none is drawn.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullLocator  # noqa: E402

import logs  # noqa: E402
import style  # noqa: E402

OUTDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
K7 = ['residual_two_phase_lin_knownS', 'residual_two_phase_trueg_knownS']
K6B = 'bope_then_refine_knownS_o40'  # sensitivity arm: BtR freezing g after 40 (not 20) outcome comparisons


def main():
    df = pd.concat([logs.load('v5_heldout_knownS', ['ours_v3_knownS', 'pbo_v3_knownS']),
                    logs.load('v5_K6_baselines', ['bope_then_refine_knownS'])], ignore_index=True)
    k7 = logs.load('v5_K7_residual_knownS', K7)
    k7_complete = k7[k7.n == -1].file.nunique() >= 460
    if k7_complete:
        df = pd.concat([df, k7], ignore_index=True)
    k6b = logs.load('v5_K6b_btr_o40', [K6B])
    k6b_complete = len(k6b) > 0 and k6b[k6b.n == -1].file.nunique() >= 230
    if k6b_complete:
        df = pd.concat([df, k6b], ignore_index=True)
    df = df[(df.lift_d == 50) & df.problem.isin(PROBS) & (df.n > 0)]
    methods = ['ours_v3_knownS', 'bope_then_refine_knownS'] + ([K6B] if k6b_complete else []) + \
              (K7 if k7_complete else []) + ['pbo_v3_knownS']

    fin = df[df.n == 100].pivot_table(index='problem', columns='method', values='regret')
    gap = (fin['bope_then_refine_knownS'] - fin['ours_v3_knownS']).sort_values(ascending=False)
    chosen = [gap.index[0], gap.index[len(gap) // 2], gap.index[-1]]
    print('btr - ours at 100, d=50:', gap.round(2).to_dict(), '-> panels', chosen)

    pooled = df.groupby(['method', 'seed', 'n']).regret.mean().reset_index().assign(problem='pooled')
    data = pd.concat([df[['method', 'seed', 'n', 'regret', 'problem']], pooled], ignore_index=True)
    agg = data.groupby(['problem', 'method', 'n']).regret.agg(mean='mean', se=lambda x: x.std(ddof=1) / np.sqrt(len(x)),
                                                              k='count').reset_index()
    agg.to_csv(os.path.join(OUTDIR, 'scripts', 'data_fig4.csv'), index=False)
    print('seeds per point:', agg.k.min(), '-', agg.k.max())
    refs = logs.cell_refs('v5_heldout_knownS')
    refs = refs[refs.lift_d == 50].set_index('problem').bope_floor

    style.apply_icml()
    panels = chosen + ['pooled']
    fig, axs = plt.subplots(1, 4, figsize=(style.FULL_W, 1.6), sharey=True, gridspec_kw=dict(wspace=0.1))
    for ax, p in zip(axs, panels):
        fl = refs[PROBS].mean() if p == 'pooled' else refs[p]
        ax.axhline(fl, color=style.REF_GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
        for m in methods:
            a = agg[(agg.problem == p) & (agg.method == m)].sort_values('n')
            kw = style.lkw(m)
            ax.fill_between(a.n, a['mean'] - 2 * a.se, a['mean'] + 2 * a.se, color=kw['color'], alpha=0.12, lw=0,
                            zorder=kw['zorder'] - 0.5)
            ax.plot(a.n, a['mean'], **kw)
        if p == 'pooled':
            ax.set_title('pooled over the 5 problems,\n$d=50$', fontsize=7.5, linespacing=1.1)
        else:
            which = {chosen[0]: 'largest', chosen[1]: 'median', chosen[2]: 'smallest'}[p]
            ax.set_title(f'{p}, $d=50$ ({which} gap)\nrefine $-$ ours $= {gap[p]:+.2f}\\,s$', fontsize=7.5, linespacing=1.1)
        ax.set_xlabel('human comparisons')
        ax.set_xticks([10, 30, 50, 70, 100])
        ax.set_xlim(7, 103)
    axs[0].set_yscale('log')
    axs[0].set_ylim(0.07, 60)
    axs[0].yaxis.set_major_locator(FixedLocator([0.1, 0.3, 1, 3, 10, 30]))
    axs[0].yaxis.set_minor_locator(NullLocator())
    axs[0].set_yticklabels(['0.1', '0.3', '1', '3', '10', '30'])
    axs[0].set_ylabel('regret of recommendation\n[noise scales $s$, log scale]')
    h, l = axs[0].get_legend_handles_labels()
    h.append(plt.Line2D([], [], color=style.REF_GREY, lw=0.8, ls=(0, (4, 2))))
    l.append(r'argmax of $g\circ h$ (ignores $a$)')
    fig.legend(h, l, loc='upper center', bbox_to_anchor=(0.5, -0.08), ncol=3, frameon=True, edgecolor='#cccccc', fancybox=False, labelspacing=0.25, borderpad=0.3)
    style.save(fig, os.path.join(OUTDIR, 'fig4_family'), width=style.FULL_W)
    print('K7 complete:', k7_complete, '| K6b complete:', k6b_complete)
    if k6b_complete:
        P = df[df.n == 100].groupby(['method', 'seed']).regret.mean().unstack('method')
        dd = P[K6B] - P['ours_v3_knownS']
        print(f'K6b pooled {P[K6B].mean():.2f}; K6b - ours {dd.mean():+.4f} +/- {dd.std(ddof=1) / np.sqrt(len(dd)):.4f} (SE), '
              f'{(dd > 0).sum()}/{len(dd)} seeds ours better; per problem:',
              fin.get(K6B, pd.Series(dtype=float)).round(2).to_dict())
    print(agg[agg.problem == 'pooled'].pivot_table(index='n', columns='method', values='mean').round(2))


if __name__ == '__main__':
    main()
