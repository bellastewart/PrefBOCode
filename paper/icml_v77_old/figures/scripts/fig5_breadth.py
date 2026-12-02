"""Fig. 5 (full width): native-dimension breadth study, 24 tasks on 8 BOCoDe problems, 20 seeds (0-19).

Per problem: paired difference ours - other (ours = ours_v2_beta1; negative = ours better), in noise scales s, for
  * final regret at 100 comparisons, and
  * area under the regret curve, reported as the mean regret over the 10 checkpoints (10, 20, ..., 100), uncapped.
Pairing: same full task key and seed. Problem is the unit: for each seed the task-level differences are averaged within
the problem; bars = mean over seeds +/- 2 SE over seeds (n = 20). Bottom row "mean over problems": mean of the 8
problem means, +/- 2 SE over problems (n = 8).
BOPE's and the oracle's differences are an order of magnitude larger, so they get their own panels with their own x
scale (shaded background); the four other comparators share one x range per metric.
RE35's cached optimum is slightly low (analysis_heldout); paired differences are unaffected (common shift).
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

import logs  # noqa: E402
import style  # noqa: E402

OUTDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OURS = 'ours_v2_beta1'
SMALL = ['pbo_v2_beta1', 'pbo_eubo', 'residual_two_phase_lin', 'mobo_pick_refine']
LARGE = ['bope', 'oracle']
TITLES = {'pbo_v2_beta1': 'matched\npreference-only BO', 'pbo_eubo': 'PBO-EUBO\n(BoTorch)',
          'residual_two_phase_lin': 'proxy + residual\n(guessed $g$)', 'mobo_pick_refine': 'Pareto pick,\nthen refine',
          'bope': 'BOPE\n(own scale)', 'oracle': 'oracle, BO on true $U$\n(own scale)'}
POOLED = 'mean (8 problems)'


def main():
    b = pd.concat([logs.load('suite_breadth', [OURS, 'pbo_v2_beta1', 'pbo_eubo', 'bope', 'oracle']),
                   logs.load('suite_baselines', ['residual_two_phase_lin']),
                   logs.load('suite_baselines2', ['mobo_pick_refine'])], ignore_index=True)
    b = b[b.n > 0]
    final = b[b.n == 100].set_index(['method', 'task_key', 'problem', 'seed']).regret
    auc = b.groupby(['method', 'task_key', 'problem', 'seed']).regret.mean()
    ncp = b.groupby(['method', 'task_key', 'seed']).n.nunique()
    assert ncp.min() == ncp.max() == 10, 'every run must have 10 checkpoints'
    rows, cnt = [], []
    for metric, ser in (('final', final), ('auc', auc)):
        w = ser.unstack('method')
        for m in SMALL + LARGE:
            diff = (w[OURS] - w[m]).dropna()
            cnt.append(dict(metric=metric, method=m, pairs=len(diff), tasks=diff.index.get_level_values('task_key').nunique(),
                            seeds=diff.index.get_level_values('seed').nunique()))
            per_seed = diff.groupby(['problem', 'seed']).mean()  # average tasks within problem
            for p, v in per_seed.groupby(level='problem'):
                rows.append(dict(metric=metric, method=m, problem=p, mean=v.mean(), se=v.std(ddof=1) / np.sqrt(len(v)), n=len(v),
                                 tasks=diff.xs(p, level='problem').index.get_level_values('task_key').nunique()))
    R = pd.DataFrame(rows)
    pooled = R.groupby(['metric', 'method'])['mean'].agg(mean='mean', se=lambda x: x.std(ddof=1) / np.sqrt(len(x)), n='count').reset_index()
    pooled['problem'] = POOLED
    R = pd.concat([R, pooled], ignore_index=True)
    R.to_csv(os.path.join(OUTDIR, 'scripts', 'data_fig5.csv'), index=False)
    print(pd.DataFrame(cnt).to_string())
    pd.set_option('display.width', 200)
    for metric in ('final', 'auc'):
        print(metric, '\n', R[R.metric == metric].pivot_table(index='problem', columns='method', values='mean').round(2))
        print(R[(R.metric == metric) & (R.problem == POOLED)][['method', 'mean', 'se']].round(3).to_string())
    # also the notes/27 convention (AUC = mean of min(r, 10)) for the cross-check in the README
    auc10 = b.assign(r=b.regret.clip(upper=10)).groupby(['method', 'task_key', 'problem', 'seed']).r.mean().unstack('method')
    chk = {m: (auc10[OURS] - auc10[m]).groupby(['problem', 'seed']).mean().groupby('problem').mean() for m in ['mobo_pick_refine', 'residual_two_phase_lin']}
    print('AUC capped at 10 (notes/27 convention):\n', pd.DataFrame(chk).round(2), '\nmean', pd.DataFrame(chk).mean().round(2).to_dict())

    probs = sorted(R[R.problem != POOLED].problem.unique())
    order = probs + [POOLED]
    ypos = {p: len(order) - 1 - i + (0 if p != POOLED else -0.4) for i, p in enumerate(order)}

    style.apply_icml()
    fig, axs = plt.subplots(2, 6, figsize=(style.FULL_W, 3.6), sharey=True,
                            gridspec_kw=dict(width_ratios=[1, 1, 1, 1, 1, 1], wspace=0.12, hspace=0.55))
    for r, metric in enumerate(('final', 'auc')):
        sub = R[R.metric == metric]
        lim_small = np.max(np.abs(sub[sub.method.isin(SMALL)][['mean']].values.ravel()) + 2 * sub[sub.method.isin(SMALL)].se.values) * 1.1
        for c, m in enumerate(SMALL + LARGE):
            ax = axs[r, c]
            s = sub[sub.method == m]
            col = style.M[m][1]
            for _, q in s.iterrows():
                y = ypos[q.problem]
                pooled_row = q.problem == POOLED
                ax.errorbar(q['mean'], y, xerr=2 * q.se, fmt='D' if pooled_row else 'o', color='black' if pooled_row else col,
                            ms=3.6 if pooled_row else 3.0, elinewidth=1.0 if pooled_row else 0.8, capsize=0, mec='white', mew=0.3, zorder=3)
            ax.axvline(0, color='#555555', lw=0.7, zorder=1)
            ax.axhline(0.3, color='#bbbbbb', lw=0.5)
            if m in SMALL:
                ax.set_xlim(-lim_small, lim_small)
                ax.set_xticks([-1, 0, 1] if lim_small < 2 else [-2, 0, 2])
            else:
                lo = min(0, (s['mean'] - 2 * s.se).min()) * 1.1
                hi = max(0, (s['mean'] + 2 * s.se).max()) * 1.1
                pad = 0.08 * (hi - lo)
                ax.set_xlim(lo - pad, hi + pad)
                ax.set_facecolor('#f3f3f3')
                ax.xaxis.set_major_locator(plt.MaxNLocator(3))
            ax.grid(True, axis='x'); ax.grid(False, axis='y')
            ax.tick_params(axis='x', labelsize=6.5)
            if r == 0:
                ax.set_title(TITLES[m], fontsize=7.5, linespacing=1.05)
        axs[r, 0].set_yticks([ypos[p] for p in order])
        axs[r, 0].set_yticklabels(order, fontsize=7)
        axs[r, 0].tick_params(axis='y', length=0)
        lab = ('(a) final regret after 100 comparisons' if metric == 'final'
               else '(b) area under the regret curve (mean regret over the 10 checkpoints)')
        axs[r, 0].text(-0.62, 1.0 if r == 1 else 1.33, lab, transform=axs[r, 0].transAxes, ha='left', va='bottom', fontsize=8,
                       fontweight='bold')
    for ax in axs[1]:
        ax.set_xlabel('ours $-$ other [$s$]', fontsize=7)
    for ax in axs[0]:
        ax.set_xlabel('')
    fig.text(0.5, -0.06, r'negative = ours better.  Dots: mean $\pm$ 2 SE over 20 seeds (tasks averaged within problem);'
             '\n' r'diamonds: mean of the 8 problem means $\pm$ 2 SE over problems.  Grey panels have their own $x$ scale.',
             ha='center', fontsize=7, linespacing=1.3)
    style.save(fig, os.path.join(OUTDIR, 'fig5_breadth'), width=style.FULL_W)


if __name__ == '__main__':
    main()
