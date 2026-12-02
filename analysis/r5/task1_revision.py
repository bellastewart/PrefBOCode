"""Task 1 revision after review (notes/59), EXPLORATORY. For eps in {1, 2, 3}, per method and d level:
  - KM median of first-hit budget (censored at 100) with a bootstrap 95% CI (seeds resampled within problem, 2000 reps);
  - mean first-hit budget with censored runs counted as 100 (= restricted mean at 100 for this design) +/- SE;
  - paired change d=50 minus native, paired by (problem, seed), mean +/- SE over the 50 pairs;
  - runs reaching eps by 100.
Checkpoint grid = 10 comparisons, so all budgets are multiples of 10."""
import os

import numpy as np
import pandas as pd

from task1_effort_to_eps import hit_times, km_median, rescore

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
METHODS = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope_then_refine_knownS', 'residual_two_phase_lin_knownS',
           'pbo_v3_knownS', 'pbo_v3', 'ours_v3', 'sim_design_composite_v3']
LEV = [0, 10, 20, 50]
B = 2000


def boot_km(g, rng):
    """g: rows of one method x level (5 problems x 10 seeds). Percentile CI of the KM median (inf -> 999)."""
    by = [h for _, h in g.groupby('problem')]
    meds = []
    for _ in range(B):
        T, E = [], []
        for h in by:
            i = rng.integers(0, len(h), len(h))
            T.append(h.Thit.values[i]); E.append(h.event.values[i])
        m = km_median(np.concatenate(T), np.concatenate(E))
        meds.append(999 if not np.isfinite(m) else m)
    return np.percentile(meds, [2.5, 97.5])


def main():
    cp = pd.read_csv(os.path.join(OUT, 'checkpoints.csv'))
    cp = cp[cp.dir.isin(['v5_heldout_knownS', 'v5_K6_baselines', 'v5_K7_residual_knownS']) & cp.problem.isin(PROBS)
            & cp.method.isin(METHODS)]
    cp = rescore(cp)
    rng = np.random.default_rng(20261201)
    rows, lines = [], []
    for eps in [1.0, 2.0, 3.0]:
        ht = hit_times(cp, eps)
        for m in METHODS:
            for lev in LEV:
                g = ht[(ht.method == m) & (ht.lift_d == lev)]
                lo, hi = boot_km(g, rng)
                rows.append(dict(eps=eps, method=m, lift_d=lev, n=len(g), reached=int(g.event.sum()),
                                 km_median=km_median(g.Thit, g.event), km_lo=lo, km_hi=hi,
                                 mean_T=g.Thit.mean(), se_T=g.Thit.std(ddof=1) / np.sqrt(len(g))))
            a = ht[(ht.method == m) & (ht.lift_d == 0)].set_index(['problem', 'seed']).Thit
            b = ht[(ht.method == m) & (ht.lift_d == 50)].set_index(['problem', 'seed']).Thit
            dlt = (b - a).dropna()
            rows[-1].update(paired_50_minus_native=dlt.mean(), paired_se=dlt.std(ddof=1) / np.sqrt(len(dlt)), n_pairs=len(dlt))
    S = pd.DataFrame(rows)
    S.to_csv(os.path.join(OUT, 'task1_revision_summary.csv'), index=False)
    for eps in [1.0, 2.0, 3.0]:
        lines.append(f'\n== eps = {eps}: reached/50 | KM median [boot 95% CI] | mean first-hit (censored=100) +/- SE')
        for m in METHODS:
            s = S[(S.eps == eps) & (S.method == m)].sort_values('lift_d')
            cells = []
            for _, r in s.iterrows():
                md = '>100' if not np.isfinite(r.km_median) else f'{r.km_median:.0f}'
                ci = '[' + ', '.join('>100' if v >= 999 else f'{v:.0f}' for v in (r.km_lo, r.km_hi)) + ']'
                cells.append(f'{r.reached:2d} | {md} {ci} | {r.mean_T:.1f}+-{r.se_T:.1f}')
            last = s.iloc[-1]
            lines.append(f'{m:32s} ' + '  ||  '.join(cells) +
                         f'   ## paired 50-native: {last.paired_50_minus_native:+.1f}+-{last.paired_se:.1f} (n={last.n_pairs})')
    txt = '\n'.join(lines)
    print(txt)
    open(os.path.join(OUT, 'task1_revision.txt'), 'w').write(txt + '\n')


if __name__ == '__main__':
    main()
