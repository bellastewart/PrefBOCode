#!/usr/bin/env python
"""Truss failure diagnosis, step 2: rebuild a v3 run's model at a checkpoint from its log and dissect the recommendation.

Reconstruction (no method code is changed; the frozen classes are only instantiated and their state is set from the log):
  * outcome GP ĥ: ``models.fit_outcome_model`` on the simulations logged up to the checkpoint (the engine refits it from
    scratch after every simulation, so this is the same deterministic fit; checked against the logged lengthscales);
  * duel model: ``laplace.PairModel`` with the engine's own kernel (``V2Engine._kern``) and the hyperparameters logged at the
    checkpoint (``hyper.pref``), duels = logged outcome duels (predicted profiles y1/y2 + label) and design duels (x1/x2 +
    label) asked before the checkpoint;
  * the recommendation is then re-derived with the engine's own ``maximize_fn`` call (same seed) as a check.

Reported per run: true h vs ĥ at x_rec (and posterior sd), ĝ at ĥ(x_rec) vs ĝ at the TRUE h(x_rec), the same at x* and
at the matched PBO arm's recommendation, the â part, and the regret split.

Usage: python d2_replay.py PKGDIR RUNFILE [checkpoint index, default -1] ...
"""
import json
import sys

import numpy as np
import torch

sys.path.insert(0, sys.argv[1])
from pmpbo import laplace as LP  # noqa: E402
from pmpbo import models as M  # noqa: E402
from pmpbo.methods.core import MethodConfig, maximize_fn  # noqa: E402
from pmpbo.methods.v3 import V3Engine  # noqa: E402
from pmpbo.task import TaskConfig  # noqa: E402

torch.set_num_threads(1)


def rebuild(d, ci=-1):
    tc = TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])})
    mc = MethodConfig(**d["method"])
    E = V3Engine(d["kind"] if d["kind"] != "ours_v3" else "ours_v3", tc, mc, d["budget"], d["seed"])
    cp = d["checkpoints"][ci]
    nS, nH = cp["N_S"], cp["n_human"]
    Sq = [q for q in d["queries"] if q["type"] == "S"][:nS]
    Hq = [q for q in d["queries"] if q["type"] in "OD"][:nH]
    t = lambda v: torch.tensor(v, dtype=torch.double)  # noqa: E731
    E.Xs, E.Ys = t([q["x"] for q in Sq]), t([q["y"] for q in Sq])
    E.hm = M.fit_outcome_model(E.Xs, E.Ys)
    O = [q for q in Hq if q["type"] == "O"]
    Dq = [q for q in Hq if q["type"] == "D"]
    m, D = E.m, E.D
    if O:
        E.Yw = t([q["y1"] if q["label"] == 1 else q["y2"] for q in O])
        E.Yl = t([q["y2"] if q["label"] == 1 else q["y1"] for q in O])
    if Dq:
        E.Xw = t([q["x1"] if q["label"] == 1 else q["x2"] for q in Dq])
        E.Xl = t([q["x2"] if q["label"] == 1 else q["x1"] for q in Dq])
    hp = cp["hyper"]["pref"]
    kern = E._kern()
    if kern.kind == "joint":
        th = [hp["outputscale"], hp["rho"], *hp["ls_y"], *hp["ls_a"]]
    else:
        th = [hp["outputscale"], *hp["lengthscale"]]
    theta = torch.tensor(th, dtype=torch.double).log()
    E.build(refit=False)
    E.pm = LP.PairModel(kern, E.pm.Zw, E.pm.Zl, theta=theta)
    return E, cp


