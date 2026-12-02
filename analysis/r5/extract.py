"""R5 cheap analyses: read per-run JSON logs directly into tidy CSVs (no project summariser).

Outputs (analysis/r5/out/):
  checkpoints.csv  one row per (run, checkpoint); regret in noise scales (regret / noise_scale_s)
  finals.csv       one row per run at n=100 checkpoint, with the final model's diagnostics (rmse_h, rmse_gh, ...)
RE35-native rescoring (analysis_heldout/optimum_check.csv) is applied afterwards in the analysis scripts.
"""
import json
import os
import sys

import pandas as pd

RUNS = '/pscratch/sd/i/istewart/prefbo_runs'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
DIRS = ['v5_heldout_knownS', 'v5_K6_baselines', 'v5_K7_residual_knownS', 'v5_bopeprobs_B', 'v5_bopeprobs_C', 'v5_truss_conf', 'suite_lift']
DIAG = ['rmse_h', 'rmse_h_spread', 'sd_h_spread', 'sd_h_uniform', 'rmse_gh', 'corr_gh', 'rmse_U', 'rmse_U_a0',
        'rmse_a', 'rmse_a_a0', 'corr_a', 'sd_U']


def main():
    os.makedirs(OUT, exist_ok=True)
    cps, fins, bad = [], [], []
    for sub in DIRS:
        d = os.path.join(RUNS, sub)
        for nm in sorted(os.listdir(d)):
            if not nm.endswith('.json'):
                continue
            try:
                j = json.load(open(os.path.join(d, nm)))
            except Exception as e:
                bad.append((sub, nm, repr(e)[:60]))
                continue
            t = j['task']
            s = float(j['noise_scale_s'])
            base = dict(dir=sub, cell=nm.split('__')[0], problem=t['problem'], g=t['g'], lam=float(t['lam']),
                        lift_d=int(t.get('lift_d') or 0), d=len(j['x_opt']), method=j['cli']['method'],
                        seed=int(j['seed']), s=s, a_coords=str(t.get('a_coords')))
            for c in j['checkpoints']:
                cps.append(dict(base, n=int(c['n_human']), regret=c['regret'] / s, N_S=c.get('N_S'),
                                N_O=c.get('N_O'), N_D=c.get('N_D')))
            last = [c for c in j['checkpoints'] if int(c['n_human']) == 100]
            if not last:
                bad.append((sub, nm, 'no n=100 checkpoint'))
                continue
            c = last[0]
            row = dict(base, regret100=c['regret'] / s, final_regret=j['final']['regret'] / s,
                       N_S=j['counts']['N_S'], N_O=j['counts']['N_O'], N_D=j['counts']['N_D'])
            dg = c.get('diag') or {}
            for k in DIAG:
                row[k] = dg.get(k)
            fins.append(row)
    pd.DataFrame(cps).to_csv(os.path.join(OUT, 'checkpoints.csv'), index=False)
    pd.DataFrame(fins).to_csv(os.path.join(OUT, 'finals.csv'), index=False)
    print(f'{len(fins)} runs, {len(cps)} checkpoint rows, {len(bad)} unreadable/incomplete', file=sys.stderr)
    for b in bad[:20]:
        print('  ', b, file=sys.stderr)


if __name__ == '__main__':
    main()
