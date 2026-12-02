"""Fig. 1 helper: the model's estimates after k comparisons, recomputed from the LOGGED queries of one run.

The run logs do not store the model at intermediate iterations, so the estimates are refitted here with the frozen code
(read-only import of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3, hash e450d3c649c72ddc): for each k the
engine of the logged method is constructed with the logged method config, given exactly the simulations and design
comparisons that the log lists before the (k+1)-th comparison, and its models are fitted (outcome GP; joint preference
model with build()). Difference to the original run: the preference-model hyperparameters are fitted from scratch at k
instead of warm-started from the previous round, so the estimates can differ slightly from what the run used.
No new query is made and no human answer is simulated: the winners/losers are the logged labels.

Outputs (cached in _cache/fig1_refit_<run>.npz): for each k, the estimated outcome map h_hat on a fixed Sobol design
sample, and the a-component of the preference model on the design slice used by panel (b).
"""
import json
import os
import sys

import numpy as np
import torch

SNAP = '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3'
if SNAP not in sys.path:
    sys.path.insert(0, SNAP)
from pmpbo.methods.core import MethodConfig  # noqa: E402
from pmpbo.methods.v3 import V3Engine  # noqa: E402
from pmpbo.task import TaskConfig  # noqa: E402
from pmpbo import models as M  # noqa: E402

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_cache')


def refit(run_path, ks, Xdense, Xslice):
    key = os.path.basename(run_path).replace('.json', '') + '__k' + '-'.join(map(str, ks)) + f'__n{len(Xdense)}_{len(Xslice)}'
    fn = os.path.join(CACHE, 'fig1_refit_' + key + '.npz')
    if os.path.exists(fn):
        z = np.load(fn)
        return {k: (z[f'Yhat_{k}'], z[f'Ahat_{k}']) for k in ks}
    jr = json.load(open(run_path))
    mc = MethodConfig(**jr['method'])
    kind = jr['kind']
    tc = TaskConfig(**{**jr['task'], 'a_coords': tuple(jr['task']['a_coords'])})
    out, save = {}, {}
    for k in ks:
        torch.manual_seed(0)
        eng = V3Engine(kind, tc, mc, jr['budget'], jr['seed'])
        Xs, Ys, Xw, Xl, nD = [], [], [], [], 0
        for q in jr['queries']:
            if q['type'] == 'D':
                if nD == k:
                    break
                nD += 1
                w, l = (q['x1'], q['x2']) if q['label'] == 1 else (q['x2'], q['x1'])
                Xw.append(w); Xl.append(l)
            elif q['type'] == 'S':
                Xs.append(q['x']); Ys.append(q['y'])
            else:
                raise ValueError('outcome comparisons are not handled (the Fig. 1 run has none)')
        T = lambda a: torch.tensor(a, dtype=torch.double)  # noqa: E731
        eng.Xs, eng.Ys, eng.Xw, eng.Xl = T(Xs), T(Ys), T(Xw), T(Xl)
        eng.hm = M.fit_outcome_model(eng.Xs, eng.Ys)
        eng.build()
        with torch.no_grad():
            Yh = eng.hmean(torch.as_tensor(Xdense)).numpy()
            Ah = eng.pm.mean(eng.feat(torch.as_tensor(Xslice)), 'a').numpy()
        out[k] = (Yh, Ah)
        save[f'Yhat_{k}'], save[f'Ahat_{k}'] = Yh, Ah
        print(f'[refit] k={k}: {len(Xs)} simulations, {len(Xw)} design comparisons')
    os.makedirs(CACHE, exist_ok=True)
    np.savez_compressed(fn, **save)
    return out
