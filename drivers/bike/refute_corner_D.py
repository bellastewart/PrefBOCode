"""Part D: refutation attempt of the screening's corner number (reported only; decides nothing). Independent corner search with a
different seed, the rounded optimum, and re-evaluation of the found vertex one at a time (batch size 1)."""
import os, sys, json
W = "/pscratch/sd/i/istewart/prefbo_runs/workcopies/v11_bike"; os.chdir(W); sys.path.insert(0, W)
import warnings; warnings.filterwarnings("ignore")
import torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import get_optimum
from pmpbo.problems import get_problem
t = Task(TaskConfig(problem="BIKE", g="chebyshev", a="held_back", a_coords=(0, 1, 2), lam=2.25))
s, uo = t.s, get_optimum(t)["u_opt"]; xo = torch.tensor(get_optimum(t)["x_opt_native"], dtype=torch.double)
P = get_problem("BIKE")
res = {}
with torch.no_grad():
    xr = xo.round().unsqueeze(0)
    res["rounded_opt_regret_s"] = (uo - float(t.U(xr))) / s
    for seed in (1, 2, 3, 4):
        g = torch.Generator().manual_seed(seed)
        V = (torch.rand(2**15, 48, generator=g) < 0.5).double(); U = t.U(V)
        best = V[U.topk(8).indices].clone(); bu = t.U(best)
        for _ in range(60):
            imp = False
            for j in range(48):
                Wc = best.clone(); Wc[:, j] = 1 - Wc[:, j]; wu = t.U(Wc); b = wu > bu
                if bool(b.any()): best[b], bu[b], imp = Wc[b], wu[b], True
            if not imp: break
        k = int(bu.argmax()); v = best[k:k + 1]
        Y = P.module_outputs(v)[0]
        res[f"seed{seed}"] = dict(best_corner_regret_s=(uo - float(bu.max())) / s, re_eval_batch1_s=(uo - float(t.U(v))) / s,
                                  regret_gh_s=(float(t.g(t.h(xo[None]))) - float(t.g(t.h(v)))) / s, regret_a_s=(float(t.a(xo[None])) - float(t.a(v))) / s,
                                  geom_pass=bool((Y[8:] <= 0).all()), SF=[float(1 - Y[4]), float(1 - Y[5])],
                                  hamming_to_rounded_opt=int((v[0] != xo.round()).sum()))
print(json.dumps(res, indent=1))
json.dump(res, open("/pscratch/sd/i/istewart/prefbo_runs/drivers/bike/refute_corner_D.json", "w"), indent=1)
