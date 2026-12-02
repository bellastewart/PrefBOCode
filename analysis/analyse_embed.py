"""analyse_embed.py — independent analysis of the v7 embedding block, strictly per notes/62 (FROZEN, sha256 82776b1a...).
Reads the JSON logs directly (no summarize_v2 / compact_tables / cost_table). Regret in multiples of s at 100 comparisons.
Paired by seed; pooled statistic = per-seed mean over the five d = 50 problems; exact Wilcoxon signed-rank over 10 seeds;
Holm over the five problems; 95 % seed-bootstrap (10,000 resamples of the 10 seeds, numpy default_rng(0)).
Every final x_rec is rescored with the frozen v7 task code (read-only import) to check the logged regret.
RE35-native rescoring of notes/30 applied to the (descriptive) RE35 native cell. Output: stdout (-> analysis/embed_out/)."""
import os, sys, json, glob, re, hashlib, collections
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'; sys.dont_write_bytecode = True
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed')
import numpy as np, pandas as pd, torch
from scipy.stats import wilcoxon
torch.set_num_threads(4)
from pmpbo.task import Task, TaskConfig

ROOT = '/global/u2/i/istewart/prefBO'; RUNS = '/pscratch/sd/i/istewart/prefbo_runs'
OUTD = f'{ROOT}/analysis/embed_out'; os.makedirs(OUTD, exist_ok=True)
pr = lambda *a: print(*a, flush=True)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40); pd.set_option('display.max_rows', 500)

# ---------------------------------------------------------------- 0. pre-registration hash
h = hashlib.sha256(open(f'{ROOT}/notes/62_prereg_embedding_FROZEN.md', 'rb').read()).hexdigest()
pr('prereg sha256', h, 'OK' if h == '82776b1aebc18ad49e5dd993c95319bbcf6fd37be804d8204e2f7f653225239c' else 'MISMATCH -> STOP')
assert h.startswith('82776b1a')
for fn in ('E1_oracle.tasks', 'E2_learned_embedding.tasks'):
    pr(fn, hashlib.sha256(open(f'{ROOT}/baselines/tasks_embed/{fn}', 'rb').read()).hexdigest()[:16])
pr('hesbo_floor.py', hashlib.sha256(open(f'{ROOT}/results_v7_embed/hesbo_floor/hesbo_floor.py', 'rb').read()).hexdigest()[:16])

# ---------------------------------------------------------------- 1. tasks <-> logs
def parse(line):
    a = line.split(); g = lambda k: a[a.index(k) + 1] if k in a else None
    return dict(problem=g('--problem'), g=g('--g'), lam=round(float(g('--lam')), 6), lift_d=int(g('--lift-d')) if g('--lift-d') else None,
                method=g('--method'), seed=int(g('--seed')), budget=int(g('--budget')), out=g('--out'), ck=int(g('--checkpoint-every')),
                a_coords=tuple(int(x) for x in a[a.index('--a-coords') + 1:a.index('--a-coords') + 4]), te=float(g('--target-err')))
key = lambda p, g, lam, L, m, s: (p, g, round(float(lam), 6), L, m, int(s))
expected = {}; dups = []
for fn in ('E1_oracle.tasks', 'E2_learned_embedding.tasks'):
    for l in open(f'{ROOT}/baselines/tasks_embed/{fn}'):
        if not l.strip(): continue
        q = parse(l); k = key(q['problem'], q['g'], q['lam'], q['lift_d'], q['method'], q['seed'])
        if k in expected: dups.append(k)
        expected[k] = q
pr('task lines', len(expected), 'duplicate lines', len(dups))
pr('task budgets', {q['budget'] for q in expected.values()}, 'checkpoint_every', {q['ck'] for q in expected.values()},
   'a_coords', {q['a_coords'] for q in expected.values()}, 'target_err', {q['te'] for q in expected.values()},
   'out', {q['out'] for q in expected.values()})
# K1 pbo_v3_knownS lines identical apart from --method/--out
k1 = [l.strip() for l in open(f'{ROOT}/results_v5/tasks/K1_heldout_core.tasks') if '--method pbo_v3_knownS ' in l]
strip = lambda l: re.sub(r'--out \S+', '', re.sub(r'--method \S+', '', l)).split()
k1set = {' '.join(strip(l)) for l in k1}
mism = [l for fn in ('E1_oracle.tasks', 'E2_learned_embedding.tasks') for l in open(f'{ROOT}/baselines/tasks_embed/{fn}') if l.strip() and ' '.join(strip(l.strip())) not in k1set]
pr('E-lines not equal to a K1 pbo_v3_knownS line (after removing --method/--out):', len(mism))

