"""r2: primary test and robustness, recomputed from r1 tables (own code)."""
import numpy as np, pandas as pd, itertools
from scipy.stats import wilcoxon, ttest_1samp, binomtest
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout_review'
import warnings; warnings.filterwarnings("ignore")
df = pd.read_pickle(f'{OUT}/r1_runs.pkl'); mt = pd.read_pickle(f'{OUT}/r1_meta.pkl')
H = df[df.dir != 'v5_breadth_knownS'].copy()
H['d'] = H.D
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
def piv(m, n=100, col='regret', d=50, probs=PROBS):
    x = H[(H.method == m) & (H.n == n) & (H.d == d) & H.problem.isin(probs)] if d is not None else None
    return x.pivot_table(index='seed', columns='problem', values=col, dropna=False).reindex(columns=probs)
def wx(v, alt='greater'): return wilcoxon(v, alternative=alt, method='exact').pvalue
def holm(ps):
    o = np.argsort(ps); k = len(ps); out = np.empty(k); run = 0
    for i, j in enumerate(o): run = max(run, min(1, (k - i) * ps[j])); out[j] = run
    return out
pr = print
# u_opt consistency K5 vs K1
u = mt.groupby(['problem', 'g', 'lam', 'lift_d', 'dir'], dropna=False).u_opt.agg(['min', 'max']).reset_index()
uu = u.pivot_table(index=['problem', 'g', 'lam', 'lift_d'], columns='dir', values='min', dropna=False)
pr('u_opt K5 vs K1 max |diff| (raw):', np.nanmax(np.abs(uu['v5_heldout_knownS'] - uu['v5_heldout_knownS_baselines'])))
pr('u_opt within-dir spread max:', (u['max'] - u['min']).max())

pr('\n=== T1 primary: D = pbo_v3_knownS - ours_v3_knownS at d=50, n=100 ===')
P = piv('pbo_v3_knownS'); O = piv('ours_v3_knownS'); D = P - O
pr(D.round(2).to_string())
pool = D.mean(1)
pr(f'pooled per-seed: mean {pool.mean():.3f} SE {pool.std(ddof=1)/np.sqrt(10):.3f} min {pool.min():.2f} max {pool.max():.2f}; '
   f'Wilcoxon exact one-sided p = {wx(pool):.5f} (floor 1/1024 = {1/1024:.5f}); t-test p = {ttest_1samp(pool, 0, alternative="greater").pvalue:.2e}; '
   f'Cohen d = {pool.mean()/pool.std(ddof=1):.1f}')
pr('pooled median of per-seed means', pool.median().round(2), '| median over all 50 (problem,seed) D:', np.median(D.values).round(2),
   '| min of all 50:', D.values.min().round(2))
ps = [wx(D[p]) for p in PROBS]; ph = holm(ps)
for p, a, b in zip(PROBS, ps, ph):
    pr(f'  {p}: mean {D[p].mean():.2f} ± {D[p].std(ddof=1)/np.sqrt(10):.2f}, median {D[p].median():.2f}, min {D[p].min():.2f}, wins {(D[p]>0).sum()}/10, p {a:.4f}, Holm {b:.4f}, '
       f'ratio pbo/ours {P[p].mean()/O[p].mean():.1f}')
pr('  LOO pooled:', {p: round(D.drop(columns=p).mean(1).mean(), 2) for p in PROBS})
pr('  pooled ratio-of-means pbo/ours:', round(P.values.mean() / O.values.mean(), 1), '; pooled on log scale mean log(pbo/ours):',
   round(np.log(P / O).values.mean(), 2))
# between-problem heterogeneity
m = D.mean(); se = D.std(ddof=1) / np.sqrt(10)
Q = (((m - (m / se**2).sum() / (1 / se**2).sum()) / se) ** 2).sum()
pr(f'  heterogeneity across problems: per-problem means {m.round(2).to_dict()}; Cochran Q = {Q:.1f} on 4 df; '
   f'between-problem sd of means = {m.std(ddof=1):.2f}; a problem-level t-interval (n=5) for the mean: '
   f'{m.mean():.2f} ± {2.776*m.std(ddof=1)/np.sqrt(5):.2f}')
# seed correlation across problems
C = D.corr().values[np.triu_indices(5, 1)]
pr(f'  correlation of D across problems within seed index: mean r = {C.mean():.2f} (range {C.min():.2f}..{C.max():.2f})')

pr('\n=== Original §0.5 primary (plain v3, not told S): D = pbo_v3 - ours_v3 ===')
D0 = piv('pbo_v3') - piv('ours_v3'); p0 = D0.mean(1)
pr(f'pooled {p0.mean():.2f} ± {p0.std(ddof=1)/np.sqrt(10):.2f}, wins {(p0>0).sum()}/10, p {wx(p0):.4f}; per problem', D0.mean().round(2).to_dict())

pr('\n=== Best preference-only arm per cell (addendum list and also incl. sparse) ===')
prefarms = ['pbo_v3_knownS', 'pbo_v3', 'pbo_v2_beta1', 'pbo_v3_sparse']
for p in PROBS:
    means = {a: piv(a)[p].mean() for a in prefarms}
    pr(f'  {p}:', {a: round(v, 2) for a, v in means.items()}, '-> best', min(means, key=means.get))
