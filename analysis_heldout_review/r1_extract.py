"""r1: independent extraction of every held-out / breadth log (adversarial review, notes/31).
Reads the raw JSON logs only (no analyst code). One row per (log, checkpoint) -> r1_runs.pkl (pandas), with x_rec kept
for d = 50 and native cells (for rescoring and splicing)."""
import json, glob, pickle, sys
import numpy as np, pandas as pd
R = '/pscratch/sd/i/istewart/prefbo_runs'
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout_review'
rows, X, meta = [], {}, []
for d in ('v5_heldout_knownS', 'v5_heldout_knownS_baselines', 'v5_breadth_knownS'):
    fs = sorted(glob.glob(f'{R}/{d}/*.json'))
    print(d, len(fs), flush=True)
    for f in fs:
        j = json.load(open(f)); t = j['task']; m = j['method']['name']
        s = j.get('noise_scale_s') or j['refs']['s']
        key = (d, t['problem'], t['g'], t['lam'], t.get('lift_d'), m, j['seed'])
        D = len(j['final']['x_rec'])
        q = j.get('queries', [])
        nq = {'S': 0, 'O': 0, 'D': 0}
        for qq in q: nq[qq['type']] = nq.get(qq['type'], 0) + 1
        # outcome duels by stage (v3 rounds carry 'stage')
        st2O = sum(1 for r in j.get('rounds', []) if r.get('action') == 'O' and r.get('stage') == 2)
        meta.append(dict(dir=d, problem=t['problem'], g=t['g'], lam=t['lam'], lift_d=t.get('lift_d'), D=D, method=m, seed=j['seed'],
                         code=j.get('code_version'), u_opt=j['u_opt'], s=s, c_a=j.get('c_a'), N_S=j['counts']['N_S'],
                         N_O=j['counts']['N_O'], N_D=j['counts']['N_D'], qS=nq['S'], qO=nq['O'], qD=nq['D'], stage2_O=st2O,
                         fit_failures=j.get('fit_failures'), wall=j.get('timing', {}).get('total'), file=f.split('/')[-1],
                         schedule=j.get('schedule'), a_coords=tuple(t['a_coords'])))
        for c in j['checkpoints']:
            rows.append(dict(dir=d, problem=t['problem'], g=t['g'], lam=t['lam'], lift_d=t.get('lift_d'), D=D, method=m,
                             seed=j['seed'], n=c['n_human'], regret_raw=c['regret'], gh_raw=c.get('regret_gh'),
                             a_raw=c.get('regret_a'), s=s, u_opt=j['u_opt'], N_S=c.get('N_S'), N_O=c.get('N_O'), N_D=c.get('N_D')))
            if D == 50 or t.get('lift_d') is None:
                X[key + (c['n_human'],)] = np.array(c['x_rec'])
        if D == 50 or t.get('lift_d') is None:
            X[key + ('xopt',)] = np.array(j['x_opt'])
df = pd.DataFrame(rows); mt = pd.DataFrame(meta)
df['regret'] = df.regret_raw / df.s; df['gh'] = df.gh_raw / df.s; df['a'] = df.a_raw / df.s
df.to_pickle(f'{OUT}/r1_runs.pkl'); mt.to_pickle(f'{OUT}/r1_meta.pkl')
pickle.dump(X, open(f'{OUT}/r1_xrec.pkl', 'wb'))
print(len(df), 'checkpoint rows;', len(mt), 'logs')
print(mt.groupby(['dir', 'code']).size())
print('seeds per (cell,method) not 0-9:', (mt.groupby(['dir', 'problem', 'g', 'lam', 'lift_d', 'method'], dropna=False).seed.apply(lambda s: sorted(s) != list(range(10)))).sum())
print('checkpoint counts:', df.groupby(['dir', 'problem', 'g', 'lam', 'lift_d', 'method', 'seed'], dropna=False).size().value_counts().to_dict())