fz = json.load(open(f'{ROOT}/results_v5/frozen_heldout.json'))
HO = {(c['problem'], c['g'], round(c['lam'], 6), c['lift_d']): c for c in fz['heldout_cells']}
pr('frozen held-out cells', len(HO), 'lifted', sum(1 for k in HO if k[3]))

V7 = f'{RUNS}/v7_embed_heldout'
found = collections.Counter(); logs = {}; stray = []
for f in sorted(glob.glob(f'{V7}/*.json')):
    j = json.load(open(f)); t = j['task']
    k = key(t['problem'], t['g'], t['lam'], t.get('lift_d'), j['method']['name'], j['seed'])
    found[k] += 1; logs[k] = j
    if k not in expected: stray.append(f)
missing = [k for k in expected if not found[k]]; multi = [k for k, v in found.items() if v > 1]
pr('v7 logs', sum(found.values()), 'missing', len(missing), 'multiple', len(multi), 'stray', len(stray))
pr('per arm', collections.Counter(k[4] for k in logs))
pr('code_version', collections.Counter(j['code_version'] for j in logs.values()))
pr('budget/ckpts', collections.Counter((j['budget'], len(j['checkpoints']), j['checkpoints'][-1]['n_human']) for j in logs.values()))
pr('cells not in frozen held-out set:', sum(1 for k in logs if k[:4] not in HO))
pr('fit_failures>0:', sum(1 for j in logs.values() if j.get('fit_failures')))

# comparison arms (v5_heldout_knownS)
CMP_ARMS = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'ours_v3', 'sim_design_composite_v3', 'pbo_v3']
cmp = {}
for f in sorted(glob.glob(f'{RUNS}/v5_heldout_knownS/*.json')):
    m = os.path.basename(f).split('__')[1]
    if m not in CMP_ARMS: continue
    j = json.load(open(f)); t = j['task']
    k = key(t['problem'], t['g'], t['lam'], t.get('lift_d'), m, j['seed'])
    assert k not in cmp; cmp[k] = j
pr('comparison logs', len(cmp), collections.Counter(k[4] for k in cmp), 'codes', collections.Counter(j['code_version'] for j in cmp.values()))
pr('comparison cells all in held-out set:', all(k[:4] in HO for k in cmp), '; each arm x cell has seeds 0-9:',
   all(sorted(k[5] for k in cmp if k[:4] == c and k[4] == m) == list(range(10)) for c in HO for m in CMP_ARMS))

# pairing: u_opt, s, x_opt, D, lift seed per cell (and against frozen_heldout u_opt / s)
bad = []
allL = {**{('v7',) + k: j for k, j in logs.items()}, **{('v5',) + k: j for k, j in cmp.items()}}
ref = {}
for kk, j in allL.items():
    c = kk[1:5]; fzc = HO[c]
    sig = (j['u_opt'], j['noise_scale_s'], tuple(j['x_opt']), len(j['x_opt']), j['task'].get('lift_seed'), j['task']['a_coords'] and tuple(j['task']['a_coords']), j['task']['target_err'])
    if c not in ref: ref[c] = sig
    if sig != ref[c]: bad.append(('cell signature differs', kk))
    if abs(j['u_opt'] - fzc['u_opt']) > 0 or abs(j['noise_scale_s'] - fzc['s']) > 1e-15 or len(j['x_opt']) != fzc['d']: bad.append(('frozen u_opt/s/d', kk))
pr('pairing problems (u_opt, s, x_opt, d, lift_seed, a_coords, target_err identical across all arms and = frozen_heldout):', len(bad), bad[:5])

# ---------------------------------------------------------------- 2. rescoring check of every final x_rec (v7 code)
T = {}
def task(j):
    c = dict(j['task']); c['a_coords'] = tuple(c['a_coords']); kk = json.dumps(c, sort_keys=True)
    if kk not in T: T[kk] = Task(TaskConfig(**c))
    return T[kk]
mx = 0.0
for k, j in list(logs.items()) + list(cmp.items()):
    t = task(j); s = j['noise_scale_s']
    with torch.no_grad():
        U = float(t.U(torch.tensor(j['final']['x_rec']).double()[None]))
    mx = max(mx, abs((j['u_opt'] - U) / s - j['final']['regret'] / s))
