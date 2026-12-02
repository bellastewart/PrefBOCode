#!/usr/bin/env python
"""Review of notes/40: is the outcome-GP overshoot a bug or ordinary GP algebra?
For the final checkpoint of a run: recompute the posterior mean at x_rec and at the cube centre BY HAND
(mu + k*^T (K + s2 I)^{-1} (y - mu), standardised units, then un-standardised) and compare with BoTorch; decompose the
prediction into contributions of training points with y < 0 ('cliff sims') and y >= 0, and by sign of the weight.
Also refit after dropping the cliff sims, and with a constant mean fixed at the plateau, to see what drives the overshoot.
Usage: python r4_overshoot.py PKGDIR RUNFILE"""
import json, sys
import torch
sys.path.insert(0, sys.argv[1])
from pmpbo import models as M
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
d = json.load(open(sys.argv[2])); cp = d["checkpoints"][-1]
T = Task(TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])}))
tt = lambda v: torch.tensor(v, dtype=torch.double)
Sq = [q for q in d["queries"] if q["type"] == "S"][: cp["N_S"]]
Xs, Ys = tt([q["x"] for q in Sq]), tt([q["y"] for q in Sq])
hm = M.fit_outcome_model(Xs, Ys)
pts = {"x_rec": tt(cp["x_rec"]), "centre": torch.full((Xs.shape[1],), 0.5, dtype=torch.double)}
mu_s, sd_s = hm.outcome_transform.means.reshape(-1), hm.outcome_transform.stdvs.reshape(-1)
print(f"# {sys.argv[2].split('/')[-1]}  N_S={len(Xs)}")
with torch.no_grad():
    for name, x in pts.items():
        ht = T.h(x[None])[0]
        bt = hm.posterior(x[None, None]).mean.reshape(-1)
        for j in (1, 2):
            ls = hm.covar_module.lengthscale[j].reshape(-1)
            c = float(hm.mean_module.constant.reshape(-1)[j])
            noise = float(hm.likelihood.noise.reshape(-1)[j]) if hm.likelihood.noise.numel() > 1 else float(hm.likelihood.noise)
            ys = (Ys[:, j] - mu_s[j]) / sd_s[j]
            def k(A, B):
                return torch.exp(-0.5 * torch.cdist(A / ls, B / ls).pow(2))
            K = k(Xs, Xs) + noise * torch.eye(len(Xs), dtype=torch.double)
            a = torch.linalg.solve(K, ys - c)
            kx = k(x[None], Xs)[0]
            contrib = kx * a  # standardised
            pred = (c + contrib.sum()) * sd_s[j] + mu_s[j]
            cl = Ys[:, j] < 0
            orig = lambda v: float(v * sd_s[j])
            print(f" {name:7s} out{j}: true {float(ht[j]):7.2f} | botorch {float(bt[j]):6.2f} | by hand {float(pred):6.2f} | prior mean {float(c*sd_s[j]+mu_s[j]):6.2f}"
                  f" | contrib (orig units) from cliff sims(y<0, n={int(cl.sum())}) {orig(contrib[cl].sum()):+7.2f}  from y>=0 sims {orig(contrib[~cl].sum()):+7.2f}"
                  f" | from cliff sims with NEGATIVE-direction weight (a>0? see) pos {orig(contrib[cl & (contrib>0)].sum()):+7.2f} neg {orig(contrib[cl & (contrib<0)].sum()):+7.2f}"
                  f" | max k(x, Xs) {float(kx.max()):.3f}")
    # refit without cliff sims
    keep = (Ys[:, 1:] >= 0).all(-1)
    hm2 = M.fit_outcome_model(Xs[keep], Ys[keep])
    for name, x in pts.items():
        print(f" refit WITHOUT cliff sims (n={int(keep.sum())}): {name} h_hat {hm2.posterior(x[None, None]).mean.reshape(-1).numpy().round(2)} sd {hm2.posterior(x[None, None]).variance.reshape(-1).sqrt().numpy().round(2)}  true {T.h(x[None])[0].numpy().round(2)}")
