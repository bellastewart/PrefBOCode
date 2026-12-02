"""Diagnosis 1 (log reading only, no model fit, no method run): how do the SAAS-MAP arms of v5 round 3 treat the
three a-coordinates S = {0,1,2} over the run?  Lifted RE37 (development task), d = 20 and 50, seeds 0-9.
active(i) := fitted design lengthscale of variable i < 5 (relevant ones are 0.2-0.6, switched-off ones 1e2-1e4)."""
import json, glob, numpy as np
R = '/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/'
for d in (50, 20):
    for arm in ('ours_v3_sparse', 'sim_design_composite_v3_sparse', 'pbo_v3_sparse', 'ours_v3_knownS'):
        rows = []
        for f in sorted(glob.glob(R + f'RE37_*L{d}_*__{arm}__b100__s*.json')):
            j = json.load(open(f)); s = j['noise_scale_s']
            tp, fp, taub, seq = [], [], [], ''
            for c in j['checkpoints']:
                h = c['hyper']['pref']; la = np.array(h.get('ls_a', h.get('lengthscale')))
                if arm.startswith('pbo'):
                    la = la  # plain kernel: design lengthscales
                act = la < 5
                if arm.endswith('knownS'):
                    tp.append(int(act.sum())); fp.append(0)
                else:
                    tp.append(int(act[:3].sum())); fp.append(int(act[3:].sum()))
                taub.append(h.get('tau', np.nan))
            fs = j['fit_status']; nfit = sum(v for k, v in fs.items() if k not in ('count',))
            lim = sum(v for k, v in fs.items() if 'ITERATIONS' in k)
            first3 = next((c['n_human'] for c, t in zip(j['checkpoints'], tp) if t == 3), None)
            rows.append(dict(seed=j['seed'], R=j['final']['regret'] / s, gh=j['final']['regret_gh'] / s, a=j['final']['regret_a'] / s,
                             tp=tp, fp=fp, tau=np.round(taub[-1], 4), first3=first3, lim=lim / max(nfit, 1), NO=j['counts']['N_O']))
        if not rows: continue
        print(f'== d={d} {arm}')
        for r in rows:
            print(f"  s{r['seed']}: R {r['R']:.2f} = {r['gh']:.2f} + {r['a']:.2f}; S active per checkpoint {''.join(map(str, r['tp']))}; "
                  f"false active {r['fp']}; all-3 first at {r['first3']}; tau_final {r['tau']}; fits at iter limit {r['lim']:.0%}; N_O {r['NO']}")
        A = np.array([r['tp'] for r in rows]); F = np.array([r['fp'] for r in rows])
        print(f"  mean S active by checkpoint {np.round(A.mean(0), 1).tolist()}; mean false active {np.round(F.mean(0), 1).tolist()}")
        print(f"  runs with all 3 found at the end {(A[:, -1] == 3).sum()}/10; a part of those {np.mean([r['a'] for r in rows if r['tp'][-1] == 3]) if (A[:, -1] == 3).any() else float('nan'):.2f}, others "
              f"{np.mean([r['a'] for r in rows if r['tp'][-1] < 3]) if (A[:, -1] < 3).any() else float('nan'):.2f}")
