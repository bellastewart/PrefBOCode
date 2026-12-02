#!/usr/bin/env python
"""Review of notes/40 claim 'ours_v3 (not told S) recovers because a_hat (full-D) acts as a design-space residual'.
Intervention on the rebuilt final model (d2_replay.rebuild, frozen classes, logged hypers): maximise
  full : U_hat = g_hat(h_hat(x)) + a_hat(x)       (what the method does)
  gh   : g_hat(h_hat(x)) only                       (a_hat removed)
and report the true regret of each maximiser and a_hat there. If 'gh' is catastrophic for ours_v3 while 'full' is fine,
a_hat is what rescues it. Same for ours_v3_knownS as a control.
Usage: python r6_ahat.py PKGDIR RUNFILE..."""
import json, sys
import torch
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, "/global/u2/i/istewart/prefBO/analysis/truss_diag")
from d2_replay import rebuild
from pmpbo import models as M
from pmpbo.methods.core import maximize_fn
torch.set_num_threads(1)
for f in sys.argv[2:]:
    d = json.load(open(f)); E, cp = rebuild(d, -1); T, s = E.task, d["noise_scale_s"]
    extra = torch.cat([E.Xs, E.Xw, E.Xl, torch.tensor(cp["x_rec"], dtype=torch.double)[None]])
    fns = {"full": E.utility_fn(), "gh": E.gh_fn()}
    out = []
    for name, fn in fns.items():
        x = maximize_fn(fn, E.D, seed=E.seed * 1000 + 999, extra=extra, raw=E.mcfg.rec_raw, restarts=E.mcfg.rec_restarts)
        with torch.no_grad():
            reg = (d["u_opt"] - float(T.U(x[None])[0])) / s
            Z = M.aug_design(E.hmean(x[None]), x[None]); ah = float(E.pm.mean(Z, "a")); gh = float(E.pm.mean(Z, "y"))
            ht = T.h(x[None])[0]
        out.append(f"{name}: regret {reg:7.1f} g^ {gh:6.2f} a^ {ah:6.2f} h {[round(v,2) for v in ht.tolist()]}")
    arm = f.split("__")[1]
    print(f.split("/")[-1].split("_bump")[0], arm, f"s{d['seed']}", f"logged {cp['regret']/s:.1f}", "|", " | ".join(out), flush=True)
