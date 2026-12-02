"""Round-2 log reading: what limits sim_design_composite_v4s (g∘h part 0.56 s vs 0.08 s told S)?"""
import json, glob, numpy as np
R = '/pscratch/sd/i/istewart/prefbo_runs/v6_dev_r2/'
rows = []
for f in sorted(glob.glob(R + '*__sim_design_composite_v4s__b100__s*.json')):
    j = json.load(open(f)); s = j['noise_scale_s']; p = j['checkpoints'][-1]['hyper']['pref']
    S = p['S_hat']; fp = [v for v in S if v not in (0, 1, 2)]
    lsS = dict(zip(S, p['ls_S'])); lsR = sorted(p['ls_R'])
    rows.append((j['seed'], j['final']['regret'] / s, j['final']['regret_gh'] / s, j['final']['regret_a'] / s, len(fp), p['rho'], p.get('rho_S'), p['outputscale'],
                 np.round([lsS[v] for v in fp], 2).tolist(), np.round(lsR[:3], 2).tolist(), [round(c['regret_gh'] / s, 2) for c in j['checkpoints']][3::2]))
    print('seed %d R %.2f gh %.2f a %.2f | false in S %d rho_diffuse %.3f rho_S %.2f s2 %.1f | ls of false S coords %s | shortest diffuse ls %s | gh @40,60,80,100 %s' % rows[-1])
r = np.array([x[:8] for x in rows], float)
print('corr(gh, #false) %.2f; corr(gh, rho_diffuse) %.2f; corr(gh, rho_diffuse*s2) %.2f' % (np.corrcoef(r[:, 2], r[:, 4])[0, 1], np.corrcoef(r[:, 2], r[:, 5])[0, 1], np.corrcoef(r[:, 2], r[:, 5] * r[:, 7])[0, 1]))