# per-seed minimum over preference-only arms (an oracle-favouring sensitivity: lowest regret per seed among 4 arms)
best_seed = np.minimum.reduce([piv(a).values for a in prefarms])
Db = pd.DataFrame(best_seed, index=O.index, columns=O.columns) - O
pr(f'  per-SEED oracle min over 4 preference-only arms minus ours: pooled {Db.mean(1).mean():.2f} ± {Db.mean(1).std(ddof=1)/np.sqrt(10):.2f}, min cell-seed {Db.values.min():.2f}')

pr('\n=== T2: slope of D on log d (cells native,10,20,50) ===')
cells = H[H.problem.isin(PROBS)][['problem', 'd']].drop_duplicates().sort_values(['problem', 'd'])
SL = {}
for p in PROBS:
    ds = sorted(cells[cells.problem == p].d)
    Dd = np.array([(piv('pbo_v3_knownS', d=d, probs=[p]) - piv('ours_v3_knownS', d=d, probs=[p]))[p].values for d in ds])  # (nd, 10)
    x = np.log(ds); xc = x - x.mean()
    SL[p] = (xc[:, None] * Dd).sum(0) / (xc**2).sum()
    pr(f'  {p} d={ds}: mean D by d', Dd.mean(1).round(2), f'slope {SL[p].mean():.2f} ± {SL[p].std(ddof=1)/np.sqrt(10):.2f}, p {wx(SL[p]):.4f}')
sp = np.mean([SL[p] for p in PROBS], 0)
pr(f'  pooled slope {sp.mean():.2f} ± {sp.std(ddof=1)/np.sqrt(10):.2f}, p {wx(sp):.4f}')

pr('\n=== Regret table d=50 (mean, median, gh, a) ===')
arms = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'ours_v3', 'sim_design_composite_v3', 'pbo_v3', 'ours_v2_beta1',
        'pbo_v2_beta1', 'bope', 'bope_then_pick', 'residual_two_phase_lin', 'residual_two_phase_trueg', 'ours_v3_sparse', 'sim_design_composite_v3_sparse', 'pbo_v3_sparse']
tab = []
for a in arms:
    r = piv(a); g = piv(a, col='gh'); aa = piv(a, col='a')
    tab.append(dict(arm=a, **{p: f'{r[p].mean():.2f} ({g[p].mean():.2f}+{aa[p].mean():.2f})' for p in PROBS}, pooled=round(r.values.mean(), 2), pooled_median=round(np.median(r.values), 2)))
pr(pd.DataFrame(tab).to_string(index=False))

pr('\n=== Factorial at d = 50 (pooled per-seed paired differences, s) ===')
def pdiff(a, b, n=100):
    v = (piv(a, n=n) - piv(b, n=n)).mean(1); return f'{v.mean():+.2f} ± {v.std(ddof=1)/np.sqrt(10):.2f} ({(v>0).sum()}/10, p1={wx(v):.4f}, p2={wilcoxon(v, method="exact").pvalue:.4f})'
for a, b, lab in [('pbo_v3_knownS', 'ours_v3_knownS', 'PRIMARY'), ('pbo_v3', 'pbo_v3_knownS', 'S for pref-only'), ('pbo_v3', 'ours_v3', 'sim (no S)'),
                  ('ours_v3', 'ours_v3_knownS', 'S for ours'), ('sim_design_composite_v3_knownS', 'ours_v3_knownS', 'outcome duels | S'),
                  ('sim_design_composite_v3', 'ours_v3', 'outcome duels | no S'), ('pbo_v3_knownS', 'sim_design_composite_v3_knownS', 'sim+S w/o O duels vs pbo_S'),
                  ('pbo_v3', 'residual_two_phase_trueg', 'residual_trueg vs pbo_v3'), ('pbo_v3', 'residual_two_phase_lin', 'residual_lin vs pbo_v3'),
                  ('pbo_v3_knownS', 'residual_two_phase_lin', 'residual_lin vs pbo_knownS'), ('pbo_v3_knownS', 'residual_two_phase_trueg', 'residual_trueg vs pbo_knownS'),
                  ('ours_v3', 'residual_two_phase_lin', 'residual_lin vs ours_v3 (both no S)'), ('ours_v3', 'residual_two_phase_trueg', 'residual_trueg vs ours_v3 (both no S)'),
                  ('residual_two_phase_trueg', 'ours_v3_knownS', 'ours_S vs residual_trueg'), ('residual_two_phase_lin', 'ours_v3_knownS', 'ours_S vs residual_lin'),
                  ('bope', 'ours_v3_knownS', 'ours_S vs BOPE'), ('ours_v2_beta1', 'ours_v3_knownS', 'ours_S vs v2')]:
    pr(f'  {lab:45s} {a} - {b}: {pdiff(a, b)}')
pr('\n  per-problem residual_trueg - ours_v3 and residual_lin - ours_v3:')
for p in PROBS:
    pr(f'   {p}: trueg-ours_v3 {(piv("residual_two_phase_trueg")[p]-piv("ours_v3")[p]).mean():+.2f}, lin-ours_v3 {(piv("residual_two_phase_lin")[p]-piv("ours_v3")[p]).mean():+.2f}, '
       f'trueg-ours_S {(piv("residual_two_phase_trueg")[p]-piv("ours_v3_knownS")[p]).mean():+.2f}, lin-ours_S {(piv("residual_two_phase_lin")[p]-piv("ours_v3_knownS")[p]).mean():+.2f}')
