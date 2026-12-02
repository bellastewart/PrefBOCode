"""r5: log-only decomposition at d = 50 (no method is run). Uses the own task implementation of r3 (exec of its header).
(1) g∘h / a split of the residual baselines (their logs lack it).
(2) Spliced recommendations from EXISTING logs, same seed: x_rest from a simulator arm that ignores a (BOPE), x_S from the
    preference-only arm told S (pbo_v3_knownS), at checkpoints that sum to 100 comparisons (50 + 50), and oracle variants.
(3) Pure random search on the TRUE g∘h with 152 Sobol simulations (oracle g), x_S at the bump centre: the floor that
    'having a simulator' gives without any model.
(4) ours with x_S replaced by the bump centre: how much of ours' regret is the a part / the g∘h part."""
import pickle, warnings; warnings.filterwarnings('ignore')
src = open('/global/u2/i/istewart/prefBO/analysis_heldout_review/r3_groundtruth.py').read().split('meta = pd.read_pickle')[0]
exec(src)
from scipy.stats import wilcoxon
meta = pd.read_pickle(f'{OUT}/r1_meta.pkl'); X = pickle.load(open(f'{OUT}/r1_xrec.pkl', 'rb')); R3 = pd.read_pickle(f'{OUT}/r3_rescored.pkl')
df = pd.read_pickle(f'{OUT}/r1_runs.pkl')
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
cells = meta[(meta.D == 50) & (meta.dir == 'v5_heldout_knownS')][['problem', 'g', 'lam']].drop_duplicates()
C = np.array([0.3, 0.7, 0.3])
rows = []
for _, c in cells.iterrows():
    t = T(c.problem, c.g, c.lam, 50); uopt = meta[(meta.problem == c.problem) & (meta.D == 50)].u_opt.iloc[0]
    def reg(x):
        with torch.no_grad(): gh, a = [v.item() for v in t.parts(torch.tensor(x).unsqueeze(0))]
        return (uopt - gh - a) / t.s
    xo = X[('v5_heldout_knownS', c.problem, c.g, c.lam, 50, 'ours_v3_knownS', 0, 'xopt')]
    with torch.no_grad(): gh_o, a_o = [v.item() for v in t.parts(torch.tensor(xo).unsqueeze(0))]
    def key(m, seed, n, d='v5_heldout_knownS'): return (d, c.problem, c.g, c.lam, 50, m, seed, n)
    for seed in range(10):
        xb50, xb100 = X[key('bope', seed, 50)], X[key('bope', seed, 100)]
        xp50, xp100 = X[key('pbo_v3_knownS', seed, 50)], X[key('pbo_v3_knownS', seed, 100)]
        xr = X[key('residual_two_phase_lin', seed, 100, 'v5_heldout_knownS_baselines')]
        xours = X[key('ours_v3_knownS', seed, 100)]
        def splice(xrest, xs): x = np.array(xrest, float).copy(); x[:3] = xs; return x
        # random search on true g∘h (oracle g), 152 Sobol sims, x_S at bump centre
        Xs = SobolEngine(50, scramble=True, seed=1000 + seed).draw(152, dtype=torch.double); Xs[:, :3] = torch.tensor(C)
        with torch.no_grad(): rs = reg(Xs[t.U(Xs).argmax()].numpy())
        rows.append(dict(problem=c.problem, seed=seed,
                         bope50_pbo50=reg(splice(xb50, xp50[:3])),
                         bope50_centre=reg(splice(xb50, C)),
                         bope100_centre=reg(splice(xb100, C)),
                         bope100_pbo100=reg(splice(xb100, xp100[:3])),
                         bope50_xS_half=reg(splice(xb50, [0.5, 0.5, 0.5])),
                         reslin_pbo50=reg(splice(xr, xp50[:3])),
                         reslin_centre=reg(splice(xr, C)),
                         ours_centre=reg(splice(xours, C)),
                         pbo50_a_part=(a_o - t.lam * t.c_a * bump(torch.tensor(xp50[:3]).unsqueeze(0)).item()) / t.s,
                         randsearch152_trueg_centre=rs))
S = pd.DataFrame(rows); S.to_csv(f'{OUT}/r5_splices.csv', index=False)
def piv(m, n=100, col='regret'):
    x = df[(df.method == m) & (df.n == n) & (df.D == 50)]; return x.pivot_table(index='seed', columns='problem', values=col).reindex(columns=PROBS)
print('=== (1) residual baselines at d=50: regret = g∘h part + a part (s), my rescoring ===')
for m in ('residual_two_phase_lin', 'residual_two_phase_trueg'):
    r = R3[(R3.method == m) & (R3.d == 50) & (R3.n == 100)].groupby('problem')[['regret_logopt', 'gh_part', 'a_part']].mean().round(2)
    print(m); print(r.to_string())
print('\n=== (2)-(4) splices, mean over 10 seeds (s) ===')
print(S.groupby('problem').mean().drop(columns='seed').round(2).T.to_string())
print('pooled:', S.drop(columns=['seed', 'problem']).mean().round(2).to_dict())
pb = piv('pbo_v3_knownS'); ou = piv('ours_v3_knownS')
sp = S.pivot(index='seed', columns='problem', values='bope50_pbo50')[PROBS]
v = (pb - sp).mean(axis=1); w = (sp - ou).mean(axis=1)
print(f'\npbo_knownS - [BOPE@50 + pbo_knownS@50 x_S] (100 comparisons total): {v.mean():+.2f} ± {v.std(ddof=1)/np.sqrt(10):.2f} ({(v>0).sum()}/10)')
print(f'[BOPE@50 + pbo_knownS@50 x_S] - ours_knownS: {w.mean():+.2f} ± {w.std(ddof=1)/np.sqrt(10):.2f} ({(w>0).sum()}/10, two-sided p {wilcoxon(w, method="exact").pvalue:.3f})')
print('per problem splice - ours:', (sp - ou).mean().round(2).to_dict())
print('N_S of BOPE at checkpoint 50 (d=50):', df[(df.method == 'bope') & (df.D == 50) & (df.n == 50)].N_S.mean())
