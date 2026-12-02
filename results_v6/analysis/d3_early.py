"""Diagnosis 3 (log reading only): early-budget regret on the development task (lifted RE37), existing logs.
Mean regret (s) at comparisons 10..50 and 100, with the g∘h / a split at 20, and N_O at 20."""
import json, glob, numpy as np
P = {'v5_R3_dev': '/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/', 'dev_r1': '/global/u2/i/istewart/prefBO/results_v5/dev_r1/',
     'dev3': '/global/u2/i/istewart/prefBO/baselines/dev3/logs/'}
for d in (50, 20):
    for arm in ['ours_v3', 'sim_design_composite_v3', 'pbo_v3', 'ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'ours_v3_sparse',
                'residual_two_phase_trueg_knownS', 'residual_two_phase_lin_knownS', 'bope_then_refine_knownS']:
        fs = []
        for p in P.values(): fs += glob.glob(p + f'RE37_chebyshev_bump_*_L{d}_*__{arm}__b100__s*.json')
        if not fs: continue
        R = {}; seeds = set()
        for f in fs:
            j = json.load(open(f)); s = j['noise_scale_s']
            if j['seed'] in seeds: continue
            seeds.add(j['seed'])
            for c in j['checkpoints']:
                R.setdefault(c['n_human'], []).append((c['regret'] / s, c['regret_gh'] / s, c['regret_a'] / s, c['N_O']))
        line = ' '.join(f"{n}:{np.mean([r[0] for r in R[n]]):5.2f}" for n in (10, 20, 30, 40, 50, 100) if n in R)
        r20 = np.array(R[20])
        print(f"d={d} {arm:34s} n={len(seeds):2d} {line} | @20 gh {r20[:,1].mean():.2f} a {r20[:,2].mean():.2f} N_O {r20[:,3].mean():.1f}")
