"""Independent recomputation (adversarial review of notes/57, analysis/r5). Reads per-run JSON logs directly.
Does not import analysis/r5 or the paper's logs.py. Output: analysis/r5_review/out/*.txt|csv.

Regret in noise scales = checkpoint['regret'] / noise_scale_s. RE35 native (chebyshev lam 1.09) +0.0943 s shift, read from
analysis_heldout/optimum_check.csv (only row with improvement_s > 0); sensitivity: a further +0.074 (paper App. table)."""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

RUNS = '/pscratch/sd/i/istewart/prefbo_runs'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
os.makedirs(OUT, exist_ok=True)
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
DIRS = ['v5_heldout_knownS', 'v5_K6_baselines', 'v5_K7_residual_knownS', 'v5_heldout_knownS_baselines',
        'v5_bopeprobs_B', 'v5_bopeprobs_C', 'v5_truss_conf']
DIAG = ['rmse_h', 'rmse_gh', 'sd_U', 'sd_h_uniform']


def load():
    cp, fin, issues = [], [], []
    for sub in DIRS:
        for f in sorted(glob.glob(os.path.join(RUNS, sub, '*.json'))):
            nm = os.path.basename(f)
            try:
                j = json.load(open(f))
            except Exception as e:
                issues.append((sub, nm, 'unreadable ' + repr(e)[:50]))
                continue
            t, s = j['task'], float(j['noise_scale_s'])
            meth = nm.split('__')[-3]
            if meth != j['method']:
                issues.append((sub, nm, f'method mismatch {meth} vs {j["method"]}'))
            ld = int(t.get('lift_d') or 0)
            base = dict(dir=sub, cell=nm.split('__')[0], problem=t['problem'], g=t['g'], lam=float(t['lam']),
                        lift_d=ld, d=len(j['x_opt']), method=meth, seed=int(j['seed']), s=s,
                        floor=j['refs']['bope_floor'] / s)
            ns = []
            for c in j['checkpoints']:
                n = int(c['n_human'])
                ns.append(n)
                if c.get('N_O') is not None and c.get('N_D') is not None and n != int(c['N_O']) + int(c['N_D']):
                    issues.append((sub, nm, f'n_human {n} != N_O+N_D {c["N_O"]}+{c["N_D"]}'))
                cp.append(dict(base, n=n, regret=c['regret'] / s, N_S=c.get('N_S'), N_O=c.get('N_O'), N_D=c.get('N_D')))
            if ns != list(range(10, 101, 10)):
                issues.append((sub, nm, f'checkpoints {ns}'))
            last = [c for c in j['checkpoints'] if int(c['n_human']) == 100]
            if last:
                c = last[0]
                r = dict(base, reg100=c['regret'] / s, regfin=j['final']['regret'] / s, **{k: j['counts'][k] for k in ['N_S', 'N_O', 'N_D']})
                dg = c.get('diag') or {}
                r.update({k: dg.get(k) for k in DIAG})
                fin.append(r)
    return pd.DataFrame(cp), pd.DataFrame(fin), issues


def shift(df, col, extra=0.0):
    m = (df.problem == 'RE35') & (df.g == 'chebyshev') & np.isclose(df.lam, 1.09) & (df.lift_d == 0)
    df = df.copy()
    df.loc[m, col] += 0.0943010044540896 + extra
    return df


def first_hit(g, eps):
    g = g.sort_values('n')
    b = g.regret.values <= eps
    return (int(g.n.values[b.argmax()]), 1) if b.any() else (100, 0)


def km_med(T, E):
    """KM median: smallest t with S(t) <= 0.5 (written from scratch: product-limit over distinct event times)."""
    T, E = np.asarray(T, float), np.asarray(E, int)
    S = 1.0
    for t in sorted(set(T[E == 1])):
        S *= 1.0 - np.sum((T == t) & (E == 1)) / np.sum(T >= t)
        if S <= 0.5 + 1e-12:
            return t
    return np.inf