pr(f'rescored vs logged final regret, max |diff| {mx:.2e} s (v7 task code, {len(logs) + len(cmp)} logs)')
# RE35 native correction (notes/30 / analysis_heldout/optimum_check.csv)
OC = pd.read_csv(f'{ROOT}/analysis_heldout/optimum_check.csv')
o = OC[(OC.problem == 'RE35') & (OC.g == 'chebyshev') & OC.lift_d.isna()].iloc[0]
cN = ('RE35', 'chebyshev', round(o.lam, 6), None)
jN = next(j for k, j in logs.items() if k[:4] == cN); tN = task(jN); sN = jN['noise_scale_s']
xn = torch.tensor(json.loads(o.x_new)).double()[None]; xo = torch.tensor(jN['x_opt']).double()[None]
with torch.no_grad():
    RSC = dict(dreg=(float(tN.U(xn)) - jN['u_opt']) / sN, dgh=(float(tN.g(tN.h(xn))) - float(tN.g(tN.h(xo)))) / sN,
               da=(float(tN.a(xn)) - float(tN.a(xo))) / sN)
pr(f'RE35 native rescoring (notes/30): +{RSC["dreg"]:.4f} s to every regret (parts {RSC["dgh"]:+.3f} / {RSC["da"]:+.3f}); notes/30 value +0.0943')

# ---------------------------------------------------------------- 3. tidy table
rows = []
for src, D in (('v7', logs), ('v5', cmp)):
    for k, j in D.items():
        s = j['noise_scale_s']; f = j['final']; ck = j['checkpoints'][-1]
        r, gh, a = f['regret'] / s, f['regret_gh'] / s, f['regret_a'] / s
        if k[:4] == cN: r += RSC['dreg']; gh += RSC['dgh']; a += RSC['da']
        emb = ck.get('embed') or {}
        fs = j.get('fit_status') or {}
        rows.append(dict(src=src, problem=k[0], g=k[1], lam=k[2], lift=k[3], d=len(j['x_opt']), method=k[4], seed=k[5], regret=r, gh=gh, a=a,
                         N_S=j['counts']['N_S'], N_O=j['counts']['N_O'], N_D=j['counts']['N_D'], share_A=emb.get('share_A'),
                         share_rand=emb.get('share_random_expect'), fs=json.dumps(fs, sort_keys=True), fit_failures=j.get('fit_failures')))
R = pd.DataFrame(rows); R.to_csv(f'{OUTD}/runs_embed.csv', index=False)
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
OK, OA, EK, EG = 'pbo_v3_oracleA_knownS', 'pbo_v3_oracleA', 'pbo_v3_embedG_knownS', 'pbo_v3_embedG'
OURS, SDK, PBOK = 'ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS'
def reg(p, d, m, col='regret'):
    x = R[(R.problem == p) & (R.d == d) & (R.method == m)].set_index('seed')[col].sort_index()
    assert list(x.index) == list(range(10)), (p, d, m, list(x.index)); return x.values
se = lambda v: np.std(v, ddof=1) / np.sqrt(len(v))
def wx(v, alt):
    v = np.asarray(v, float)
    if np.all(v == 0): return 1.0
    return wilcoxon(v, alternative=alt, method='exact').pvalue
def holm(ps):
    ps = np.asarray(ps, float); o = np.argsort(ps); adj = np.empty_like(ps); run = 0
    for r_, i in enumerate(o): run = max(run, min(1, ps[i] * (len(ps) - r_))); adj[i] = run
    return adj
def boot_mean(v):
    rng = np.random.default_rng(0); idx = rng.integers(0, 10, size=(10000, 10)); b = np.asarray(v)[idx].mean(1)
    return np.percentile(b, [2.5, 97.5])
f2 = lambda v: f'{np.mean(v):+.3f} ± {se(v):.3f}'

