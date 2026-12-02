"""Read-only: what the stuck development runs did (author's logs in baselines/dev2/logs)."""
import json, sys, numpy as np
D = '/global/u2/i/istewart/prefBO/baselines/dev2/logs/RE37_chebyshev_bump_lam1_dnat_c26987__%s__b100__s%d.json'
for m, seed in [(a, int(b)) for a, b in (x.split(':') for x in sys.argv[1:])]:
    L = json.load(open(D % (m, seed))); s = L['noise_scale_s']; xo = np.array(L['x_opt'])
    print(f"\n=== {m} seed {seed}; x_opt {np.round(xo, 2)}; c_prior {L['baseline_settings'].get('c_prior')}; schedule head {L['schedule'][:40]}")
    Dq = [q for q in L['queries'] if q['type'] == 'D']
    for cp in L['checkpoints']:
        n = cp['n_human']; h = cp['hyper']['pref']; dg = cp.get('diag', {})
        blk = Dq[n - 10:n]; dist = [np.abs(np.array(q['x1']) - np.array(q['x2'])).max() for q in blk]
        rr = [r for r in L['rounds'] if r['action'] == 'D' and n - 10 <= r['n_human'] < n]
        pairs = len({frozenset((tuple(q['x1']), tuple(q['x2']))) for q in blk})
        dref = [min(np.abs(np.array(q['x1']) - np.array(cp['x_rec'])).max(), np.abs(np.array(q['x2']) - np.array(cp['x_rec'])).max()) for q in blk]
        print(f" n={n:3d} N_S={cp['N_S']:2d} R={cp['regret']/s:5.2f} x_rec={np.round(cp['x_rec'],2)} scale={np.round(h.get('proxy_scale', h.get('proxy_weights')),1)} s2={h['outputscale']:.2f} ls={np.round(h['lengthscale'],2)} "
              f"| last10: n_plaus {np.mean([r['n_plausible'] for r in rr]):.1f}/{np.mean([r['n_cand'] for r in rr]):.0f} u_D {np.mean([r['u_D'] for r in rr]):.2f} u_S {np.mean([r['u_S'] for r in rr]):.2f} pair sup-dist {np.mean(dist):.3f} (max {np.max(dist):.2f}) first-wins {np.mean([q['label'] for q in blk]):.1f} "
              f"| corr_U {dg.get('corr_U', float('nan')):.2f} slope_U {dg.get('slope_U', float('nan')):.2f} slope_gh {dg.get('slope_gh', float('nan')):.2f} rmse_h {dg.get('rmse_h', float('nan')):.3f}")
