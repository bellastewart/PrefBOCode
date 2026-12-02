"""a4: K3 no-regression (notes/26 0.5, adapted by sec. 9 to ours_v3_knownS) + exploratory items. Uses runs_rescored.csv (a3).
No-regression set: the native bump breadth tasks of frozen_heldout.json (21 = 24 minus the 3 held-back-output RE42 tasks):
14 from K3 (knownS arms, v5_breadth_knownS) + 6 native held-out cells (K1) + [RE37 chebyshev native = development task: EXCLUDED]. v2 arms: suite_breadth logs (seeds 0-9) for the K3 tasks and RE37; K1's own ours_v2_beta1 for the 6 held-out native cells
(and suite_breadth beside it as an identity check). Refutation: > 1/4 of tasks with ours worse than ours_v2_beta1 by >= 2 SE and >= 0.5 s."""
import numpy as np, pandas as pd, json
from scipy.stats import wilcoxon
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout'
R = pd.read_csv(f'{OUT}/runs_rescored.csv'); R['lift_d'] = R.lift_d.astype('string').fillna('')
M = pd.read_csv(f'{OUT}/logs_meta.csv')
se = lambda v: np.std(v, ddof=1) / np.sqrt(len(v))
def wx(v, alt):
    v = np.asarray(v); return 1.0 if np.all(v == 0) else wilcoxon(v, alternative=alt, method='exact').pvalue
nat = R[(R.lift_d == '') & (R.n == 100) & (R.seed < 10)]
fz = json.load(open('/global/u2/i/istewart/prefBO/results_v5/frozen_heldout.json'))
tasks = [(t['problem'], t['g'], t['lam']) for t in fz['breadth_tasks'] if t['a'] == 'bump' and not (t['problem'] == 'RE37' and t['g'] == 'chebyshev')]  # RE37 chebyshev = development task: excluded (not evidence)
print(f'{len(tasks)} native bump breadth tasks')
def get(p, g, lam, m, dirs):
    x = nat[(nat.problem == p) & (nat.g == g) & np.isclose(nat.lam, lam) & (nat.method == m) & nat.dir.isin(dirs)]
    x = x.drop_duplicates('seed').set_index('seed').regret.sort_index(); return x
rows = []
for p, g, lam in tasks:
    if p == 'RE37' and g == 'chebyshev': odir = ['v5_R3_dev']; src = 'dev (RE37, v5_R3_dev)'
    else: odir = ['v5_breadth_knownS', 'v5_heldout_knownS']; src = 'K1' if len(get(p, g, lam, 'ours_v3_knownS', ['v5_heldout_knownS'])) else 'K3'
    o = get(p, g, lam, 'ours_v3_knownS', odir); pk = get(p, g, lam, 'pbo_v3_knownS', odir); sk = get(p, g, lam, 'sim_design_composite_v3_knownS', odir)
    v2dir = ['v5_heldout_knownS'] if src == 'K1' else ['suite_breadth']
    o2 = get(p, g, lam, 'ours_v2_beta1', v2dir); p2 = get(p, g, lam, 'pbo_v2_beta1', v2dir)
    o2s = get(p, g, lam, 'ours_v2_beta1', ['suite_breadth'])
    assert list(o.index) == list(range(10)) and list(o2.index) == list(range(10)), (p, g, lam, len(o), len(o2))
    d = (o - o2).values; dp = (o - pk).values; dp2 = (o - p2).values; ds = (o - sk).values
    ident = np.abs(o2.values - o2s.values).max() if len(o2s) == 10 else np.nan
    worse = d.mean() >= 0.5 and d.mean() >= 2 * se(d)
    rows.append(dict(problem=p, g=g, lam=lam, source=src, ours=o.mean(), ours_se=se(o.values), ours_v2=o2.mean(), diff_v2=d.mean(), diff_v2_se=se(d), p_worse=wx(d, 'greater'), p_better=wx(d, 'less'),
                     pbo_v3_knownS=pk.mean(), diff_pboK=dp.mean(), diff_pboK_se=se(dp), pbo_v2=p2.mean(), diff_pbo2=dp2.mean(), diff_pbo2_se=se(dp2), simK=sk.mean(), diff_simK=ds.mean(),
                     regression_flag=worse, v2_identity_K1_vs_suite=ident))