def hits(cp, eps):
    rows = []
    for k, g in cp.groupby(['dir', 'problem', 'lift_d', 'method', 'seed']):
        T, E = first_hit(g, eps)
        rows.append(dict(zip(['dir', 'problem', 'lift_d', 'method', 'seed'], k), T=T, E=E))
    return pd.DataFrame(rows)


def main():
    cp, fin, issues = load()
    L = []
    P = lambda *a: L.append(' '.join(str(x) for x in a))
    P(f'runs {len(fin)}, checkpoint rows {len(cp)}, issues {len(issues)}')
    for i in issues[:30]:
        P('  ISSUE', i)
    H = cp[cp.dir.isin(['v5_heldout_knownS', 'v5_K6_baselines', 'v5_K7_residual_knownS', 'v5_heldout_knownS_baselines'])
           & cp.problem.isin(PROBS)]
    H = shift(H, 'regret')
    P('\nruns per (method, lift_d), held-out 5 problems:')
    P(H[H.n == 100].groupby(['method', 'lift_d']).size().unstack().to_string())
    # native d per problem, floors
    P('\nnative d per problem:', H[H.lift_d == 0].groupby('problem').d.first().to_dict())
    P('bope_floor (regret of argmax g∘h, s) by problem x lift_d:')
    P(H.groupby(['problem', 'lift_d']).floor.first().unstack().round(2).to_string())
    # count composition at n=100
    P('\nmean N_S/N_O/N_D at n=100 by method x lift_d:')
    P(H[H.n == 100].groupby(['method', 'lift_d'])[['N_S', 'N_O', 'N_D']].mean().round(1).to_string())

    M = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope_then_refine_knownS', 'residual_two_phase_lin_knownS',
         'pbo_v3_knownS', 'pbo_v3', 'bope', 'ours_v3', 'sim_design_composite_v3', 'residual_two_phase_lin',
         'residual_two_phase_trueg', 'ours_v3_sparse', 'sim_design_composite_v3_sparse', 'pbo_v3_sparse']
    allhits = {}
    for eps in [0.5, 1, 1.5, 2, 2.5, 3, 4, 5]:
        ht = hits(H, eps)
        allhits[eps] = ht
        tab = ht.groupby(['method', 'lift_d']).apply(
            lambda g: f"{int(g.E.sum()):2d}/{len(g)} {km_med(g['T'], g.E):>4}").unstack()
        P(f'\n== eps={eps}: reached/runs  KM-median')
        P(tab.reindex([m for m in M if m in tab.index]).to_string())
    ht2 = allhits[2]
    ht2.to_csv(os.path.join(OUT, 'hits_eps2.csv'), index=False)
    P('\n== eps=2 per problem KM median (told sim arms + PBO told):')
    for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'bope_then_refine_knownS']:
        t = ht2[ht2.method == m].groupby(['problem', 'lift_d']).apply(lambda g: f"{int(g.E.sum())}/{len(g)}:{km_med(g['T'], g.E)}").unstack()
        P(m); P(t.to_string())
    P('\n== eps=2 distribution of first-hit T (counts at 10..100, 100c = censored), told sim arms + PBO told:')
    for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS']:
        for ld in [0, 10, 20, 50]:
            g = ht2[(ht2.method == m) & (ht2.lift_d == ld)]
            c = [int(((g['T'] == t) & (g.E == 1)).sum()) for t in range(10, 101, 10)]
            P(f'  {m:32s} d={ld:2d} {c} cens={int((g.E == 0).sum())}  mean T(uncensored-as-100)={g["T"].mean():.1f}')
    # granularity-free: mean / median regret at fixed budgets
    P('\n== median regret (s) at fixed budgets n, by lift_d:')
    for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'bope_then_refine_knownS', 'residual_two_phase_lin_knownS']:
        t = H[H.method == m].groupby(['n', 'lift_d']).regret.median().unstack().loc[[10, 20, 30, 40, 50, 60, 100]]
        P(m); P(t.round(2).to_string())
    P('\n== fraction of runs with regret<=2 at fixed n (not first-hit; non-monotone allowed):')
    for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS']:
        t = H[H.method == m].assign(ok=lambda x: x.regret <= 2).groupby(['n', 'lift_d']).ok.mean().unstack()
        P(m); P(t.round(2).to_string())
    # RE35 sensitivity
    H2 = shift(cp[cp.dir.isin(['v5_heldout_knownS', 'v5_K6_baselines']) & cp.problem.isin(PROBS)], 'regret', extra=0.074)
    h = hits(H2, 2)
    P('\nRE35 extra +0.074 sensitivity, eps=2 native:',
      h[h.lift_d == 0].groupby('method').apply(lambda g: f"{int(g.E.sum())}/{len(g)} {km_med(g['T'], g.E)}").to_dict())
    # N_S schedule
    P('\nN_S at n=10 and n=100 vs 2(d+1), SD told:')
    s = H[(H.method == 'sim_design_composite_v3_knownS') & H.n.isin([10, 100])].groupby(['lift_d', 'n']).agg(NS=('N_S', 'mean'), d=('d', 'mean'))
    s['2(d+1)'] = 2 * (s.d + 1)
    P(s.round(1).to_string())

    # ---------------- Task 2 ----------------
    F = shift(fin, 'reg100')
    F50 = F[F.dir.isin(['v5_heldout_knownS', 'v5_K6_baselines']) & F.problem.isin(PROBS) & (F.lift_d == 50)]
    P('\n== Task 2: n=100 regret == final regret?', np.allclose(F50.reg100, F50.regfin))
    W = F50.pivot_table(index=['problem', 'seed'], columns='method', values='reg100', aggfunc='first')
    P('cells x seeds per method:', W.notna().sum().to_dict())

    def pooled(a, b):
        D = (W[a] - W[b]).unstack('problem')[PROBS]
        per = {p: f'{D[p].mean():+.2f}±{D[p].std(ddof=1)/np.sqrt(10):.2f}' for p in PROBS}
        ps = D.mean(axis=1)
        per['Pooled'] = f'{ps.mean():+.2f}±{ps.std(ddof=1)/np.sqrt(10):.2f} ({int((ps>0).sum())}/10 >0)'
        return per, D
    for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'bope_then_refine_knownS', 'bope',
              'pbo_v3', 'ours_v3', 'sim_design_composite_v3']:
        t = W[m].unstack('problem')[PROBS]
        P(f'{m:32s}', {p: round(t[p].mean(), 2) for p in PROBS}, 'pooled', round(t.values.mean(), 2))
    for a, b in [('pbo_v3_knownS', 'ours_v3_knownS'), ('pbo_v3_knownS', 'sim_design_composite_v3_knownS'),
                 ('sim_design_composite_v3_knownS', 'ours_v3_knownS'), ('bope_then_refine_knownS', 'sim_design_composite_v3_knownS'),
                 ('pbo_v3', 'pbo_v3_knownS'), ('ours_v3', 'ours_v3_knownS'), ('sim_design_composite_v3', 'sim_design_composite_v3_knownS'),
                 ('pbo_v3', 'sim_design_composite_v3'), ('pbo_v3', 'ours_v3'), ('sim_design_composite_v3', 'ours_v3')]:
        per, D = pooled(a, b)
        P(f'{a} - {b}:', per)
    D = (W['pbo_v3_knownS'] - W['sim_design_composite_v3_knownS'])
    P('D_SD pairs >0:', int((D > 0).sum()), '/', D.notna().sum(), 'min', round(D.min(), 2))
    pm = D.unstack('problem')[PROBS].mean(axis=0)
    from scipy import stats
    P('D_SD problem-level mean', round(pm.mean(), 2), 't95 hw', round(stats.t.ppf(0.975, 4) * pm.std(ddof=1) / np.sqrt(5), 2))
    ps = D.unstack('problem')[PROBS].mean(axis=1)
    P('Wilcoxon exact one-sided p', stats.wilcoxon(ps, alternative='greater', method='exact').pvalue)
    P('SD told counts d=50', F50[F50.method == 'sim_design_composite_v3_knownS'][['N_S', 'N_O', 'N_D']].mean().round(2).to_dict())
    P('SD not told counts d=50', F50[F50.method == 'sim_design_composite_v3'][['N_S', 'N_O', 'N_D']].mean().round(2).to_dict())
    P('SD told N_O over all held-out runs: max', fin[fin.method.str.startswith('sim_design_composite_v3')].N_O.max())

    # ---------------- Task 3 ----------------
    GROUP = {'v5_heldout_knownS': 'lifted', 'v5_bopeprobs_B': 'BOPE-probs', 'v5_bopeprobs_C': 'truss-1', 'v5_truss_conf': 'truss-conf'}
    G = fin[fin.dir.isin(GROUP)].copy()
    G['group'] = G.dir.map(GROUP)
    G.loc[(G.group == 'lifted') & (G.problem == 'RE33'), 'group'] = 'lifted-RE33'
    P('\n== Task 3')
    P('cells per dir/method (told SD):', G[G.method == 'sim_design_composite_v3_knownS'].groupby('group').cell.nunique().to_dict())
    P('cells per dir/method (told ours):', G[G.method == 'ours_v3_knownS'].groupby('group').cell.nunique().to_dict())
    for fam, (nt, tk) in {'SD': ('sim_design_composite_v3', 'sim_design_composite_v3_knownS'), 'PM': ('ours_v3', 'ours_v3_knownS')}.items():
        a = G[G.method == nt].set_index(['dir', 'cell', 'seed'])
        b = G[G.method == tk].set_index(['dir', 'cell', 'seed'])
        j = b.join(a[['reg100', 'rmse_h']], rsuffix='_nt', how='inner')
        j['val'] = j.reg100_nt - j.reg100
        C = j.groupby(['group', 'cell']).agg(val=('val', 'mean'), rmse_h=('rmse_h', 'mean'), rmse_gh=('rmse_gh', 'mean'),
                                              d=('d', 'first'), n=('val', 'size'), nan_h=('rmse_h', lambda x: x.isna().sum())).reset_index()
        P(f'-- {fam}: pairs {len(j)}; cells {len(C)}; NaN rmse_h in pairs {int(j.rmse_h.isna().sum())}')
        P(C.groupby('group')[['val', 'rmse_h', 'rmse_gh']].median().round(3).to_string())
        P(C.groupby('group').size().to_dict())
        Cx = C[C.group != 'lifted-RE33']
        for nm, s in [('all incl RE33', C), ('all excl RE33', Cx), ('lifted', C[C.group == 'lifted'])] + \
                [(g, C[C.group == g]) for g in ['truss-1', 'truss-conf', 'BOPE-probs']]:
            if len(s) >= 4:
                P(f'  {nm:14s} n={len(s):2d} rho(rmse_h,val)={stats.spearmanr(s.rmse_h, s.val)[0]:+.2f} '
                  f'rho(rmse_gh,val)={stats.spearmanr(s.rmse_gh, s.val)[0]:+.2f} p_h={stats.spearmanr(s.rmse_h, s.val)[1]:.3f}')
        lf = C[C.group == 'lifted']
        P(f'  lifted rho(d,val)={stats.spearmanr(lf.d, lf.val)[0]:+.2f} rho(d,rmse_h)={stats.spearmanr(lf.d, lf.rmse_h)[0]:+.2f}')
        P('  rmse_h range lifted+BOPE', round(C[C.group.isin(['lifted', 'BOPE-probs'])].rmse_h.min(), 3),
          round(C[C.group.isin(['lifted', 'BOPE-probs'])].rmse_h.max(), 3), 'truss',
          round(C[C.group.str.startswith('truss')].rmse_h.min(), 3), round(C[C.group.str.startswith('truss')].rmse_h.max(), 3))
        C.to_csv(os.path.join(OUT, f'task3_cells_{fam}.csv'), index=False)
    open(os.path.join(OUT, 'recompute.txt'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
