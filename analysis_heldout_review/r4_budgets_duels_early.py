"""r4: simulation budgets, outcome-duel doses, early checkpoints (RE61), no-regression, flatness, d>=20 outcome-duel test."""
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout_review'
df = pd.read_pickle(f'{OUT}/r1_runs.pkl'); mt = pd.read_pickle(f'{OUT}/r1_meta.pkl')
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
H = df[df.dir != 'v5_breadth_knownS']; M = mt[mt.dir != 'v5_breadth_knownS']
wx = lambda v, alt='greater': wilcoxon(v, alternative=alt, method='exact').pvalue
pr = print
pr('=== Simulations / outcome duels / design duels per run at d = 50 (mean [min..max]) and wall time ===')
m50 = M[M.D == 50]
g = m50.groupby('method').agg(N_S=('N_S', 'mean'), NSmin=('N_S', 'min'), NSmax=('N_S', 'max'), N_O=('N_O', 'mean'), NOmin=('N_O', 'min'),
                              NOmax=('N_O', 'max'), N_D=('N_D', 'mean'), st2O=('stage2_O', 'mean'), wall_s=('wall', 'median'))
pr(g.round(1).to_string())
pr('\nN_S by d (ours_v3_knownS, sim_design_knownS, bope, residual_lin, pbo):')
pr(M[M.problem.isin(PROBS)].pivot_table(index='D', columns='method', values='N_S', aggfunc='mean')[['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope', 'residual_two_phase_lin', 'pbo_v3_knownS']].round(1).to_string())
pr('\nN_O of ours_v3_knownS by problem and d (mean, max) and stage-2 outcome duels (total over 10 seeds):')
o = M[(M.method == 'ours_v3_knownS') & M.problem.isin(PROBS)]
pr(o.groupby(['problem', 'D']).agg(N_O=('N_O', 'mean'), NOmax=('N_O', 'max'), st2=('stage2_O', 'sum')).round(1).to_string())
pr('total stage-2 outcome duels over all 230 ours_v3_knownS held-out runs:', M[M.method == 'ours_v3_knownS'].stage2_O.sum(),
   '; runs with any:', (M[M.method == 'ours_v3_knownS'].stage2_O > 0).sum())

pr('\n=== Outcome duels: sim_design_knownS - ours_knownS (positive = outcome duels help) ===')
def piv(m, n=100, d=50, col='regret'):
    x = H[(H.method == m) & (H.n == n) & (H.D == d) & H.problem.isin(PROBS)]; return x.pivot_table(index='seed', columns='problem', values=col).reindex(columns=PROBS)
for d in (10, 20, 50):
    v = piv('sim_design_composite_v3_knownS', d=d) - piv('ours_v3_knownS', d=d)
    pr(f'  d={d}: pooled {v.mean(axis=1).mean():+.3f} ± {v.mean(axis=1).std(ddof=1)/np.sqrt(10):.3f} ({(v.mean(axis=1)>0).sum()}/10, one-sided p {wx(v.mean(axis=1)):.3f}); per problem {v.mean().round(2).to_dict()}')
# d >= 20 pooled as in §9 (all lifted cells with d>=20 incl. RE33 d=20)
L = H[(H.n == 100) & (H.lift_d >= 20)]
a = L[L.method == 'sim_design_composite_v3_knownS'].set_index(['problem', 'D', 'seed']).regret
b = L[L.method == 'ours_v3_knownS'].set_index(['problem', 'D', 'seed']).regret
v = (a - b).groupby('seed').mean()
pr(f'  d>=20 pooled over all lifted cells (incl. RE33 L20): {v.mean():+.3f} ± {v.std(ddof=1)/np.sqrt(10):.3f} ({(v>0).sum()}/10), one-sided p {wx(v):.3f}, two-sided p {wilcoxon(v, method="exact").pvalue:.3f}')
# minimum detectable effect: SE of the d>=20 pooled diff
pr(f'  -> with SE {v.std(ddof=1)/np.sqrt(10):.3f} the test could detect (80% power, one-sided 5%) roughly {2.5*v.std(ddof=1)/np.sqrt(10):.2f} s')
# how much g∘h is left for outcome duels to fix
pr('  g∘h part at d=50: ours', piv('ours_v3_knownS', col='gh').mean().round(2).to_dict(), ' sim_design', piv('sim_design_composite_v3_knownS', col='gh').mean().round(2).to_dict())