def paired(name, A, B):
    """D = regret(A) - regret(B) at d = 50."""
    Dp = {p: reg(p, 50, A) - reg(p, 50, B) for p in PROBS}
    pooled = np.mean([Dp[p] for p in PROBS], axis=0)
    pg, pl = wx(pooled, 'greater'), wx(pooled, 'less'); ci = boot_mean(pooled)
    pr(f'\n{name}: D = regret({A}) - regret({B}) at d = 50')
    pr(f'  per-seed pooled: [{" ".join("%+.2f" % x for x in pooled)}]')
    pr(f'  pooled mean {f2(pooled)} s; median {np.median(pooled):+.3f}; seeds > 0: {np.sum(pooled > 0)}/10; one-sided p(D>0) = {pg:.4f}, p(D<0) = {pl:.4f}; '
       f'two-sided {wilcoxon(pooled, method="exact").pvalue:.4f}; 95% seed-bootstrap CI [{ci[0]:+.3f}, {ci[1]:+.3f}]')
    pgs = [wx(Dp[p], 'greater') for p in PROBS]; pls = [wx(Dp[p], 'less') for p in PROBS]; hg, hl = holm(pgs), holm(pls)
    for i, p in enumerate(PROBS):
        pr(f'    {p}: {f2(Dp[p])} ({np.sum(Dp[p] > 0)}/10 > 0); p(>0) {pgs[i]:.4f} Holm {hg[i]:.4f}; p(<0) {pls[i]:.4f} Holm {hl[i]:.4f}')
    k = sum(np.mean(Dp[p]) > 0 for p in PROBS)
    return dict(pooled=pooled, mean=pooled.mean(), se=se(pooled), pg=pg, pl=pl, ci=ci, k=k, Dp=Dp, kneg=sum(np.mean(Dp[p]) < 0 for p in PROBS))
def outcome(r):
    if r['pg'] <= 0.05 and r['mean'] >= 0.25 and r['k'] >= 3: return 'A'
    if r['pl'] <= 0.05 and r['mean'] <= -0.25: return 'C'
    return 'B-eq' if (r['ci'][0] > -0.5 and r['ci'][1] < 0.5) else 'B-inc'

pr('\n' + '=' * 110 + '\nMEANS at d = 50 (s, mean ± SE over seeds; g∘h + a)')
for m in [OURS, SDK, PBOK, OK, EK, 'ours_v3', 'sim_design_composite_v3', 'pbo_v3', OA, EG]:
    v = np.mean([reg(p, 50, m) for p in PROBS], axis=0)
    pr(f'  {m:34s} pooled {f2(v)}  | ' + '  '.join(f'{p} {reg(p, 50, m).mean():.2f}' for p in PROBS))
NS = R[(R.method == OURS) & (R.d == 50)].N_S; NSD = R[(R.method == SDK) & (R.d == 50)].N_S
pr(f'N_S at d = 50: ours_v3_knownS mean {NS.mean():.1f} (range {NS.min()}-{NS.max()}); PM-PBO-SD mean {NSD.mean():.1f} (range {NSD.min()}-{NSD.max()})')

pr('\n' + '=' * 110 + '\nP1 (PRIMARY)')
P1 = paired('P1', OK, OURS); o1 = outcome(P1); pr(f'  => P1 OUTCOME {o1}  (k = {P1["k"]}/5 problems with mean D1 > 0)')
pr('\n' + '=' * 110 + '\nP2'); P2 = paired('P2', OK, SDK); o2 = outcome(P2); pr(f'  => P2 OUTCOME {o2}  (k = {P2["k"]}/5)')
pr('\n' + '=' * 110 + '\nP3'); P3 = paired('P3', PBOK, OK)
pb = np.mean([reg(p, 50, PBOK) for p in PROBS], axis=0); ou = np.mean([reg(p, 50, OURS) for p in PROBS], axis=0)
orc = np.mean([reg(p, 50, OK) for p in PROBS], axis=0)
G = (pb.mean() - orc.mean()) / (pb.mean() - ou.mean())
rng = np.random.default_rng(0); idx = rng.integers(0, 10, size=(10000, 10))
Gb = (pb[idx].mean(1) - orc[idx].mean(1)) / (pb[idx].mean(1) - ou[idx].mean(1)); Gci = np.percentile(Gb, [2.5, 97.5])
p3v = 'Supported' if Gci[0] >= 0.5 else ('Refuted' if Gci[1] < 0.5 else 'Inconclusive')
pr(f'  pbo_v3_knownS {pb.mean():.3f}, oracleA_knownS {orc.mean():.3f}, ours {ou.mean():.3f}; G = {G:.3f}, 95% CI [{Gci[0]:.3f}, {Gci[1]:.3f}] => P3 {p3v}')
for p in PROBS:
    a_, b_, c_ = reg(p, 50, PBOK).mean(), reg(p, 50, OK).mean(), reg(p, 50, OURS).mean()
    pr(f'    {p}: G_p = {(a_ - b_) / (a_ - c_):.3f}')

