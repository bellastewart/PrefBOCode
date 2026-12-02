"""Task 1 (EXPLORATORY, specified in PRESPEC_task1.md before computing): comparisons needed to reach regret <= eps
vs d on the five held-out lifted problems. First-hit time T_eps over checkpoints 10..100, censored at 100.
Summaries per method x d level: fraction reached by 100 (Wilson 95% CI) and Kaplan-Meier median of T_eps."""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
EPS = [1.0, 2.0, 3.0]
METHODS = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope_then_refine_knownS', 'pbo_v3_knownS', 'pbo_v3',
           'bope', 'ours_v3', 'sim_design_composite_v3']
OPT_CHECK = '/global/u2/i/istewart/prefBO/analysis_heldout/optimum_check.csv'


def rescore(df):
    oc = pd.read_csv(OPT_CHECK)
    oc = oc[oc.improvement_s > 1e-9]
    df = df.copy()
    for _, r in oc.iterrows():
        ld = 0 if pd.isna(r.lift_d) or r.lift_d == '' else int(r.lift_d)
        m = (df.problem == r.problem) & (df.g == r.g) & np.isclose(df.lam, r.lam) & (df.lift_d == ld)
        df.loc[m, 'regret'] += r.improvement_s
        print(f'rescored {r.problem} lift_d={ld}: +{r.improvement_s:.4f} on {m.sum()} rows')
    return df


def hit_times(df, eps):
    """per run: first n with regret<=eps (T, event=1) else (100, 0); and settled time."""
    rows = []
    for key, g in df.groupby(['dir', 'problem', 'lift_d', 'd', 'method', 'seed']):
        g = g.sort_values('n')
        n, r = g.n.values, g.regret.values
        below = r <= eps
        if below.any():
            T, ev = int(n[np.argmax(below)]), 1
        else:
            T, ev = 100, 0
        # settled: first index after which all remain below
        if below[-1]:
            k = len(below) - 1
            while k > 0 and below[k - 1]:
                k -= 1
            Ts, evs = int(n[k]), 1
        else:
            Ts, evs = 100, 0
        rows.append(dict(zip(['dir', 'problem', 'lift_d', 'd', 'method', 'seed'], key), eps=eps, Thit=T, event=ev,
                         T_settled=Ts, event_settled=evs, n_ckpt=len(n)))
    return pd.DataFrame(rows)


def km_median(T, E):
    """Kaplan-Meier median of first-hit time (event = reached). Returns np.inf if survival never <= 0.5."""
    T, E = np.asarray(T), np.asarray(E)
    S = 1.0
    for t in np.unique(T[E == 1]):
        at_risk = (T >= t).sum()
        d = ((T == t) & (E == 1)).sum()
        S *= 1 - d / at_risk
        if S <= 0.5 + 1e-12:
            return float(t)
    return np.inf


def wilson(k, n, z=1.96):
    if n == 0:
        return np.nan, np.nan
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h


def main():
    cp = pd.read_csv(os.path.join(OUT, 'checkpoints.csv'))
    cp = cp[cp.dir.isin(['v5_heldout_knownS', 'v5_K6_baselines']) & cp.problem.isin(PROBS) & cp.method.isin(METHODS)]
    cp = rescore(cp)
    ht = pd.concat([hit_times(cp, e) for e in EPS], ignore_index=True)
    ht['level'] = np.where(ht.lift_d == 0, 'native', ht.lift_d.astype(str))
    assert (ht.n_ckpt == 10).all()
    ht.to_csv(os.path.join(OUT, 'task1_hit_times.csv'), index=False)
    rows = []
    for (m, lev, eps), g in ht.groupby(['method', 'level', 'eps']):
        k, n = int(g.event.sum()), len(g)
        lo, hi = wilson(k, n)
        rows.append(dict(method=m, level=lev, eps=eps, n_runs=n, reached=k, frac=k / n, frac_lo=lo, frac_hi=hi,
                         km_median=km_median(g.Thit, g.event), km_median_settled=km_median(g.T_settled, g.event_settled),
                         frac_settled=g.event_settled.mean(),
                         n_problems_km_le100=sum(np.isfinite(km_median(h.Thit, h.event)) for _, h in g.groupby('problem'))))
    S = pd.DataFrame(rows)
    order = {'native': 0, '10': 1, '20': 2, '50': 3}
    S['lo'] = S.level.map(order)
    S = S.sort_values(['eps', 'method', 'lo']).drop(columns='lo')
    S.to_csv(os.path.join(OUT, 'task1_summary.csv'), index=False)
    # per-problem KM medians (for the note)
    pp = []
    for (m, lev, eps, p), g in ht.groupby(['method', 'level', 'eps', 'problem']):
        pp.append(dict(method=m, level=lev, eps=eps, problem=p, reached=int(g.event.sum()), km_median=km_median(g.Thit, g.event)))
    pd.DataFrame(pp).to_csv(os.path.join(OUT, 'task1_per_problem.csv'), index=False)
    pd.set_option('display.width', 200)
    for eps in EPS:
        s = S[S.eps == eps]
        print(f'\n== eps = {eps}: fraction reached by 100 (of 50 runs) / KM median comparisons')
        t1 = s.pivot(index='method', columns='level', values='reached')[['native', '10', '20', '50']]
        t2 = s.pivot(index='method', columns='level', values='km_median')[['native', '10', '20', '50']]
        t3 = s.pivot(index='method', columns='level', values='km_median_settled')[['native', '10', '20', '50']]
        print(t1.loc[METHODS]); print(t2.loc[METHODS]); print('settled KM median'); print(t3.loc[METHODS])


if __name__ == '__main__':
    main()