pr('\n=== Early checkpoints: pbo_v3_knownS - ours_v3_knownS (positive = ours better) by n ===')
for p in PROBS:
    for d in sorted(H[(H.problem == p)].D.unique()):
        row = []
        for n in (10, 20, 30, 40, 60, 100):
            v = (piv('pbo_v3_knownS', n=n, d=d) - piv('ours_v3_knownS', n=n, d=d))[p]; row.append(f'{n}:{v.mean():+.1f}')
        o = M[(M.method == 'ours_v3_knownS') & (M.problem == p) & (M.D == d)]
        # stage-1 length: index of first D in schedule among human queries
        st1 = [next((i for i, ch in enumerate(s.replace('S', '')) if ch == 'D'), None) for s in o.schedule]
        pr(f'  {p} d={d}: ' + ' '.join(row) + f'   | ours N_O {o.N_O.mean():.1f}, first design duel after {np.mean([x for x in st1 if x is not None]):.1f} comparisons')
pr('\n  RE61 regret parts at n=20 (ours vs pbo_knownS), by d:')
for d in sorted(H[H.problem == 'RE61'].D.unique()):
    pr(f'   d={d}: ours {piv("ours_v3_knownS", n=20, d=d)["RE61"].mean():.2f} = {piv("ours_v3_knownS", n=20, d=d, col="gh")["RE61"].mean():.2f} + {piv("ours_v3_knownS", n=20, d=d, col="a")["RE61"].mean():.2f}; '
       f'pbo_S {piv("pbo_v3_knownS", n=20, d=d)["RE61"].mean():.2f} = {piv("pbo_v3_knownS", n=20, d=d, col="gh")["RE61"].mean():.2f} + {piv("pbo_v3_knownS", n=20, d=d, col="a")["RE61"].mean():.2f}; '
       f'bope {piv("bope", n=20, d=d)["RE61"].mean():.2f}')

pr('\n=== Flatness: per-seed slope of regret on log d (cells native,10,20,50), and regret by d ===')
for arm in ('ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'residual_two_phase_trueg', 'residual_two_phase_lin', 'bope'):
    out = []
    for p in PROBS:
        ds = sorted(H[(H.problem == p)].D.unique())
        R = np.array([piv(arm, d=d)[p].values for d in ds]); x = np.log(ds); xc = x - x.mean()
        sl = (xc[:, None] * R).sum(0) / (xc**2).sum()
        out.append(f'{p} {"/".join(f"{r:.2f}" for r in R.mean(1))} slope {sl.mean():+.2f}±{sl.std(ddof=1)/np.sqrt(10):.2f}')
    pr(f'  {arm}: ' + ' | '.join(out))
pr('  RE42 parts by d (ours): ', [(d, round(piv('ours_v3_knownS', d=d, col='gh')['RE42'].mean(), 2), round(piv('ours_v3_knownS', d=d, col='a')['RE42'].mean(), 2)) for d in (6, 10, 20, 50)])
pr('  RE42 g∘h part by d (bope): ', [(d, round(piv('bope', d=d, col='gh')['RE42'].mean(), 2)) for d in (6, 10, 20, 50)])

pr('\n=== No-regression (native): ours_v3_knownS vs ours_v2_beta1 on the 6 native held-out cells (K1, same dir) ===')
N = H[(H.n == 100) & H.lift_d.isna()]
for (p, gg, lam), sub in N.groupby(['problem', 'g', 'lam']):
    a = sub[sub.method == 'ours_v3_knownS'].set_index('seed').regret; b = sub[sub.method == 'ours_v2_beta1'].set_index('seed').regret
    c = sub[sub.method == 'pbo_v3_knownS'].set_index('seed').regret
    dd = a - b; pr(f'  {p} {gg} lam={lam}: ours {a.mean():.2f} v2 {b.mean():.2f} pbo_S {c.mean():.2f}; ours-v2 {dd.mean():+.2f} ± {dd.std(ddof=1)/np.sqrt(10):.2f}; ours-pbo_S {(a-c).mean():+.2f}')
B = df[(df.dir == 'v5_breadth_knownS') & (df.n == 100)]
pr('  K3 breadth (14 tasks): ours_knownS vs pbo_knownS (no v2 arms in these dirs):')
for (p, gg, lam), sub in B.groupby(['problem', 'g', 'lam']):
    a = sub[sub.method == 'ours_v3_knownS'].set_index('seed').regret; c = sub[sub.method == 'pbo_v3_knownS'].set_index('seed').regret
    s2 = sub[sub.method == 'sim_design_composite_v3_knownS'].set_index('seed').regret
    pr(f'   {p} {gg} lam={lam} D={sub.D.iloc[0]}: ours {a.mean():.2f} ± {a.std(ddof=1)/np.sqrt(10):.2f}  pbo_S {c.mean():.2f}  sim_S {s2.mean():.2f}  ours-pbo_S {(a-c).mean():+.2f}')