pr('\n' + '=' * 110 + '\nS1 (secondary, descriptive): embedG_knownS - pbo_v3_knownS at d = 50'); S1 = paired('S1', EK, PBOK)
sh = R[(R.method == EK) & (R.d == 50)].share_A; sh2 = R[(R.method == EG) & (R.d == 50)].share_A
pr(f'  share_A at the 100-comparison checkpoint, d = 50: embedG_knownS median {sh.median():.3f} (range {sh.min():.3f}-{sh.max():.3f}); '
   f'embedG median {sh2.median():.3f}; logged share_random_expect {R[(R.method == EK) & (R.d == 50)].share_rand.unique()}; threshold 2x0.2 = 0.4')
if S1['pg'] <= 0.05: s1o = 'Worse'
elif S1['pl'] <= 0.05: s1o = 'Better >= 1 s' if -S1['mean'] >= 1 else 'Better < 1 s'
else: s1o = 'No detectable difference'
pr(f'  => S1 OUTCOME {s1o}; mechanism clause {"INCLUDED" if sh.median() <= 0.4 else "dev-only"}')

pr('\n' + '=' * 110 + '\nS2 (not told S, descriptive, d = 50)')
for nm, A, B in (('oracleA - ours_v3', OA, 'ours_v3'), ('oracleA - sim_design_composite_v3', OA, 'sim_design_composite_v3'),
                 ('pbo_v3 - oracleA', 'pbo_v3', OA), ('embedG - pbo_v3', EG, 'pbo_v3')):
    paired('S2 ' + nm, A, B)

pr('\n' + '=' * 110 + '\nS3 per-seed slope of D1 on log d over the lifted cells (d = 10, 20, 50), descriptive')
SL = {}
for p in ['RE33'] + PROBS:
    ds = sorted(int(d) for d in R[(R.problem == p) & (R.method == OK)].d.unique())
    Dm = np.array([reg(p, d, OK) - reg(p, d, OURS) for d in ds]); x = np.log(ds)
    SL[p] = np.array([np.polyfit(x, Dm[:, s], 1)[0] for s in range(10)])
    pr(f'  {p} d = {ds}: D1 by d ' + ', '.join(f'{d}: {Dm[i].mean():+.2f}' for i, d in enumerate(ds)) + f'; slope {f2(SL[p])} ({np.sum(SL[p] > 0)}/10 > 0)')
spool = np.mean([SL[p] for p in PROBS], axis=0)
pr(f'  pooled over the 5 dimension-test problems: slope {f2(spool)} ({np.sum(spool > 0)}/10 > 0), two-sided exact Wilcoxon p = {wilcoxon(spool, method="exact").pvalue:.4f}')

pr('\n' + '=' * 110 + '\nS4 per-cell table (mean, SE, g∘h + a) for every v7 arm and the comparison arms')
cells = sorted({(r.problem, r.d, bool(r.lift == r.lift and r.lift)) for r in R.itertuples()})  # (problem, d) is unique per cell
assert len(cells) == 23, len(cells)
tab = []
for c in cells:
    c = (c[0], None, None, c[2], c[1])
    row = dict(cell=f'{c[0]} d={c[4]}' + ('' if c[3] else ' (native)'))
    for m in [OK, OA, EK, EG, OURS, SDK, PBOK, 'pbo_v3']:
        x = R[(R.problem == c[0]) & (R.d == c[4]) & (R.method == m)]
        if len(x) == 0: row[m] = '—'; continue
        assert sorted(x.seed) == list(range(10))
        row[m] = f'{x.regret.mean():.2f} ± {se(x.regret):.2f} = {x.gh.mean():.2f} + {x.a.mean():.2f}'
    tab.append(row)
TB = pd.DataFrame(tab); TB.to_csv(f'{OUTD}/S4_cells.csv', index=False); pr(TB.to_string(index=False))
pr('\nfit_status totals per arm (summed over runs):')
for m in [OK, OA, EK, EG]:
    tot = collections.Counter()
    for v in R[R.method == m].fs: tot.update(json.loads(v))
    nfit = sum(v for k_, v in tot.items() if k_ != 'count')
    pr(f'  {m}: {dict(tot)}  (share not "ok": {100 * (1 - tot.get("ok", 0) / max(nfit, 1)):.1f} %); fit_failures>0 runs: {(R[R.method == m].fit_failures.fillna(0) > 0).sum()}')
