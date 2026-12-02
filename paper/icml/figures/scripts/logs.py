"""Read per-run JSON logs directly (no project summariser) into one tidy table, with an incremental cache.

One row per (run, checkpoint). Regrets are converted to noise scales (divide by the run's logged noise_scale_s).
The cache is keyed by file name + size + mtime, so rerunning a figure script after new logs land picks them up.
"""
from __future__ import annotations

import json
import os
import pickle

import numpy as np
import pandas as pd

RUNS = '/pscratch/sd/i/istewart/prefbo_runs'
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(HERE, '_cache')
OPT_CHECK = '/global/u2/i/istewart/prefBO/analysis_heldout/optimum_check.csv'


def _parse(path: str) -> list[dict]:
    with open(path) as f:
        j = json.load(f)
    t = j['task']
    s = float(j['noise_scale_s'])
    base = dict(file=os.path.basename(path), problem=t['problem'], g=t['g'], lam=float(t['lam']),
                lift_d=(t.get('lift_d') or 0), method=j['cli']['method'], seed=int(j['seed']), task_key=j['task_key'],
                s=s, d=len(j['x_opt']), code=j.get('code_version'))
    rows = []
    for c in j['checkpoints']:
        rows.append(dict(base, n=int(c['n_human']), regret=c['regret'] / s,
                         gh=c['regret_gh'] / s if c.get('regret_gh') is not None else np.nan,
                         a=c['regret_a'] / s if c.get('regret_a') is not None else np.nan,
                         N_S=c.get('N_S'), N_O=c.get('N_O'), N_D=c.get('N_D')))
    fin = j['final']
    rows.append(dict(base, n=-1, regret=fin['regret'] / s,
                     gh=fin['regret_gh'] / s if fin.get('regret_gh') is not None else np.nan,
                     a=fin['regret_a'] / s if fin.get('regret_a') is not None else np.nan,
                     N_S=j['counts']['N_S'], N_O=j['counts']['N_O'], N_D=j['counts']['N_D']))
    return rows


def load(subdir: str, methods: list[str] | None = None, verbose: bool = True) -> pd.DataFrame:
    """All finished logs of RUNS/subdir (optionally only some methods). n = -1 is the `final` record."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    cpath = os.path.join(CACHE_DIR, subdir + '.pkl')
    cache = pickle.load(open(cpath, 'rb')) if os.path.exists(cpath) else {}
    d = os.path.join(RUNS, subdir)
    names = sorted(x for x in os.listdir(d) if x.endswith('.json'))
    if methods is not None:
        names = [x for x in names if x.split('__')[-3] in methods]
    rows, new, bad = [], 0, []
    for nm in names:
        st = os.stat(os.path.join(d, nm))
        key = (nm, st.st_size, st.st_mtime)
        if key not in cache:
            try:
                cache[key] = _parse(os.path.join(d, nm))
                new += 1
            except Exception as e:  # file still being written
                bad.append((nm, repr(e)[:80]))
                continue
        rows.extend(cache[key])
    if new:
        pickle.dump(cache, open(cpath, 'wb'))
    if verbose:
        print(f'[logs] {subdir}: {len(names)} files, {new} newly parsed, {len(bad)} unreadable')
    df = pd.DataFrame(rows)
    df['dir'] = subdir
    return df


def rescore_native_optima(df: pd.DataFrame) -> pd.DataFrame:
    """Apply analysis_heldout's rescoring of cached optima (a3): where the polished optimum beats the cached u_opt
    (only RE35 native, chebyshev lam 1.09, by 0.0943 s), every regret of that cell rises by the same amount.
    This reproduces analysis_heldout/runs_rescored.csv and extends it to arms that file does not contain (K6, K7)."""
    oc = pd.read_csv(OPT_CHECK)
    oc = oc[oc.improvement_s > 1e-9]
    df = df.copy()
    df['rescored_shift'] = 0.0
    for _, r in oc.iterrows():
        ld = 0 if pd.isna(r.lift_d) or r.lift_d == '' else int(r.lift_d)
        m = (df.problem == r.problem) & (df.g == r.g) & np.isclose(df.lam, r.lam) & (df.lift_d == ld)
        df.loc[m, 'regret'] += r.improvement_s
        df.loc[m, 'gh'] += r.improvement_s
        df.loc[m, 'rescored_shift'] = r.improvement_s
    return df


def mean_2se(x) -> tuple[float, float, int]:
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    n = len(x)
    return float(x.mean()), float(2 * x.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan, n


def cell_refs(subdir: str) -> pd.DataFrame:
    """Per-cell reference levels from one log per cell (seed 0 of the first method found): BOPE floor (regret of
    argmax g∘h, i.e. ignoring a) and best cube corner, both in noise scales; plus d and m. Not shifted by rescoring."""
    d = os.path.join(RUNS, subdir)
    seen, rows = set(), []
    for nm in sorted(os.listdir(d)):
        if not nm.endswith('__s0.json'):
            continue
        cell = nm.split('__')[0]
        if cell in seen:
            continue
        seen.add(cell)
        j = json.load(open(os.path.join(d, nm)))
        t, s = j['task'], float(j['noise_scale_s'])
        rows.append(dict(cell=cell, problem=t['problem'], g=t['g'], lam=float(t['lam']), lift_d=t.get('lift_d') or 0,
                         task_key=j['task_key'], d=len(j['x_opt']), m=len(j['outcome_ranges']['lo']),
                         bope_floor=j['refs']['bope_floor'] / s, best_corner=j['refs']['best_corner_regret'] / s))
    return pd.DataFrame(rows)
