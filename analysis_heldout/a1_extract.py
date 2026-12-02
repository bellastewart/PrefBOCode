"""a1: completeness + rescoring of every held-out / breadth log (independent analyst, notes/30).
Reads K1-K5 task files and the three run directories (+ suite_breadth v2 arms on the native bump breadth tasks and the
RE37 native cell of v5_R3_dev for the no-regression set). One row per (log, checkpoint) -> runs.csv.
Every checkpoint is RESCORED from x_rec with the frozen task code (v5_R3, read-only) against the per-cell u_opt / x_opt of
the K1 (v5_R3) logs; logged regret is kept to report differences. Checks: one log per task line, code hash per family,
seeds 0-9, u_opt agreement (K5 vs K1), negative regrets."""
import json, glob, os, sys, csv, collections, hashlib
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
R = '/pscratch/sd/i/istewart/prefbo_runs'; TK = '/global/u2/i/istewart/prefBO/results_v5/tasks'
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout'
FILES = {'K1': 'K1_heldout_core.tasks', 'K2': 'K2_heldout_bope.tasks', 'K3': 'K3_breadth_noregression.tasks',
         'K4': 'K4_optional_sparse.tasks', 'K5': 'K5_residual_CODE_baselines.tasks'}
def parse(line):
    a = line.split(); g = lambda k: a[a.index(k) + 1] if k in a else None
    return dict(problem=g('--problem'), g=g('--g'), lam=float(g('--lam')), lift_d=int(g('--lift-d')) if g('--lift-d') else None,
                method=g('--method'), seed=int(g('--seed')), budget=int(g('--budget')), out=g('--out'),
                a_coords=tuple(int(x) for x in a[a.index('--a-coords') + 1:a.index('--a-coords') + 4]))
def lkey(problem, g, lam, lift_d, method, seed): return (problem, g, round(float(lam), 6), lift_d, method, int(seed))
expected = {}; dup = []
for K, fn in FILES.items():
    for l in open(f'{TK}/{fn}'):
        if not l.strip(): continue
        p = parse(l); k = lkey(p['problem'], p['g'], p['lam'], p['lift_d'], p['method'], p['seed'])
        if k in expected: dup.append(k)
        expected[k] = (K, p)
print('task lines', len(expected), 'duplicates', len(dup))
T = {}
def task(cfg):
    k = json.dumps(cfg, sort_keys=True)
    if k not in T: T[k] = Task(TaskConfig(**cfg))
    return T[k]
def tcfg(j):
    c = dict(j['task']); c['a_coords'] = tuple(c['a_coords']); return c
rows = []; found = collections.Counter(); meta = []; problems = []
def load(f, src):
    j = json.load(open(f)); t = j['task']; m = j['method']['name']
    k = lkey(t['problem'], t['g'], t['lam'], t.get('lift_d'), m, j['seed'])
    return j, k
# 1) logs of the v5 directories
uopt_K1 = {}; xopt_K1 = {}
logs = []
for d in ('v5_heldout_knownS', 'v5_heldout_knownS_baselines', 'v5_breadth_knownS'):
    for f in sorted(glob.glob(f'{R}/{d}/*.json')):
        j, k = load(f, d); logs.append((d, f, j, k))
        if k not in expected: problems.append(('stray log', f))
        found[k] += 1
        if d == 'v5_heldout_knownS':
            ck = (k[0], k[1], k[2], k[3]); uopt_K1.setdefault(ck, set()).add(j['u_opt']); xopt_K1.setdefault(ck, j['x_opt'])
missing = [k for k in expected if found[k] == 0]; multi = [k for k, v in found.items() if v > 1]
print('logs', len(logs), 'missing', len(missing), 'multiple', len(multi), 'stray', len(problems))
for k in missing[:20]: print('  MISSING', k, expected[k][0])
for k in multi[:20]: print('  MULTI', k)
# 2) extra reference logs: suite_breadth (v2 arms, native bump breadth tasks, seeds 0-9) and RE37 native dev cell (v5_R3_dev)
k3_cells = {(p['problem'], p['g'], round(p['lam'], 6)) for K, p in expected.values() if K == 'K3'}
k1_native = {(p['problem'], p['g'], round(p['lam'], 6)) for K, p in expected.values() if K == 'K1' and p['lift_d'] is None}
extra = []
for f in sorted(glob.glob(f'{R}/suite_breadth/*__ours_v2_beta1__b100__s*.json') + glob.glob(f'{R}/suite_breadth/*__pbo_v2_beta1__b100__s*.json')
                + glob.glob(f'{R}/suite_breadth/*__sim_design_composite_v2_beta1__b100__s*.json') + glob.glob(f'{R}/suite_breadth/*__bope__b100__s*.json')):
    j, k = load(f, 'suite_breadth')
    if (k[0], k[1], k[2]) in (k3_cells | k1_native) and k[3] is None and k[5] < 10: extra.append(('suite_breadth', f, j, k))
