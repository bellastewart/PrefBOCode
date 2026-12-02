"""Fig. (column width, EXPLORATORY, not pre-registered): human comparisons (outcome + design; simulations not counted)
needed to reach regret <= eps noise scales vs design dimension d on the five held-out LIFTED problems
(seeds 0-9, 50 runs per method and d). Revised after review (notes/59).

Usage: python fig_comparisons_vs_d.py [eps ...]   (default: 2 1 3)
  eps = 2 -> fig_comparisons_vs_d.pdf (main);  eps = 1, 3 -> fig_comparisons_vs_d_eps1.pdf / _eps3.pdf (appendix).

Per run: first checkpoint (every 10 comparisons) whose recommendation has regret <= eps; censored at 100.
(a) Kaplan-Meier median of that budget, bars = bootstrap 95% CI (seeds resampled within problem, 2000 reps);
    median not reached by 100 -> open marker in the ">100" band.
(b) Mean first-hit budget with censored runs counted as 100 (restricted mean), +/- 2 SE: not tied to the
    10-comparison grid the way the median is.
(c) Fraction of runs reaching eps within 100 comparisons (Wilson 95% interval).
Reads the per-run JSON logs directly (logs.py); RE35-native rescoring as in Fig. 2. Numbers cross-checked against
analysis/r5/out/task1_revision_summary.csv (separate reader) and analysis/r5_review (independent reviewer).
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
METHODS = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope_then_refine_knownS', 'residual_two_phase_lin_knownS',
           'pbo_v3_knownS', 'pbo_v3']
J = '$\\mathcal{J}$'
LABEL = {'ours_v3_knownS': f'PM-PBO (told {J})', 'sim_design_composite_v3_knownS': f'PM-PBO-SD (told {J})',
         'bope_then_refine_knownS': f'BOPE, then refine (told {J})',
         'residual_two_phase_lin_knownS': f'Proxy + residual (told {J})',
         'pbo_v3_knownS': f'PBO (told {J})', 'pbo_v3': 'PBO (not told)'}
PLOT_METHODS = ['sim_design_composite_v3_knownS', 'ours_v3_knownS', 'pbo_v3_knownS', 'bope_then_refine_knownS',
                'residual_two_phase_lin_knownS']  # r10: user's baseline cut (pbo_v3 'not told' no longer drawn)
LABEL_R10 = {m: style.B[style.FAMILY[m]][0] for m in PLOT_METHODS}
LABEL_R10['ours_v3_knownS'] = 'PM-PBO (ours)'
XPOS = {0: 4.5, 10: 10, 20: 20, 50: 50}  # native d is 3-7 (problem-dependent); drawn at 4.5
JIT = dict(zip(METHODS, [0.92, 0.95, 0.98, 1.02, 1.05, 1.08]))
CENS_Y = 118
B = 2000


def km_median(T, E):
    T, E = np.asarray(T), np.asarray(E)
    S = 1.0
    for t in np.unique(T[E == 1]):
        S *= 1 - ((T == t) & (E == 1)).sum() / (T >= t).sum()
        if S <= 0.5 + 1e-12:
            return float(t)
    return np.inf


def wilson(k, n, z=1.96):
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h


def load():
    df = pd.concat([logs.load('v5_heldout_knownS', ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'pbo_v3']),
                    logs.load('v5_K6_baselines', ['bope_then_refine_knownS']),
                    logs.load('v5_K7_residual_knownS', ['residual_two_phase_lin_knownS'])], ignore_index=True)
    df = logs.rescore_native_optima(df)
    return df[(df.n > 0) & df.problem.isin(PROBS)]


def summarise(df, eps, rng):
    rows = []
    for (m, ld, p, s), g in df.groupby(['method', 'lift_d', 'problem', 'seed']):
        g = g.sort_values('n')
        hit = g.regret.values <= eps
        rows.append(dict(method=m, lift_d=ld, problem=p, seed=s, T=int(g.n.values[np.argmax(hit)]) if hit.any() else 100,
                         E=int(hit.any())))
    ht = pd.DataFrame(rows)
    summ = []
    for (m, ld), g in ht.groupby(['method', 'lift_d']):
        k, n = int(g.E.sum()), len(g)
        lo, hi = wilson(k, n)
        by = [(h['T'].values, h.E.values) for _, h in g.groupby('problem')]
        meds = []
        for _ in range(B):
            T, E = [], []
            for t, e in by:
                i = rng.integers(0, len(t), len(t))
                T.append(t[i]); E.append(e[i])
            md = km_median(np.concatenate(T), np.concatenate(E))
            meds.append(md if np.isfinite(md) else CENS_Y)
        mlo, mhi = np.percentile(meds, [2.5, 97.5])
        summ.append(dict(eps=eps, method=m, lift_d=ld, n=n, reached=k, frac=k / n, lo=lo, hi=hi,
                         km_median=km_median(g['T'], g.E), km_lo=mlo, km_hi=mhi,
                         mean_T=g['T'].mean(), se_T=g['T'].std(ddof=1) / np.sqrt(n)))
    return pd.DataFrame(summ)


def plot(S, eps, name):
    """r10 (notes/80): BOPE Fig. 3 family -- one row of three panels at full width, error bars, framed legend below."""
    style.apply_bope()
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(style.FULL_W, 1.45), gridspec_kw=dict(wspace=0.38))
    for m in PLOT_METHODS:
        s = S[S.method == m].sort_values('lift_d')
        x = np.array([XPOS[v] for v in s.lift_d]) * JIT[m]
        kw = style.bkw(style.FAMILY[m], label=LABEL_R10[m])
        y = s.km_median.values.astype(float)
        cens = ~np.isfinite(y)
        yp = np.where(cens, CENS_Y, y)
        a1.errorbar(x, yp, yerr=[np.maximum(yp - s.km_lo.values, 0), np.maximum(s.km_hi.values - yp, 0)], **kw)
        if cens.any():
            a1.plot(x[cens], yp[cens], linestyle='none', marker='o', markersize=3.2, markerfacecolor='white',
                    markeredgecolor=kw['color'], markeredgewidth=0.9, zorder=kw['zorder'] + 1)
        a2.errorbar(x, s.mean_T.values, yerr=2 * s.se_T.values, **kw)
        a3.errorbar(x, s.frac.values, yerr=[s.frac.values - s.lo.values, s.hi.values - s.frac.values], **kw)
    e = f'{eps:g}'
    a1.set_ylim(0, 128)
    a1.yaxis.set_major_locator(FixedLocator([0, 25, 50, 75, CENS_Y]))
    a1.set_yticklabels(['0', '25', '50', '75', '>100'])
    a1.set_ylabel('Comparisons')
    a1.set_title(f'Median comparisons to regret \u2264 {e}\nKaplan\u2013Meier, 95% CI', linespacing=1.15)
    a2.set_ylim(0, 105)
    a2.yaxis.set_major_locator(FixedLocator([0, 20, 40, 60, 80, 100]))
    a2.set_ylabel('Comparisons')
    a2.set_title(f'Mean comparisons to regret \u2264 {e}\ncensored at 100, \u00b12 SE', linespacing=1.15)
    a3.set_ylim(-0.03, 1.05)
    a3.set_ylabel('Fraction of runs')
    a3.set_title(f'Runs reaching regret \u2264 {e}\nby 100 comparisons, 95% CI', linespacing=1.15)
    for ax in (a1, a2, a3):
        ax.set_xscale('log')
        ax.xaxis.set_major_locator(FixedLocator([4.5, 10, 20, 50]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xticklabels(['native', '10', '20', '50'])
        ax.set_xlim(3.8, 60)
        ax.set_xlabel('Design dimension d')
    h, lab = a1.get_legend_handles_labels()
    a2.legend(h, lab, loc='upper center', bbox_to_anchor=(0.5, -0.31), ncol=3,
              title='All methods are given the relevant variables', title_fontsize=8)
    style.save(fig, os.path.join(OUTDIR, name), width=style.FULL_W)
    plt.close(fig)


def main():
    eps_list = [float(a) for a in sys.argv[1:]] or [2.0, 1.0, 3.0]
    df = load()
    rng = np.random.default_rng(20261201)
    allS = []
    for eps in eps_list:
        S = summarise(df, eps, rng)
        allS.append(S)
        name = 'fig_effort_vs_d' if eps == 2.0 else f'fig_effort_vs_d_eps{eps:g}'  # r10 names; old column version kept
        plot(S, eps, name)
        print(f'eps={eps}'); print(S.pivot(index='method', columns='lift_d', values='mean_T').round(1))
    pd.concat(allS).to_csv(os.path.join(OUTDIR, 'scripts', 'data_fig_comparisons_vs_d.csv'), index=False)


if __name__ == '__main__':
    main()