pr('\nshare_A (100-comparison checkpoint) median [range] per arm and d:')
for m in [OK, OA, EK, EG]:
    for d in sorted(R[R.method == m].d.unique()):
        x = R[(R.method == m) & (R.d == d)].share_A.dropna()
        if len(x): pr(f'  {m} d={d}: median {x.median():.3f} [{x.min():.3f}, {x.max():.3f}] n={len(x)}; logged chance {R[(R.method == m) & (R.d == d)].share_rand.dropna().unique()}')

pr('\n' + '=' * 110 + '\nS5 HeSBO subspace floor (descriptive)')
H = pd.read_csv(f'{ROOT}/results_v7_embed/hesbo_floor/hesbo_floor.csv')
pr('rows', len(H), 'cells', H.groupby(['problem', 'g', 'lam']).ngroups, 'd_e', sorted(H.d_e.unique()), 'seeds/cell/d_e', H.groupby(['problem', 'd_e']).seed.nunique().unique())
for _, hh in H.groupby(['problem', 'lam']).head(1).iterrows():
    c = HO[(hh.problem, hh.g, round(hh.lam, 6), 50)]
    if c['u_opt'] != hh.u_opt: pr('  u_opt MISMATCH', hh.problem)
pr('u_opt in floor csv equals frozen d = 50 u_opt in every cell:', all(HO[(r.problem, r.g, round(r.lam, 6), 50)]['u_opt'] == r.u_opt for r in H.itertuples()))
pr('floor_s = floor_gh_s + floor_a_s max |diff|:', float((H.floor_s - H.floor_gh_s - H.floor_a_s).abs().max()), '; min floor', H.floor_s.min())
K = {}
for de in sorted(H.d_e.unique()):
    kO = kS = 0; allf = []
    for p in PROBS:
        x = H[(H.problem == p) & (H.d_e == de)].sort_values('seed'); assert list(x.seed) == list(range(10))
        mo, ms = reg(p, 50, OURS).mean(), reg(p, 50, SDK).mean()
        nO, nS = int((x.floor_s > mo).sum()), int((x.floor_s > ms).sum()); kO += nO; kS += nS; allf += list(x.floor_s)
        pr(f'  d_e={de} {p}: floor median {x.floor_s.median():.2f} [{x.floor_s.min():.2f}, {x.floor_s.max():.2f}] (g∘h {x.floor_gh_s.median():.2f}, a {x.floor_a_s.median():.2f}); '
           f'> ours mean ({mo:.2f}) in {nO}/10; > PM-PBO-SD mean ({ms:.2f}) in {nS}/10')
    cells8 = sum(int((H[(H.problem == p) & (H.d_e == de)].floor_s > reg(p, 50, OURS).mean()).sum()) >= 8 for p in PROBS)
    K[de] = (kO, kS, np.median(allf), cells8)
    pr(f'  d_e={de} TOTAL: floor > ours mean in {kO}/50 cell-seeds (> PM-PBO-SD {kS}/50); median floor {np.median(allf):.2f} s; cells with >= 8/10: {cells8}/5')
kO, kS, medf, c8 = K[10]
pr(f'  => S5 (d_e = 10) branch: {"FIRST (floor exceeds ours)" if c8 >= 4 else "SECOND (not excluded)"}')

pr('\n' + '=' * 110 + '\nEXPLORATORY (not pre-registered)')
for nm, A, B in (('oracleA_knownS - oracleA (value of being told S given A)', OA, OK), ('embedG - embedG_knownS', EG, EK),
                 ('oracleA_knownS - sim_design_composite_v3 (not told S)', OK, 'sim_design_composite_v3')):
    paired('X ' + nm, A, B)
for q in PROBS:
    v = np.mean([P1['Dp'][p] for p in PROBS if p != q], axis=0)
    pr(f'  P1 leave out {q}: {f2(v)}, one-sided p(>0) {wx(v, "greater"):.4f}')
for m in [OK, OURS]:
    v = R[(R.method == m) & (R.d == 50)].regret
    pr(f'  {m} d=50 runs: max {v.max():.2f}, # > 1.5 s: {(v > 1.5).sum()}/50')
json.dump(dict(P1=o1, P2=o2, P3=p3v, S1=s1o, G=G, Gci=list(Gci)), open(f'{OUTD}/verdicts.json', 'w'), indent=1)
