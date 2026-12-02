"""Read-only sanity check of the logs present in suite_baselines (and paired comparison with ours_v2_beta1 in suite_breadth)."""
import json, glob, os, collections, numpy as np, sys
B = "/pscratch/sd/i/istewart/prefbo_runs/suite_baselines"; A = "/pscratch/sd/i/istewart/prefbo_runs/suite_breadth"
T = json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']
idx = {t['short']: i for i, t in enumerate(T, 1)}
ours = {}
for p in glob.glob(A + "/*__ours_v2_beta1__b100__s*.json") + glob.glob(A + "/*__pbo_v2_beta1__b100__s*.json"):
    L = json.load(open(p)); s = L['noise_scale_s']
    ours[(os.path.basename(p).split('__')[0], L['method']['name'], L['seed'])] = ([c['regret'] / s for c in L['checkpoints']])
files = sorted(glob.glob(B + "/*.json")); print(len(files), "logs;", len(glob.glob(B + "/*.failed")), ".failed;", len(glob.glob(B + "/*.tmp")), ".tmp")
R = collections.defaultdict(list); flags = collections.Counter(); codes = collections.Counter(); ex = []
for p in files:
    try: L = json.load(open(p))
    except Exception as e: flags['unreadable'] += 1; continue
    short, m, seed, s = os.path.basename(p).split('__')[0], L['method']['name'], L['seed'], L['noise_scale_s']
    cps = L['checkpoints']; codes[L['code_version']] += 1
    if [c['n_human'] for c in cps] != list(range(10, 101, 10)): flags[m + ': checkpoint grid'] += 1
    if any(c['regret'] < -1e-9 or not np.isfinite(c['regret']) for c in cps): flags[m + ': negative/non-finite regret'] += 1; ex.append(p)
    if any('candidate_floor' in c and c['candidate_floor'] > c['regret'] + 1e-9 for c in cps): flags[m + ': regret below candidate floor'] += 1; ex.append(p)
    if any('candidate_floor' in c and c['candidate_floor'] < -1e-9 for c in cps): flags[m + ': negative floor'] += 1
    c = L['counts']
    hb = c['N_O'] + c['N_D']
    if hb != 100: flags[m + f': human budget {hb}' + (' (task 4)' if idx[short] == 4 else '')] += 1
    if L.get('fit_failures', 0): flags[m + ': fit_failures>0'] += 1
    bs = L.get('baseline_settings', {})
    if bs.get('acq_failures', 0): flags[m + ': acq_failures>0'] += 1
    nc = [k for k in L.get('fit_status', {}) if k.startswith('not_conv')]
    fl = [cc.get('candidate_floor') for cc in cps]
    Dq = [frozenset((tuple(q['x1']), tuple(q['x2']))) for q in L['queries'] if q['type'] == 'D']
    last = Dq[-50:]; rep = (max(collections.Counter(last).values()) / len(last)) if last and 'pick' in m else np.nan
    npl = [r_.get('n_plausible', np.nan) for r_ in L.get('rounds', [])][-50:]
    R[(idx[short], m)].append(dict(seed=seed, r=[cc['regret'] / s for cc in cps], floor=(fl[-1] / s if fl[-1] is not None else np.nan), NS=c['N_S'], ncand=cps[-1].get('n_candidates', np.nan),
                                   c=bs.get('proxy_scale_final', np.nan), rep=rep, npl2=(np.mean(np.array(npl) <= 2) if npl and 'pick' in m else np.nan), ndist=len(set(Dq)), s=s, short=short, wall=L['timing']['total']))
print("code versions:", dict(codes)); print("flags:"); [print("  ", k, v) for k, v in sorted(flags.items())]; print("examples:", ex[:5])
meths = sorted({k[1] for k in R})
for m in meths:
    print(f"\n== {m}\n task n | R20 | R100 mean±se | cand floor (n_cand) | gap R100-floor | ours R100 | paired diff (m-ours)±se | vs pbo_v2 diff±se | N_S | wall s")
    w = t = l = 0
    for ti in range(1, 25):
        rs = R.get((ti, m))
        if not rs: continue
        r100 = np.array([x['r'][-1] for x in rs]); r20 = np.array([x['r'][1] for x in rs]); fl = np.array([x['floor'] for x in rs])
        d = np.array([x['r'][-1] - ours[(x['short'], 'ours_v2_beta1', x['seed'])][-1] for x in rs]); dp = np.array([x['r'][-1] - ours[(x['short'], 'pbo_v2_beta1', x['seed'])][-1] for x in rs])
        o = np.array([ours[(x['short'], 'ours_v2_beta1', x['seed'])][-1] for x in rs])
        se = lambda v: v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float('nan')
        verdict = 'OURS WINS' if d.mean() - 2 * se(d) > 0 else ('BASELINE WINS' if d.mean() + 2 * se(d) < 0 else ('tie' if abs(d.mean()) < 1 else 'unresolved'))
        w += verdict == 'OURS WINS'; l += verdict == 'BASELINE WINS'; t += verdict == 'tie'
        print(f" {ti:2d} {len(rs):2d} | {r20.mean():5.2f} | {r100.mean():5.2f}±{se(r100):.2f} | {np.nanmean(fl):5.2f} ({np.nanmean([x['ncand'] for x in rs]):.0f}) | {np.nanmean(r100 - fl):5.2f} | {o.mean():.2f} | {d.mean():+.2f}±{se(d):.2f} {verdict} | {dp.mean():+.2f}±{se(dp):.2f} | {np.mean([x['NS'] for x in rs]):.0f} | {np.mean([x['wall'] for x in rs]):.0f}"
              + (f" | top pair share of last 50 duels {np.nanmean([x['rep'] for x in rs]):.2f}, share of last-50 rounds with plausible set<=2: {np.nanmean([x['npl2'] for x in rs]):.2f}, distinct pairs {np.mean([x['ndist'] for x in rs]):.0f}; runs with gap>1s: {int(np.sum(r100 - fl > 1))}/{len(rs)}" if 'pick' in m else '')
              + (f" | c={np.nanmedian([x['c'] for x in rs]):.1f}, 1/s={1 / rs[0]['s']:.1f}" if 'residual' in m else ''))
    print(f"   tally over tasks present: ours wins {w}, tie {t}, baseline wins {l}")
