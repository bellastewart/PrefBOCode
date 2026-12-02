"""Crash handling: can 'keep the previous model' freeze a method silently? (pilot engine: bope / pbo_eubo use models.fit_pairwise)"""
import os, sys, warnings
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy")); warnings.filterwarnings("ignore")
import torch; torch.set_num_threads(1)
from pmpbo import models as M, laplace as LP
torch.manual_seed(0)
X = torch.rand(6, 4, dtype=torch.double); comps = torch.tensor([[0, 1], [2, 3], [4, 5]])
prev = M.fit_pairwise(X, comps)
x = torch.rand(4, dtype=torch.double)
Xb = torch.cat([X, x[None], (x + 2e-5)[None]]); cb = torch.cat([comps, torch.tensor([[6, 7]])])   # one unusable pair enters the data
M.FIT_FAILURES.clear(); M.FIT_FAILURES["count"] = 0
model = prev
for t in range(10):   # ten further, perfectly good comparisons arrive
    new = torch.rand(2, 4, dtype=torch.double); Xb = torch.cat([Xb, new]); cb = torch.cat([cb, torch.tensor([[len(Xb) - 2, len(Xb) - 1]])])
    model = M.fit_pairwise(Xb, cb, prev=model)
print("pilot engine: after 1 bad pair + 10 good pairs the model in use is still the 3-comparison model:", model is prev, "| datapoints in model:", len(model.datapoints), "of", len(Xb))
print("   FIT_FAILURES:", dict(M.FIT_FAILURES), " -> the log field 'fit_failures' is FIT_FAILURES['count'] =", M.FIT_FAILURES["count"])
# v2 engine: what happens if every optimiser start raises?  (theta silently kept; counted under 'exception' only)
Zw, Zl = torch.rand(20, 4, dtype=torch.double), torch.rand(20, 4, dtype=torch.double)
pm = LP.PairModel(LP.Kern("plain", dim=4), Zw, Zl); th0 = pm.theta.clone()
orig = pm.neg_log_post
def boom(th): raise RuntimeError("cholesky")
pm.neg_log_post = boom; LP.FIT_STATUS.clear(); pm.fit()
print("v2 engine: all starts raise -> theta unchanged:", bool(torch.equal(pm.theta, th0)), "| FIT_STATUS:", dict(LP.FIT_STATUS))
# v2: a self-duel (identical designs) in the data is harmless numerically
pm2 = LP.PairModel(LP.Kern("plain", dim=4), torch.cat([Zw, Zw[:1]]), torch.cat([Zl, Zw[:1]])); LP.FIT_STATUS.clear(); pm2.fit()
print("v2 engine: data containing a self-duel fits:", dict(LP.FIT_STATUS), "max|mean diff vs model without it| =", float((pm2.mean(Zw) - LP.PairModel(pm2.kern, Zw, Zl, theta=pm2.theta).mean(Zw)).abs().max()))
