"""Development table for a v4 design round (lifted RE37; DEVELOPMENT, selected, not evidence).
usage: python round_table.py V4ARM [V4ARM ...]   (logs: v6_dev_r* + existing v3 logs)
Regret in s at 20 and 100 comparisons; paired differences over seeds 0-9 (mean +- SE, wins, SE multiples);
criteria of the brief; S-recovery of the selection (final S_hat, first comparison with S_hat >= {0,1,2})."""
import json, glob, sys, numpy as np
SRC = sorted(glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v6_dev_r*/')) + [
    '/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/', '/global/u2/i/istewart/prefBO/results_v5/dev_r1/']
LAMD = {4: 'dnat', 20: 'L20', 50: 'L50'}


def load(arm, d):
    out = {}
    for p in SRC:
        for f in glob.glob(p + f'RE37_chebyshev_bump_*_{LAMD[d]}_*__{arm}__b100__s*.json'):
            j = json.load(open(f))
            if j['seed'] in out: continue
            s = j['noise_scale_s']
            cp = {c['n_human']: c for c in j['checkpoints']}
            r = {n: cp[n]['regret'] / s for n in cp}
            r.update(gh=cp[100]['regret_gh'] / s, a=cp[100]['regret_a'] / s, gh20=cp[20]['regret_gh'] / s, a20=cp[20]['regret_a'] / s,
                     NO=j['counts']['N_O'], wall=j['timing']['total'], hash=j['code_version'], v4=j.get('v4'))
            out[j['seed']] = r
    return out


def ms(x):
    x = np.asarray(x, float); return x.mean(), x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.nan


def paired(A, B, n):  # B - A at checkpoint n (positive = A better)
    sd = sorted(set(A) & set(B))
    d = np.array([B[s][n] - A[s][n] for s in sd])
    m, se = ms(d)
    return m, se, int((d > 0).sum()), len(sd)


def fmt(t):
    m, se, w, k = t
    return f'{m:+.2f} ± {se:.2f} ({w}/{k}, {m / se if se > 0 else np.inf:.1f} SE)'


arms_v4 = sys.argv[1:]
base = ['ours_v3', 'pbo_v3', 'sim_design_composite_v3', 'ours_v3_knownS', 'residual_two_phase_trueg', 'residual_two_phase_lin']
for d in (50, 20, 4):
    L = {a: load(a, d) for a in base + arms_v4 + ['sim_design_composite_v4', 'pbo_v4', 'sim_design_composite_v4e', 'ours_v4e_knownS']}
    L = {a: v for a, v in L.items() if v}
    if not any(a in L for a in arms_v4): continue
    print(f'\n===== d = {d} (development; seeds per arm in brackets) =====')
    for a, v in L.items():
        r100, r20 = ms([x[100] for x in v.values()]), ms([x[20] for x in v.values()])
        gh, aa = np.mean([x['gh'] for x in v.values()]), np.mean([x['a'] for x in v.values()])
        print(f'{a:32s} [{len(v):2d}] R100 {r100[0]:5.2f} ± {r100[1]:.2f} = {gh:.2f} + {aa:.2f} | R20 {r20[0]:5.2f} ± {r20[1]:.2f} '
              f'= {np.mean([x["gh20"] for x in v.values()]):.2f} + {np.mean([x["a20"] for x in v.values()]):.2f} | N_O {np.mean([x["NO"] for x in v.values()]):.1f} '
              f'| wall {np.median([x["wall"] for x in v.values()]):.0f} s | per-seed R100 {[round(v[s][100], 2) for s in sorted(v)]}')
    res = [a for a in ('residual_two_phase_trueg', 'residual_two_phase_lin') if a in L]
    for a in arms_v4:
        if a not in L: continue
        print(f'-- {a}')
        if 'pbo_v3' in L: print(f'   (a) pbo_v3 - {a} @100: {fmt(paired(L[a], L["pbo_v3"], 100))}')
        if res:
            best = min(res, key=lambda r: np.mean([x[100] for x in L[r].values()]))
            print(f'   (b) {best} (best proxy @100) - {a} @100: {fmt(paired(L[a], L[best], 100))}')
            for r in res: print(f'       {r} - {a} @100: {fmt(paired(L[a], L[r], 100))}')
            b20 = min(res, key=lambda r: np.mean([x[20] for x in L[r].values()]))
            print(f'   T2: {b20} (best proxy @20) - {a} @20: {fmt(paired(L[a], L[b20], 20))}')
        if 'ours_v3' in L: print(f'   ours_v3 - {a} @100: {fmt(paired(L[a], L["ours_v3"], 100))}; @20: {fmt(paired(L[a], L["ours_v3"], 20))}')
        v4 = [x['v4'] for x in L[a].values() if x['v4']]
        if v4 and not a.endswith('knownS'):
            fin = [x['S_hat_final'] for x in v4]
            first = []
            for x in v4:
                hit = [r['n_human'] for r in x['selection'] if {0, 1, 2} <= set(r['S'])]
                first.append(hit[0] if hit else None)
            print(f'   S_hat final: exact {sum(f == [0, 1, 2] for f in fin)}/{len(fin)}, contains S {sum({0, 1, 2} <= set(f) for f in fin)}, '
                  f'false {sum(len(set(f) - {0, 1, 2}) for f in fin)}, missed {sum(len({0, 1, 2} - set(f)) for f in fin)}; first full S at {first}')
            scr = [x['screening'] for x in v4 if x.get('screening')]
            if scr: print(f'   screening duels per run {np.mean([len(s) for s in scr]):.1f}, median outcome residual {np.median([i["resid_h"] for s in scr for i in s]):.4f}')
    if 'ours_v4e_knownS' in L and 'ours_v3_knownS' in L:
        print(f'-- told S: ours_v4e_knownS - ours_v3_knownS @100 (criterion: <= +0.3): '
              f'{fmt(paired(L["ours_v3_knownS"], L["ours_v4e_knownS"], 100))} [positive = v4e worse]; @20 {fmt(paired(L["ours_v3_knownS"], L["ours_v4e_knownS"], 20))}')
