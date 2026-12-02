"""Fig. 3 (single column): where the 4.70-s gap at d = 50 comes from. Horizontal waterfall from preference-only BO told S
to ours, through arms that exist in the logs (paired by seed, pooled = mean over the five held-out problems per seed):

  pbo_v3_knownS (no simulator, told S)
  -> residual_two_phase_lin   (simulator + fixed guessed linear trade-off, NOT told S)     "simulator"
  -> bope_then_refine_knownS  (simulator + S + g learned from 20 outcome comparisons, K6)  "knowing S on top"
  -> sim_design_composite_v3_knownS (ours without outcome comparisons)                       "our machinery"
  -> ours_v3_knownS                                                                          "outcome comparisons"

notes/31 sec. 4 / 4-A give 2.74 / ~1.1 / 0.82 (= btr - ours, which includes the outcome-comparison step) / 0.02.
Each step: mean over 10 seeds of the per-seed pooled paired difference, +/- 2 SE over seeds. Regret at 100 comparisons.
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
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
CHAIN = ['pbo_v3_knownS', 'residual_two_phase_lin', 'bope_then_refine_knownS', 'sim_design_composite_v3_knownS', 'ours_v3_knownS']
STEP_LABEL = ['+ simulator\n(proxy+residual)', '+ knowing $S$\n(BOPE, refine on $S$)',
              "+ our machinery\n(joint model, search)", '+ outcome\ncomparisons']
LEVEL_LABEL = {'pbo_v3_knownS': 'Pref.-only BO,\ntold $S$', 'ours_v3_knownS': 'Ours'}


def pooled(df):
    x = df[(df.n == 100) & (df.lift_d == 50) & df.problem.isin(PROBS)]
    t = x.pivot_table(index='seed', columns=['method', 'problem'], values='regret')
    return t.T.groupby(level='method').mean().T  # seed x method: mean over the five problems


def ms(v):
    v = np.asarray(v)
    return v.mean(), v.std(ddof=1) / np.sqrt(len(v)), len(v)


def main():
    df = pd.concat([logs.load('v5_heldout_knownS', ['pbo_v3_knownS', 'sim_design_composite_v3_knownS', 'ours_v3_knownS']),
                    logs.load('v5_heldout_knownS_baselines', ['residual_two_phase_lin']),
                    logs.load('v5_K6_baselines', ['bope_then_refine_knownS'])], ignore_index=True)
    P = pooled(df)
    counts = df[(df.n == 100) & (df.lift_d == 50) & df.problem.isin(PROBS)].groupby(['method', 'problem']).seed.nunique()
    assert counts.min() == counts.max() == 10, counts
    lev = {m: ms(P[m]) for m in CHAIN}
    steps = [ms(P[a] - P[b]) for a, b in zip(CHAIN[:-1], CHAIN[1:])]
    total = ms(P[CHAIN[0]] - P[CHAIN[-1]])
    rows = [dict(kind='level', what=m, mean=lev[m][0], se=lev[m][1], n=lev[m][2]) for m in CHAIN]
    rows += [dict(kind='step', what=f'{a} -> {b}', mean=s[0], se=s[1], n=s[2]) for (a, b), s in zip(zip(CHAIN[:-1], CHAIN[1:]), steps)]
    rows += [dict(kind='total', what=f'{CHAIN[0]} - {CHAIN[-1]}', mean=total[0], se=total[1], n=total[2])]
    # extra numbers for the README cross-check against notes/31
    extra = {'btr - ours (notes 4-A: +0.82 +/- 0.19)': ms(P['bope_then_refine_knownS'] - P['ours_v3_knownS']),
             'sim_design - ours (notes: +0.02 +/- 0.08)': ms(P['sim_design_composite_v3_knownS'] - P['ours_v3_knownS']),
             'pbo_knownS - btr (notes 4-A: +3.88 +/- 0.27)': ms(P['pbo_v3_knownS'] - P['bope_then_refine_knownS']),
             'pbo_knownS - residual_lin (notes 4: +2.74 +/- 0.13)': ms(P['pbo_v3_knownS'] - P['residual_two_phase_lin']),
             'residual_lin - btr (notes 4: ~1.1 via splice)': ms(P['residual_two_phase_lin'] - P['bope_then_refine_knownS'])}
    k7 = logs.load('v5_K7_residual_knownS', ['residual_two_phase_lin_knownS', 'residual_two_phase_trueg_knownS'])
    if k7[k7.n == -1].file.nunique() >= 460:
        Pk = pooled(k7)
        for m in Pk:
            extra[f'{m} level'] = ms(Pk[m])
            extra[f'{m} - ours'] = ms(Pk[m] - P['ours_v3_knownS'])
    for k, v in extra.items():
        rows.append(dict(kind='check', what=k, mean=v[0], se=v[1], n=v[2]))
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(OUTDIR, 'scripts', 'data_fig3.csv'), index=False)
    print(out.round(3).to_string())

    # ---------------------------------------------------------------- draw (horizontal waterfall)
    style.apply_icml()
    fig, ax = plt.subplots(figsize=(style.COL_W, 2.45))
    y = np.arange(6)[::-1]  # top: start level, then 4 steps, bottom: end level
    h = 0.62
    start, end = lev[CHAIN[0]], lev[CHAIN[-1]]
    ax.barh(y[0], start[0], height=h, color=style.PBO, alpha=0.9, lw=0)
    ax.errorbar(start[0], y[0], xerr=2 * start[1], fmt='none', ecolor='black', elinewidth=0.7, capsize=1.8)
    cur = start[0]
    for k, (s, lab) in enumerate(zip(steps, STEP_LABEL)):
        nxt = lev[CHAIN[k + 1]][0]
        ax.barh(y[k + 1], cur - nxt, left=nxt, height=h, color='#9e9e9e', lw=0)
        ax.plot([cur, cur], [y[k] - h / 2, y[k + 1] + h / 2], color='#777777', lw=0.5, ls=':')
        txt = f'$-${s[0]:.2f} $\\pm$ {2 * s[1]:.2f}'
        ax.text(cur + 0.08, y[k + 1], txt, va='center', ha='left', fontsize=7)
        cur = nxt
    ax.plot([cur, cur], [y[4] - h / 2, y[5] + h / 2], color='#777777', lw=0.5, ls=':')
    ax.barh(y[5], end[0], height=h, color=style.OURS, lw=0)
    ax.errorbar(end[0], y[5], xerr=2 * end[1], fmt='none', ecolor='black', elinewidth=0.7, capsize=1.8)
    ax.text(start[0] + 2 * start[1] + 0.08, y[0], f'{start[0]:.2f}', va='center', fontsize=7)
    ax.text(end[0] + 2 * end[1] + 0.08, y[5], f'{end[0]:.2f}', va='center', fontsize=7)
    ax.set_yticks(y)
    ax.set_yticklabels([LEVEL_LABEL[CHAIN[0]]] + STEP_LABEL + [LEVEL_LABEL[CHAIN[-1]]], fontsize=7, linespacing=1.0)
    ax.tick_params(axis='y', length=0)
    ax.set_xlim(0, 6.9)
    ax.set_xlabel('regret at $d=50$, 100 comparisons [$s$]')
    ax.grid(True, axis='x'); ax.grid(False, axis='y')
    ax.set_title(f'gap {total[0]:.2f} $\\pm$ {2 * total[1]:.2f} $s$ (mean $\\pm$ 2 SE)', fontsize=7.5, loc='left')
    style.save(fig, os.path.join(OUTDIR, 'fig3_decomposition'), width=style.COL_W)


if __name__ == '__main__':
    main()
