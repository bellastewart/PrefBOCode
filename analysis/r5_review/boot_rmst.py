"""Bootstrap (runs resampled within problem) 95% CI of KM median and restricted mean first-hit time (RMST to 100,
censored runs counted as 100) at eps=2; from out/hits_eps2.csv written by recompute.py."""
import numpy as np, pandas as pd, os
from recompute import km_med
h = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'hits_eps2.csv'))
rng = np.random.default_rng(0)
for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'bope_then_refine_knownS', 'residual_two_phase_lin_knownS', 'pbo_v3_knownS', 'pbo_v3']:
    out = []
    for ld in [0, 10, 20, 50]:
        g = h[(h.method == m) & (h.lift_d == ld)]
        grp = [x for _, x in g.groupby('problem')]
        meds, rm = [], []
        for b in range(2000):
            s = pd.concat([x.iloc[rng.integers(0, len(x), len(x))] for x in grp])
            meds.append(km_med(s['T'], s.E)); rm.append(s['T'].mean())
        meds = np.array(meds); lo, hi = np.percentile(meds, [2.5, 97.5])
        out.append(f"d={ld}: med {km_med(g['T'], g.E)} [{lo},{hi}] RMST {g['T'].mean():.1f} [{np.percentile(rm,2.5):.1f},{np.percentile(rm,97.5):.1f}]")
    print(m); print('   ' + '\n   '.join(out))
# paired (by problem, seed) RMST difference d=50 - native for SD and PM-PBO
for m in ['ours_v3_knownS', 'sim_design_composite_v3_knownS']:
    a = h[(h.method == m) & (h.lift_d == 50)].set_index(['problem', 'seed'])['T']
    b = h[(h.method == m) & (h.lift_d == 0)].set_index(['problem', 'seed'])['T']
    dd = (a - b); print(m, 'T(d=50)-T(native) mean', round(dd.mean(), 1), 'SE', round(dd.std(ddof=1) / np.sqrt(len(dd)), 1))
