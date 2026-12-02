"""BOPE-Fig.-3-style results figures (r10, notes/80): regret vs number of human comparisons, one panel per problem.

  fig_heldout_curves   held-out lifted problems at d = 50 (RE34, RE35, RE41, RE42, RE61; seeds 0-9), every arm
                       given the relevant variables except BOPE. Oracle (black) = proxy + residual with the true trade-off.
  fig_truss_curves     TRUSS25/72/120, confirmatory cells (two per truss), seeds 10-29, no arm given the relevant
                       variables. Per seed and truss the regret is the mean over the truss's two cells (as registered),
                       so N = 20 replications per point. 'Preference-only BO' = pbo_v2_beta1 (the stronger, 'earlier'
                       PBO that the paper's 0.94 and Table 1's 5.63 refer to).
  fig_heldout_vs_d     appendix: regret after 100 comparisons vs d (replaces the old fig2_heldout_dimension look).

Per-checkpoint regret (every 10 comparisons; outcome + design comparisons, simulations not counted) is read directly
from the run JSONs (logs.py), in noise scales; mean +/- 2 SE across seeds. Writes data_fig_regret_curves.csv.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullLocator, NullFormatter  # noqa: E402

import logs  # noqa: E402
import style  # noqa: E402

OUTDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
TRUSSES = ['TRUSS25', 'TRUSS72', 'TRUSS120']
H_METHODS = ['sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'bope_then_refine_knownS',
             'residual_two_phase_lin_knownS', 'bope', 'residual_two_phase_trueg_knownS']
T_METHODS = ['sim_design_composite_v3', 'pbo_v2_beta1', 'bope_then_refine', 'residual_two_phase_lin',
             'residual_two_phase_trueg']
LOG_TICKS = [0.1, 0.3, 1, 3, 10, 30]  # 1-3-10 steps


def load_heldout():
    df = pd.concat([logs.load('v5_heldout_knownS', ['sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'bope']),
                    logs.load('v5_K6_baselines', ['bope_then_refine_knownS']),
                    logs.load('v5_K7_residual_knownS', ['residual_two_phase_lin_knownS', 'residual_two_phase_trueg_knownS'])],
                   ignore_index=True)
    df = logs.rescore_native_optima(df)  # only RE35 native is shifted; d = 50 is unaffected
    return df[df.problem.isin(PROBS)]


def load_truss():
    df = pd.concat([logs.load('v5_truss_conf', ['sim_design_composite_v3', 'pbo_v2_beta1']),
                    logs.load('v5_truss_simbase', ['bope_then_refine', 'residual_two_phase_lin', 'residual_two_phase_trueg'])],
                   ignore_index=True)
    df = df[(df.seed >= 10) & (df.seed <= 29) & (df.n > 0)]
    # registered unit: per seed, mean over the truss's two cells
    return df.groupby(['problem', 'method', 'seed', 'n', 'd'], as_index=False).regret.mean()


def agg(df, keys):
    rows = []
    for k, g in df.groupby(keys):
        m, se2, n = logs.mean_2se(g.regret)
        rows.append(dict(zip(keys, k), mean=m, se2=se2, N=n))
    return pd.DataFrame(rows)


def setup_log(ax, lo, hi):
    ax.set_yscale('log')
    ax.set_ylim(lo, hi)
    ax.yaxis.set_major_locator(FixedLocator([t for t in LOG_TICKS if lo <= t <= hi]))
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}'))
    ax.yaxis.set_minor_locator(NullLocator())


def dodge(methods, width):
    k = len(methods)
    return {m: (i - (k - 1) / 2) * width for i, m in enumerate(methods)}


def legend_below(fig, axes, title, ncol, pad):
    h, lab = axes[0].get_legend_handles_labels()
    mid = axes[len(axes) // 2]
    mid.legend(h, lab, loc='upper center', bbox_to_anchor=(0.5 if len(axes) % 2 else -0.15, pad), ncol=ncol,
               title=title, title_fontsize=8)


def curves_figure(A, panels, methods, titles, name, ylim, ylabel, legend_title, ncol):
    style.apply_bope()
    n = len(panels)
    fig, axes = plt.subplots(1, n, figsize=(style.FULL_W, 1.45), sharey=True,
                             gridspec_kw=dict(wspace=0.12 if n > 3 else 0.10))
    dx = dodge(methods, 0.9)
    for ax, p in zip(axes, panels):
        for m in methods:
            a = A[(A.problem == p) & (A.method == m)].sort_values('n')
            ax.errorbar(a.n + dx[m], a['mean'], yerr=a.se2, **style.bkw(style.FAMILY[m]))
        setup_log(ax, *ylim)
        ax.set_xlim(4, 106)
        ax.xaxis.set_major_locator(FixedLocator([20, 40, 60, 80, 100]))
        ax.set_title(titles[p], linespacing=1.15)
        ax.set_xlabel('Comparisons')
    axes[0].set_ylabel(ylabel)
    legend_below(fig, axes, legend_title, ncol, -0.31)
    style.save(fig, os.path.join(OUTDIR, name), width=style.FULL_W)
    plt.close(fig)


def heldout_titles(df):
    refs = logs.cell_refs('v5_K7_residual_knownS')
    t = {}
    for p in PROBS:
        r = refs[(refs.problem == p) & (refs.lift_d == 50)].iloc[0]
        t[p] = f'{p} (d=50, m={int(r.m) - 1})\n{style.G_NAME[r.g]}'
    return t


def main():
    H = load_heldout()
    H50 = H[(H.lift_d == 50) & (H.n > 0)]
    AH = agg(H50, ['problem', 'method', 'n'])
    T = load_truss()
    AT = agg(T, ['problem', 'method', 'n'])
    for nm, A in [('held-out d=50', AH), ('truss', AT)]:
        print(f'== {nm}: N per point', sorted(A.N.unique()), ' y-range of means', A['mean'].min().round(3), A['mean'].max().round(2))
    print('== held-out d=50, pooled mean at x=100:'); print(H50[H50.n == 100].groupby('method').regret.mean().round(3))
    print(AH[AH.n == 100].pivot(index='method', columns='problem', values='mean').round(2))
    print('== truss, pooled mean at x=100:'); print(T[T.n == 100].groupby('method').regret.mean().round(3))
    print(AT[AT.n == 100].pivot(index='method', columns='problem', values='mean').round(2))

    curves_figure(AH, PROBS, H_METHODS, heldout_titles(H), 'fig_heldout_curves', (0.05, 60),
                  'Regret (noise scales)', 'All methods except BOPE are given the relevant variables', ncol=3)
    tt = {p: f'{p} (d={int(T[T.problem == p].d.iloc[0])}, m=3)\nChebyshev' for p in TRUSSES}
    curves_figure(AT, TRUSSES, T_METHODS, tt, 'fig_truss_curves', (2, 40), 'Regret (noise scales)',
                  'No method is given the relevant variables', ncol=3)

    # appendix: regret after 100 comparisons vs d (all four dimensions)
    Hd = H[H.n == 100]
    AD = agg(Hd, ['problem', 'method', 'd'])
    style.apply_bope()
    fig, axes = plt.subplots(1, 5, figsize=(style.FULL_W, 1.45), sharey=True, gridspec_kw=dict(wspace=0.12))
    refs = logs.cell_refs('v5_K7_residual_knownS')
    for ax, p in zip(axes, PROBS):
        for m in H_METHODS:
            a = AD[(AD.problem == p) & (AD.method == m)].sort_values('d')
            ax.errorbar(a.d, a['mean'], yerr=a.se2, **style.bkw(style.FAMILY[m]))
        d0 = int(AD[AD.problem == p].d.min())
        r = refs[(refs.problem == p) & (refs.lift_d == 0)].iloc[0]
        setup_log(ax, 0.03, 60)
        ax.set_xscale('log')
        ax.xaxis.set_major_locator(FixedLocator([d0, 10, 20, 50]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xticklabels([str(d0), '10', '20', '50'])
        ax.set_xlim(d0 * 0.85, 50 * 1.18)
        ax.set_title(f'{p} (m={int(r.m) - 1})\n{style.G_NAME[r.g]}', linespacing=1.15)
        ax.set_xlabel('Dimension d')
    axes[0].set_ylabel('Regret at 100 comp.')
    legend_below(fig, axes, 'All methods except BOPE are given the relevant variables', 3, -0.31)
    style.save(fig, os.path.join(OUTDIR, 'fig_heldout_vs_d'), width=style.FULL_W)
    plt.close(fig)

    out = pd.concat([AH.assign(figure='heldout_curves'), AT.assign(figure='truss_curves'),
                     AD.assign(figure='heldout_vs_d')])
    out.to_csv(os.path.join(OUTDIR, 'scripts', 'data_fig_regret_curves.csv'), index=False)


if __name__ == '__main__':
    main()
