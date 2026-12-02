#!/usr/bin/env python
"""Review of notes/40: inspect the fitted outcome GP (constant mean, scales, noise) and its error over the bulk of the cube.
Usage: python r1_gpfit.py PKGDIR RUNFILE"""
import json, sys
import torch
sys.path.insert(0, sys.argv[1])
from pmpbo import models as M
from pmpbo.task import Task, TaskConfig

torch.set_num_threads(1)
d = json.load(open(sys.argv[2])); cp = d["checkpoints"][-1]
T = Task(TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])}))
Sq = [q for q in d["queries"] if q["type"] == "S"][: cp["N_S"]]
Xs = torch.tensor([q["x"] for q in Sq], dtype=torch.double); Ys = torch.tensor([q["y"] for q in Sq], dtype=torch.double)
print("N_S", len(Xs), "Y mean", Ys.mean(0).numpy().round(2), "Y std", Ys.std(0).numpy().round(2), "Y max", Ys.max(0).values.numpy().round(2))
print("logged Ys == true h(Xs)? max abs diff", float((T.h(Xs) - Ys).abs().max()))
hm = M.fit_outcome_model(Xs, Ys)
for i, sub in enumerate(hm.models if hasattr(hm, "models") else [hm]):
    pass
print(hm)
sd = dict(hm.named_parameters())
for k, v in hm.named_parameters():
    pass
with torch.no_grad():
    print("constant mean (std units):", hm.mean_module.constant.detach().numpy().round(3) if hasattr(hm.mean_module, "constant") else hm.mean_module)
    print("outputscale:", hm.covar_module.outputscale.detach().numpy().round(3) if hasattr(hm.covar_module, "outputscale") else "n/a (no ScaleKernel)")
    print("noise:", hm.likelihood.noise.detach().numpy().round(5))
    print("standardize means/stdvs:", hm.outcome_transform.means.numpy().round(3), hm.outcome_transform.stdvs.numpy().round(3))
    ls = hm.covar_module.lengthscale.detach().reshape(-1, Xs.shape[1])
    for j in range(3):
        print(f" out{j} ls sorted (first 8):", ls[j].sort().values[:8].numpy().round(2), " median", float(ls[j].median()))
    # prediction far from data: reverts to mean
    prior_mean_orig = hm.outcome_transform.means + hm.outcome_transform.stdvs * hm.mean_module.constant.detach().reshape(-1)
    print("prior mean in original units (what GP reverts to far from data):", prior_mean_orig.numpy().round(2))
    g = torch.Generator().manual_seed(0)
    Xu = torch.rand(2000, Xs.shape[1], generator=g, dtype=torch.double)
    p = hm.posterior(Xu.unsqueeze(1)); mu = p.mean.reshape(-1, 3); sdv = p.variance.reshape(-1, 3).sqrt(); ht = T.h(Xu)
    print("uniform-cube: true h mean", ht.mean(0).numpy().round(2), " frac true y>0.9", (ht > 0.9).double().mean(0).numpy().round(3))
    print("uniform-cube: h_hat mean", mu.mean(0).numpy().round(2), " sd mean", sdv.mean(0).numpy().round(2))
    print("uniform-cube: frac h_hat>1.1", (mu > 1.1).double().mean(0).numpy().round(3), " RMSE", (mu - ht).pow(2).mean(0).sqrt().numpy().round(2))
    print("uniform-cube: |z| median", ((mu - ht) / sdv).abs().median(0).values.numpy().round(2))
    # distance of uniform points to nearest training point vs centre
    dmin = torch.cdist(Xu, Xs).min(1).values
    print("dist to nearest sim: uniform median", float(dmin.median()), "; training pairwise median", float(torch.pdist(Xs).median()))
    # Is posterior at training points within range? (interpolation check)
    pt = hm.posterior(Xs.unsqueeze(1)).mean.reshape(-1, 3)
    print("train fit max abs err", (pt - Ys).abs().max(0).values.numpy().round(3))