for f in sorted(glob.glob(f'{R}/v5_R3_dev/*.json')):
    j, k = load(f, 'v5_R3_dev')
    if j['task'].get('lift_d') is None: extra.append(('v5_R3_dev', f, j, k))
print('extra reference logs', len(extra))
# 3) rescoring
neg = []
for d, f, j, k in logs + extra:
    t = task(tcfg(j)); s = j['noise_scale_s']; ck = (k[0], k[1], k[2], k[3])
    if d == 'v5_heldout_knownS_baselines' or d == 'v5_breadth_knownS' or d in ('suite_breadth', 'v5_R3_dev'):
        pass
    # reference optimum: K1 logs' u_opt / x_opt for held-out cells, otherwise the log's own
    if ck in uopt_K1:
        assert len(uopt_K1[ck]) == 1, ck
        u_ref = next(iter(uopt_K1[ck])); x_ref = xopt_K1[ck]
    else:
        u_ref = j['u_opt']; x_ref = j['x_opt']
    xo = torch.tensor(x_ref).double()[None]
    with torch.no_grad():
        gho = float(t.g(t.h(xo))); ao = float(t.a(xo)); Uo = float(t.U(xo))
    fs = j.get('fit_status', {}) or {}
    lim = sum(v for kk, v in fs.items() if kk.startswith('not_converged')); ok = fs.get('ok', 0)
    sched = j.get('schedule', '') or ''
    first_D = sched.find('D'); stage2_O = sched[first_D:].count('O') if first_D >= 0 else 0
    meta.append(dict(dir=d, file=os.path.basename(f), problem=k[0], g=k[1], lam=k[2], lift_d=k[3] or '', method=k[4], seed=k[5],
                     code=j.get('code_version'), u_opt_log=j['u_opt'], u_ref=u_ref, du_opt_s=(j['u_opt'] - u_ref) / s,
                     U_xopt_minus_uref_s=(Uo - u_ref) / s, s=s, D=t.D, N_S=j['counts']['N_S'], N_O=j['counts']['N_O'], N_D=j['counts']['N_D'],
                     stage2_O=stage2_O, fit_failures=j.get('fit_failures'), fits_limit=lim, fits_ok=ok, wall=j.get('timing', {}).get('total'),
                     budget=j['budget'], n_ckpt=len(j['checkpoints'])))
    for c in j['checkpoints']:
        x = torch.tensor(c['x_rec']).double()[None]
        with torch.no_grad():
            gh = float(t.g(t.h(x))); a = float(t.a(x)); U = gh + a
        reg = (u_ref - U) / s
        rows.append(dict(dir=d, problem=k[0], g=k[1], lam=k[2], lift_d=k[3] or '', D=t.D, method=k[4], seed=k[5], n=c['n_human'],
                         regret=reg, gh=(gho - gh) / s, a=(ao - a) / s, regret_logged=c['regret'] / s,
                         N_S=c.get('N_S'), N_O=c.get('N_O'), N_D=c.get('N_D')))
        if reg < -1e-6: neg.append((d, k, c['n_human'], reg, c['regret'] / s))
print('rows', len(rows), 'negative rescored regrets (< -1e-6 s):', len(neg))
for x in neg[:40]: print('  NEG', x)
with open(f'{OUT}/runs.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(f'{OUT}/logs_meta.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(meta[0])); w.writeheader(); w.writerows(meta)
json.dump(dict(task_lines=len(expected), duplicates=len(dup), logs=len(logs), missing=[list(map(str, k)) for k in missing],
               multiple=[list(map(str, k)) for k in multi], stray=problems, negatives=[list(map(str, x)) for x in neg]),
          open(f'{OUT}/a1_completeness.json', 'w'), indent=1)
