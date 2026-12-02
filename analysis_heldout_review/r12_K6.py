"""r12 (ADDED AFTER THE REPORT): K6 bope_then_refine_knownS vs ours_v3_knownS, paired by seed, own extraction + own rescoring."""
import json, glob, pickle, warnings; warnings.filterwarnings('ignore')
src = open('/global/u2/i/istewart/prefBO/analysis_heldout_review/r3_groundtruth.py').read().split('meta = pd.read_pickle')[0]
exec(src)
from scipy.stats import wilcoxon
df = pd.read_pickle(f'{OUT}/r1_runs.pkl'); meta = pd.read_pickle(f'{OUT}/r1_meta.pkl')
rows = []; TT = {}
for f in sorted(glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/*.json')):
    j = json.load(open(f)); t = j['task']; s = j.get('noise_scale_s') or j['refs']['s']; ld = t.get('lift_d')
    k = (t['problem'], t['g'], t['lam'], ld)
    if k not in TT: TT[k] = T(t['problem'], t['g'], t['lam'], ld)
    tk = TT[k]; u1 = meta[(meta.problem == k[0]) & (meta.g == k[1]) & (meta.lam == k[2]) & (meta.lift_d.fillna(-1) == (ld or -1))].u_opt.iloc[0]
    xo = np.array(j['x_opt'])
    with torch.no_grad(): gho, ao = [v.item() for v in tk.parts(torch.tensor(xo).unsqueeze(0))]
    for c in j['checkpoints']:
        with torch.no_grad(): gh, a = [v.item() for v in tk.parts(torch.tensor(c['x_rec']).unsqueeze(0))]
        rows.append(dict(problem=k[0], D=ld or tk.P.d, seed=j['seed'], n=c['n_human'], regret=(u1 - gh - a) / tk.s, logged=c['regret'] / s,
                         gh=(gho - gh) / tk.s, a=(ao - a) / tk.s, u_opt_same=abs(j['u_opt'] - u1) < 1e-12, N_S=j['counts']['N_S'], N_O=j['counts']['N_O'], code=j.get('code_version')))
K = pd.DataFrame(rows)
print('logs', len(K) // 10, 'codes', K.code.unique(), 'u_opt equal to K1:', K.u_opt_same.all(), 'max |mine-logged|', (K.regret - K.logged).abs().max())
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
k100 = K[K.n == 100]; o = df[(df.method == 'ours_v3_knownS') & (df.n == 100) & (df.dir == 'v5_heldout_knownS')]
print('N_S / N_O at d=50:', k100[k100.D == 50].N_S.mean(), k100[k100.D == 50].N_O.mean())
B = k100[k100.D == 50].pivot_table(index='seed', columns='problem', values='regret').reindex(columns=PROBS)
O = o[o.D == 50].pivot_table(index='seed', columns='problem', values='regret').reindex(columns=PROBS)
P = df[(df.method == 'pbo_v3_knownS') & (df.n == 100) & (df.D == 50)].pivot_table(index='seed', columns='problem', values='regret').reindex(columns=PROBS)
Dd = B - O
print('\nd=50 regret: btr_knownS', B.mean().round(2).to_dict(), 'pooled', round(B.values[~np.isnan(B.values)].mean(), 2))
print('parts btr g∘h', k100[k100.D == 50].groupby('problem').gh.mean().round(2).to_dict(), 'a', k100[k100.D == 50].groupby('problem').a.mean().round(2).to_dict())
for p in PROBS:
    v = Dd[p].dropna(); print(f'  {p}: btr - ours {v.mean():+.2f} ± {v.std(ddof=1)/np.sqrt(len(v)):.2f} (ours better {(v>0).sum()}/{len(v)}), two-sided p {wilcoxon(v, method="exact").pvalue:.3f}')
pool = Dd.mean(axis=1, skipna=True); print(f'pooled per-seed (mean over available problems): {pool.mean():+.2f} ± {pool.std(ddof=1)/np.sqrt(10):.2f} ({(pool>0).sum()}/10) two-sided p {wilcoxon(pool, method="exact").pvalue:.4f}')
q = (P - B).mean(axis=1, skipna=True); print(f'pbo_knownS - btr_knownS pooled: {q.mean():+.2f} ± {q.std(ddof=1)/np.sqrt(10):.2f} ({(q>0).sum()}/10)')
print('\nflatness (regret by d and per-seed slope on log d):')
for arm, src_ in (('btr', k100), ('ours', o)):
    out = []
    for p in PROBS:
        ds = sorted(src_[src_.problem == p].D.unique())
        R = np.array([src_[(src_.problem == p) & (src_.D == d)].set_index('seed').regret.reindex(range(10)).values for d in ds])
        x = np.log(ds); xc = x - x.mean(); ok = ~np.isnan(R).any(0); sl = (xc[:, None] * R[:, ok]).sum(0) / (xc**2).sum()
        out.append(f'{p} {"/".join(f"{r:.2f}" for r in np.nanmean(R, 1))} slope {sl.mean():+.2f}±{sl.std(ddof=1)/np.sqrt(ok.sum()):.2f}')
    print(f'  {arm}: ' + ' | '.join(out))
print('\nall 23 cells: btr - ours (mean over seeds):')
for (p, d), g in k100.groupby(['problem', 'D']):
    oo = o[(o.problem == p) & (o.D == d)].set_index('seed').regret; bb = g.set_index('seed').regret
    print(f'  {p} d={d}: {(bb - oo).mean():+.2f}', end=';')
print()
print('\nanytime pooled d=50 (btr vs ours):', {n: (round(K[(K.D == 50) & (K.n == n)].regret.mean(), 2), round(df[(df.method == 'ours_v3_knownS') & (df.D == 50) & (df.n == n) & df.problem.isin(PROBS)].regret.mean(), 2)) for n in (10, 20, 30, 50, 100)})
