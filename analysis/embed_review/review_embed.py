"""Adversarial review recomputation of notes/63 (P1, P2, P3, S1, S5) from raw JSON logs. Own Wilcoxon (exact enumeration),
own bootstrap, own Holm. Not using analyse_embed.py."""
import json, glob, os, itertools, numpy as np, pandas as pd
RUNS = '/pscratch/sd/i/istewart/prefbo_runs'; ROOT = '/global/u2/i/istewart/prefBO'
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
def load(d, methods):
    out = {}
    for f in glob.glob(f'{RUNS}/{d}/*L50*.json'):
        b = os.path.basename(f); m = b.split('__')[1]
        if m not in methods: continue
        j = json.load(open(f)); s = j['noise_scale_s']
        ck = [c for c in j['checkpoints'] if c['n_human'] == 100]; assert len(ck) == 1
        assert abs(ck[0]['regret'] - j['final']['regret']) < 1e-12
        assert j['seed'] == int(b.split('__s')[-1][:-5])
        out[(j['task']['problem'], m, j['seed'])] = dict(r=j['final']['regret'] / s, gh=j['final']['regret_gh'] / s, a=j['final']['regret_a'] / s,
            NS=j['counts']['N_S'], sh=(c := ck[0].get('embed') or {}).get('share_A'), shr=c.get('share_random_expect'), code=j['code_version'])
    return out
V7 = load('v7_embed_heldout', {'pbo_v3_oracleA_knownS', 'pbo_v3_embedG_knownS', 'pbo_v3_oracleA', 'pbo_v3_embedG'})
V5 = load('v5_heldout_knownS', {'ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS'})
L = {**V7, **V5}
print('n d=50 logs v7', len(V7), 'v5', len(V5), 'codes', {v['code'] for v in V7.values()}, {v['code'] for v in V5.values()})
def R(p, m): return np.array([L[(p, m, s)]['r'] for s in range(10)])
def pooled(m): return np.mean([R(p, m) for p in PROBS], 0)
def wil(v, alt):  # exact one-sided signed-rank via enumeration
    v = np.asarray(v); v = v[v != 0]; n = len(v)
    rk = pd.Series(np.abs(v)).rank().values; T = rk[v > 0].sum()
    Ts = np.array([sum(rk[i] for i in range(n) if sg[i]) for sg in itertools.product([0, 1], repeat=n)])
    return np.mean(Ts >= T - 1e-9) if alt == 'g' else np.mean(Ts <= T + 1e-9)
def holm(ps):
    o = np.argsort(ps); adj = np.zeros(len(ps)); run = 0
    for i, k in enumerate(o): run = max(run, min(1, ps[k] * (len(ps) - i))); adj[k] = run
    return adj
IDX = np.random.default_rng(0).integers(0, 10, size=(10000, 10))
def bci(v): return np.percentile(np.asarray(v)[IDX].mean(1), [2.5, 97.5])
se = lambda v: np.std(v, ddof=1) / np.sqrt(len(v))
def test(nm, A, B):
    D = pooled(A) - pooled(B); pg, pl = wil(D, 'g'), wil(D, 'l'); ci = bci(D)
    per = {p: R(p, A) - R(p, B) for p in PROBS}; hp = holm(np.array([wil(per[p], 'g') for p in PROBS]))
    k = sum(per[p].mean() > 0 for p in PROBS)
    out = 'A' if (pg <= .05 and D.mean() >= .25 and k >= 3) else 'C' if (pl <= .05 and D.mean() <= -.25) else ('B-eq' if ci[0] > -.5 and ci[1] < .5 else 'B-inc')
    print(f'{nm}: mean {D.mean():+.3f} se {se(D):.3f} >0 {np.sum(D>0)}/10 pg {pg:.4f} pl {pl:.4f} CI [{ci[0]:+.3f},{ci[1]:+.3f}] k {k}/5 -> {out}')
    for i, p in enumerate(PROBS): print(f'   {p} {per[p].mean():+.3f} ({np.sum(per[p]>0)}/10) Holm p(>0) {hp[i]:.4f}')
    return D, per
OK, OURS, SD, PB, EK = 'pbo_v3_oracleA_knownS', 'ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'pbo_v3_embedG_knownS'
D1, per1 = test('P1', OK, OURS); test('P2', OK, SD); test('P3 D3', PB, OK); test('S1', EK, PB)
pb, orc, ou = pooled(PB), pooled(OK), pooled(OURS)
G = (pb.mean() - orc.mean()) / (pb.mean() - ou.mean())
Gb = (pb[IDX].mean(1) - orc[IDX].mean(1)) / (pb[IDX].mean(1) - ou[IDX].mean(1))
print(f'P3: pbo {pb.mean():.3f} orc {orc.mean():.3f} ours {ou.mean():.3f} sd {pooled(SD).mean():.3f} G {G:.3f} CI {np.percentile(Gb,[2.5,97.5]).round(3)}')
print('S1 share_A d=50 embedG_knownS median', np.median([L[(p, EK, s)]['sh'] for p in PROBS for s in range(10)]),
      'logged chance values', sorted({L[(p, EK, 0)]['shr'] for p in PROBS}))
print('N_S ours d=50', np.mean([L[(p, OURS, s)]['NS'] for p in PROBS for s in range(10)]), 'SD', np.mean([L[(p, SD, s)]['NS'] for p in PROBS for s in range(10)]))
# leave-one-out and sensitivity
for q in PROBS:
    v = np.mean([per1[p] for p in PROBS if p != q], 0); print(f'P1 drop {q}: {v.mean():+.3f} pg {wil(v,"g"):.4f} CI {bci(v).round(3)}')
med = np.median([per1[p] for p in PROBS], 0); print('P1 per-seed MEDIAN over problems', med.round(2), 'pg', wil(med, 'g'))
# sign test per cell-seed
allD = np.concatenate([per1[p] for p in PROBS]); print('P1 cell-seeds >0:', np.sum(allD > 0), '/50')
# S5
H = pd.read_csv(f'{ROOT}/results_v7_embed/hesbo_floor/hesbo_floor.csv')
for de in (10, 5, 20):
    k = 0; c8 = 0; fl = []
    for p in PROBS:
        x = H[(H.problem == p) & (H.d_e == de)]; assert sorted(x.seed) == list(range(10))
        n = int((x.floor_s > R(p, OURS).mean()).sum()); k += n; c8 += n >= 8; fl += list(x.floor_s)
    print(f'S5 d_e={de}: {k}/50 > ours cell mean, cells>=8: {c8}/5, median {np.median(fl):.2f}, min {np.min(fl):.2f}; ours max cell mean {max(R(p,OURS).mean() for p in PROBS):.2f}')
