"""Offline (dev logs only): does the Laplace evidence of the rank-r embedding kernel prefer the true lift subspace on 100
logged duels, and does MAP from random starts reach it? RE37 L50, duels of pbo_v3_knownS (v5_R3_dev) seeds 0-4."""
import json, sys, glob, torch, time
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed_dev")
from pmpbo import embed as E
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(4)
cfg = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=3.12, lift_d=50)
A = Task(cfg).A
for f in sorted(glob.glob("/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/*L50*pbo_v3_knownS__b100__s[0-4].json")):
    d = json.load(open(f)); q = [x for x in d["queries"] if x["type"] == "D"]
    Xw = torch.tensor([x["x1"] if x["label"] == 1 else x["x2"] for x in q], dtype=torch.double)
    Xl = torch.tensor([x["x2"] if x["label"] == 1 else x["x1"] for x in q], dtype=torch.double)
    for r in (4, 10):
        for S in (None, [0, 1, 2]):
            k = E.EmbedKern(50, r=r, S=S, seed=d["seed"])
            res = {}
            # (a) random starts
            pm = E.EmbedPairModel(k, Xw, Xl, n_random=2, maxiter=300, start_seed=1); t = time.time(); pm.fit()
            res["random"] = (float(pm.neg_log_post(pm.theta)), E.subspace_diag(k, pm.theta, A, [0, 1, 2])["share_A"], time.time() - t)
            # (b) oracle init: first 4 directions = rows of A (rest random), then MAP
            V = k.V0.clone(); V[:4] = A / A.norm(dim=-1, keepdim=True) * 7.0
            th0 = k.default_theta(V)
            pm2 = E.EmbedPairModel(k, Xw, Xl, theta=th0, n_random=0, maxiter=300); pm2.theta = th0
            # fit from th0 only (extra_starts=0)
            pm2.fit(extra_starts=0)
            res["oracle_init"] = (float(pm2.neg_log_post(pm2.theta)), E.subspace_diag(k, pm2.theta, A, [0, 1, 2])["share_A"])
            res["oracle_init_nofit"] = float(pm2.neg_log_post(th0))
            print(d["seed"], "r", r, "S", S is not None, {k_: tuple(round(v, 3) for v in x) if isinstance(x, tuple) else round(x, 2) for k_, x in res.items()}, flush=True)