def main():
    pkg, f = sys.argv[1], sys.argv[2]
    ci = int(sys.argv[3]) if len(sys.argv) > 3 else -1
    d = json.load(open(f))
    E, cp = rebuild(d, ci)
    T, s = E.task, d["noise_scale_s"]
    x_rec, x_opt = torch.tensor(cp["x_rec"], dtype=torch.double), torch.tensor(d["x_opt"], dtype=torch.double)
    print(f"# {f.split('/')[-1]}  checkpoint n_human={cp['n_human']}  N_S={cp['N_S']} N_O={cp['N_O']} N_D={cp['N_D']}  logged regret {cp['regret']/s:.1f} s")
    lsl = torch.tensor(cp["hyper"]["h_lengthscale"])
    lsr = E.hm.covar_module.lengthscale.detach().reshape(-1, E.D)
    print(f"  outcome-GP refit check: max |log ls_refit - log ls_logged| = {float((lsr.log() - lsl.log()).abs().max()):.3g}")
    # re-derive the recommendation with the engine's own call
    fn = E.utility_fn()
    extra = [E.Xs, E.Xw, E.Xl]
    xr2 = maximize_fn(fn, E.D, seed=E.seed * 1000 + 999, extra=torch.cat(extra + [x_rec[None]]), raw=E.mcfg.rec_raw, restarts=E.mcfg.rec_restarts)
    # counterfactual: the same final duel model, but the TRUE h in place of the outcome GP (is g^ + a^ good enough?)
    fn_true = lambda X: E.pm.mean(M.aug_design(T.h(X), X)) if E.pm.kern.kind == "joint" else fn(X)  # noqa: E731
    xr_true = maximize_fn(fn_true, E.D, seed=E.seed * 1000 + 999, extra=torch.cat(extra + [x_rec[None]]), raw=E.mcfg.rec_raw, restarts=E.mcfg.rec_restarts)
    pts = {"x_rec": x_rec, "argmax with true h": xr_true, "x_opt": x_opt, "x_rec(re-opt)": xr2, "centre": torch.full((E.D,), 0.5, dtype=torch.double)}
    # matched pbo_v3_knownS / sdc recommendation of the same seed, if available
    for other in ("pbo_v3_knownS", "sim_design_composite_v3_knownS", "ours_v3", "ours_v3_knownS"):
        arm = f.split("/")[-1].split("__")[1]
        if other == arm:
            continue
        g = f.replace(f"__{arm}__", f"__{other}__")
        try:
            od = json.load(open(g))
            pts[f"rec[{other}]"] = torch.tensor(od["checkpoints"][ci]["x_rec"], dtype=torch.double)
        except Exception:
            pass
    print(f"  {'point':28s} {'nLB':>4s} {'U-regret(s)':>11s} | {'true h':>26s} | {'h_hat':>26s} {'sd(h_hat)':>24s} | {'g^(h_hat)':>9s} {'g^(h_true)':>10s} {'a^':>7s} {'U^':>8s} | true g(h)/s")
    with torch.no_grad():
        for name, x in pts.items():
            X = x[None]
            ht = T.h(X)[0]
            post = E.hm.posterior(X.unsqueeze(1))
            hh, hs = post.mean.reshape(-1), post.variance.reshape(-1).sqrt()
            gh_hat = float(E.pm.mean(M.aug_outcome(hh[None], E.D), "y"))
            gh_true = float(E.pm.mean(M.aug_outcome(ht[None], E.D), "y"))
            Z = M.aug_design(hh[None], X)
            u = float(E.pm.mean(Z))
            a_hat = float(E.pm.mean(Z, "a")) if E.pm.kern.kind == "joint" else float("nan")
            reg = (d["u_opt"] - float(T.U(X)[0])) / s
            fmt = lambda v: "[" + ",".join(f"{z:8.2f}" for z in v.tolist()) + "]"  # noqa: E731
            print(f"  {name:28s} {int((x < 1e-6).sum()):4d} {reg:11.1f} | {fmt(ht)} | {fmt(hh)} {fmt(hs)} | {gh_hat:9.2f} {gh_true:10.2f} {a_hat:7.2f} {u:8.2f} | {float(T.g(ht[None])[0])/s:8.1f}")
    # what the g-model believes about the outcome region: range of y in its duel data, and its maximum over a big box
    Y = torch.cat([E.Yw, E.Yl]) if len(E.Yw) else torch.empty(0, E.m, dtype=torch.double)
    Yd = E.hmean(torch.cat([E.Xw, E.Xl])) if len(E.Xw) else torch.empty(0, E.m, dtype=torch.double)
    with torch.no_grad():
        allY = torch.cat([Y, Yd])
        if len(allY):
            print(f"  y in duel features: min {allY.min(0).values.numpy().round(2)} max {allY.max(0).values.numpy().round(2)}; ls_y {np.round(np.exp(E.pm.theta[2:2+E.m].numpy()),3)} s2 {float(E.pm.theta[0].exp()):.2f} rho {float(E.pm.theta[1].exp()):.3f}")
        Ys = E.Ys
        print(f"  y of simulations: min {Ys.min(0).values.numpy().round(2)} max {Ys.max(0).values.numpy().round(2)}; outcome-GP ls (min/median per output): "
              + "; ".join(f"{float(r.min()):.2f}/{float(r.median()):.2f}" for r in lsr))


if __name__ == "__main__":
    main()
