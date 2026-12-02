"""r8: RE35 native optimum: polish U (own implementation) from the 40 best logged recommendations of every arm."""
import pickle, warnings; warnings.filterwarnings('ignore')
src = open('/global/u2/i/istewart/prefBO/analysis_heldout_review/r3_groundtruth.py').read().split('meta = pd.read_pickle')[0]
exec(src)
X = pickle.load(open(f'{OUT}/r1_xrec.pkl', 'rb')); meta = pd.read_pickle(f'{OUT}/r1_meta.pkl')
t = T('RE35', 'chebyshev', 1.09, None); u_log = meta[(meta.problem == 'RE35') & (meta.lam == 1.09)].u_opt.iloc[0]
xs = np.array([v for k, v in X.items() if k[1] == 'RE35' and k[3] == 1.09 and k[-1] != 'xopt'])
with torch.no_grad(): U = t.U(torch.tensor(xs)).numpy()
best = -np.inf
for i in np.argsort(-U)[:40]:
    x, u = maximise(t.U, xs[i], 7); best = max(best, u)
print(f'RE35 native: cached u_opt {u_log:.6f}; best logged U {U.max():.6f} (+{(U.max()-u_log)/t.s:.3f} s); polished {best:.6f} (+{(best-u_log)/t.s:.3f} s)')