N = pd.DataFrame(rows); N.to_csv(f'{OUT}/noregression.csv', index=False)
pd.set_option('display.width', 250); print(N.round(3).to_string(index=False))
nf = int(N.regression_flag.sum()); print(f'\nTasks with ours_v3_knownS worse than ours_v2_beta1 by >= 0.5 s and >= 2 SE: {nf}/{len(N)} (refuted as "no regression" if > {len(N)/4:.2f})')
print(f'mean over tasks of (ours − ours_v2): {N.diff_v2.mean():+.3f} s; ours lower mean in {(N.diff_v2 < 0).sum()}/{len(N)}; nominal p<0.05 ours worse: {(N.p_worse < 0.05).sum()}, ours better: {(N.p_better < 0.05).sum()}')
print(f'(ours − pbo_v3_knownS): mean {N.diff_pboK.mean():+.3f}; ours worse by >=0.5 & 2SE: {((N.diff_pboK >= 0.5) & (N.diff_pboK >= 2 * N.diff_pboK_se)).sum()}; (ours − pbo_v2_beta1): mean {N.diff_pbo2.mean():+.3f}, worse by >=0.5&2SE: {((N.diff_pbo2 >= 0.5) & (N.diff_pbo2 >= 2 * N.diff_pbo2_se)).sum()}')
print(f'v2 identity check (K1 ours_v2_beta1 [v5 code] vs suite_breadth [suite code], same seeds, native held-out cells): max |diff| = {N[N.source=="K1"].v2_identity_K1_vs_suite.max():.2e} s')
# leave-RE37-out
N2 = N[N.source != 'dev (RE37, v5_R3_dev)']; print(f'without the development task: {int(N2.regression_flag.sum())}/{len(N2)} flagged')

print('\n=== EXPLORATORY ===')
H = R[R.dir.isin(['v5_heldout_knownS', 'v5_heldout_knownS_baselines']) & (R.n == 100)]
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
def reg(p, d, m): return H[(H.problem == p) & (H.D == d) & (H.method == m)].set_index('seed').regret.sort_index()
for a, b, lab in (('pbo_v3', 'ours_v3', 'plain v3 pair (not told S)'), ('pbo_v2_beta1', 'ours_v2_beta1', 'v2 pair'),
                  ('residual_two_phase_trueg', 'ours_v3_knownS', 'residual_trueg vs ours_knownS'), ('residual_two_phase_lin', 'ours_v3_knownS', 'residual_lin vs ours_knownS'),
                  ('ours_v3', 'ours_v3_knownS', 'value of S for ours (ours_v3 − ours_knownS)'), ('pbo_v3', 'pbo_v3_knownS', 'value of S for pbo (pbo_v3 − pbo_knownS)'),
                  ('pbo_v3', 'residual_two_phase_trueg', 'pbo_v3 − residual_trueg (non-S sim. baseline vs pbo)'),
                  ('pbo_v3_sparse', 'ours_v3_sparse', 'sparse pair'), ('pbo_v3', 'ours_v3_sparse', 'pbo_v3 − ours_v3_sparse'), ('pbo_v3', 'sim_design_composite_v3_sparse', 'pbo_v3 − sim_design_sparse')):
    per = {p: (reg(p, 50, a) - reg(p, 50, b)).values for p in PROBS}; pool = np.mean(list(per.values()), axis=0)
    print(f'{lab:55s} d=50 pooled {pool.mean():+.2f} ± {se(pool):.2f} ({(pool>0).sum()}/10, p_greater={wx(pool,"greater"):.4f}) | ' + ' '.join(f'{p} {v.mean():+.2f}' for p, v in per.items()))
V = M[M.dir == 'v5_heldout_knownS']
print('\nfit_failures > 0:'); print(M[M.fit_failures > 0][['dir', 'problem', 'lift_d', 'method', 'seed', 'fit_failures']].to_string(index=False))
c = V[V.method.isin(['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope', 'bope_then_pick'])].groupby(['method', 'D'])[['N_S', 'N_O', 'N_D', 'stage2_O', 'wall']].mean()
print('\nquery counts / wall by method and d (mean over problems and seeds):'); print(c.round(1).to_string())
K5 = M[M.dir == 'v5_heldout_knownS_baselines'].groupby(['method', 'D'])[['N_S', 'N_O', 'N_D', 'wall']].mean(); print(K5.round(1).to_string())
o = V[V.method == 'ours_v3_knownS']; print(f'\nours_v3_knownS N_O range {o.N_O.min()}-{o.N_O.max()}; stage-2 outcome duels total {o.stage2_O.sum()} over {len(o)} runs; runs at N_O cap 50: {(o.N_O >= 50).sum()}')
# tail: worst seeds of ours at d >= 20
W = H[(H.method == 'ours_v3_knownS') & (H.D >= 20)]; print('ours_v3_knownS at d >= 20: regret > 1.5 s in', (W.regret > 1.5).sum(), 'of', len(W), 'runs; max', W.regret.max().round(2))
# BOPE realised cost vs nominal 10 s
B = H[H.method == 'bope'].groupby(['problem', 'D'])[['regret', 'gh', 'a']].mean().round(2); print('\nBOPE realised regret = g∘h + a (nominal floor 10 s):'); print(B.to_string())
