"""Round-1 log reading: why does selection find S for sim_design_v4 / pbo_v4 but not for ours_v4?"""
import json, glob, numpy as np
R = '/pscratch/sd/i/istewart/prefbo_runs/v6_dev_r1/'
for arm in ('ours_v4', 'sim_design_composite_v4', 'ours_v4B', 'sim_design_composite_v4B', 'pbo_v4'):
    inc, s2, rho, rhoS, nD40, gains, rS, kfin = [], [], [], [], [], [], [], []
    for f in sorted(glob.glob(R + f'*__{arm}__b100__s*.json')):
        j = json.load(open(f))
        for r in j['v4']['selection']:
            inc.append([v in r['cand'] or v in r['start'] for v in (0, 1, 2)])
        p = j['checkpoints'][-1]['hyper']['pref']; s2.append(p['outputscale']); rho.append(p.get('rho', np.nan)); rhoS.append(p.get('rho_S', np.nan))
        p40 = [c for c in j['checkpoints'] if c['n_human'] == 40][0]['hyper']['pref']
        lsR = p40.get('ls_R')
        if lsR:
            S = p40['S_hat']; R_ = [v for v in range(50) if v not in S]; d = dict(zip(R_, lsR))
            rS.append([sorted(lsR).index(d[v]) if v in d else -1 for v in (0, 1, 2)])
        gains += [m['gain'] for r in j['v4']['selection'] for m in r['moves']]
        rd = [r for r in j['rounds'] if r['action'] == 'D']
    inc = np.array(inc)
    print(f"{arm:28s} true coord tried/in S per revision {inc.mean(0).round(2)} | final s2 {np.median(s2):.2f} rho_diffuse {np.nanmedian(rho):.2f} rho_S {np.nanmedian(rhoS):.2f} "
          f"| rank of 0,1,2 in diffuse ls @40 (median, -1 = in S) {np.median(np.array(rS), 0) if rS else '-'} | moves {len(gains)}, median gain {np.median(gains):.2f}")
