#!/usr/bin/env python
"""Review of notes/40, claim 'decisive counterfactual': is 'same duel model + TRUE h -> low regret' discriminating?
Null utilities evaluated on the TRUE h (no preference information at all), maximised with the engine's maximize_fn and the
same seed / extra start points as d2_replay.py:
  sum  : mean_j y_j          (equal-weight linear, a ignored)
  min  : min_j y_j           (egalitarian, a ignored)
  w0   : y_0 only            (weight only -> should be catastrophic; sanity)
  rnd  : Chebyshev with random Dirichlet weights (one draw per seed), a ignored
Usage: python r3_null_cf.py PKGDIR RUNFILE..."""
import json, sys
import torch
sys.path.insert(0, sys.argv[1])
from pmpbo.methods.core import maximize_fn
from pmpbo.task import Task, TaskConfig
from pmpbo.hidden import g_chebyshev
torch.set_num_threads(1)
T = {}
for f in sys.argv[2:]:
    d = json.load(open(f)); k = d["task_key"]
    if k not in T: T[k] = Task(TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])}))
    t, s = T[k], d["noise_scale_s"]; cp = d["checkpoints"][-1]
    tt = lambda v: torch.tensor(v, dtype=torch.double)
    Xs = tt([q["x"] for q in d["queries"] if q["type"] == "S"][: cp["N_S"]])
    Dq = [q for q in d["queries"] if q["type"] == "D"]
    ex = [Xs] + ([tt([q["x1"] for q in Dq]), tt([q["x2"] for q in Dq])] if Dq else []) + [tt(cp["x_rec"])[None]]
    ex = torch.cat(ex)
    w = torch.distributions.Dirichlet(torch.ones(3, dtype=torch.double)).sample() if False else None
    gg = torch.Generator().manual_seed(int(d["seed"]))
    w = torch.rand(3, generator=gg, dtype=torch.double); w = w / w.sum()
    fns = {"sum": lambda X: t.h(X).mean(-1), "min": lambda X: t.h(X).min(-1).values, "w0": lambda X: t.h(X)[..., 0],
           "rnd": lambda X: g_chebyshev(t.h(X), weights=w)}
    out = []
    for name, fn in fns.items():
        x = maximize_fn(fn, t.D, seed=d["seed"] * 1000 + 999, extra=ex, raw=d["method"]["rec_raw"], restarts=d["method"]["rec_restarts"])
        with torch.no_grad():
            reg = (d["u_opt"] - float(t.U(x[None])[0])) / s; hx = t.h(x[None])[0]
        out.append(f"{name} {reg:7.1f} (h {[round(v,2) for v in hx.tolist()]})")
    print(f.split("/")[-1].split("_bump")[0], d["kind"] if "kind" in d else "", f"s{d['seed']}", "logged", round(cp["regret"] / s, 1), "|", " | ".join(out), flush=True)
