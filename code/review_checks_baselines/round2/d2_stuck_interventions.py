"""Why do `_lin_sched` / `_wlin` runs stay at the proxy's optimum? Interventions on the DEVELOPMENT task, stuck seeds.
  base      the registered arm (must reproduce the author's development log)
  beta2     same, confidence width beta = 2
  cvar      same (beta = 1), but the posterior covariance used by the plausible set and the pair rule also carries the
            uncertainty of the fitted proxy scale / weights: cov += sum_j sig_j^2 w_j^2 phi_j phi_j^T, sig_j^2 = inverse
            curvature of the fitted objective in log w_j (Laplace), capped at the prior variance
  cprior    same (beta = 1), prior variance of log scale used instead of the Laplace curvature (upper bound of that term)
usage: d2_stuck_interventions.py arm:seed:variant ...    arm in {lin_sched, wlin, wlin_sched, lin}"""
import sys, json, time, numpy as np
from dataclasses import replace
from common import *
from pmpbo.methods import baselines as B, baselines2 as B2
from pmpbo.scoring import Scorer
task = Task(DEV); S = Scorer(task); s = task.s

def log_var(pm, kind):
    """Laplace variance of the log scale(s) at the fitted hyperparameters (diagonal, by central differences)."""
    th = pm.theta.double()
    if isinstance(pm, B2.WeightedProxyPairModel):
        lw = pm.log_w.clone(); prior = pm.w_sd ** 2; f = lambda z: float(pm._nlp(th, z))
    else:
        lw = torch.tensor([pm.log_c], dtype=torch.double); prior = pm.c_prior[1] ** 2; f = lambda z: float(pm._nlp(th, z[0]))
    if kind == "cprior" or pm.k == 0:
        return torch.full_like(lw, prior)
    out = []
    for j in range(len(lw)):
        e = torch.zeros_like(lw); e[j] = 1e-3
        with torch.no_grad(): h = (f(lw + e) - 2 * f(lw) + f(lw - e)) / 1e-6
        out.append(min(prior, 1.0 / h) if h > 1e-9 else prior)
    return torch.tensor(out, dtype=torch.double)

def make(base_cls, kind):
    class E(base_cls):
        def posterior(self, C):
            P = super().posterior(C)
            if kind in ("cvar", "cprior"):
                with torch.no_grad():
                    v = log_var(self.pm, kind)
                    if isinstance(self.pm, B2.WeightedProxyPairModel):
                        Phi = P["Yhat"] * self.pm.log_w.exp()          # (n, m): w_j phi_j
                    else:
                        Phi = (self.pm.c * self._proxy(C))[:, None]
                    P["cov"] = P["cov"] + (Phi * v) @ Phi.T
            return P
    return E

ARMS = {"lin_sched": (B.ResidualEngine, "lin", "matched"), "lin": (B.ResidualEngine, "lin", "upfront"),
        "wlin": (B2.WeightedResidualEngine, "wlin", "upfront"), "wlin_sched": (B2.WeightedResidualEngine, "wlin", "matched")}
for spec in sys.argv[1:]:
    arm, seed, kind = spec.split(":"); seed = int(seed); cls, proxy, sims = ARMS[arm]
    t0 = time.time()
    eng = make(cls, kind)(proxy, DEV, replace(mcfg("x"), beta=2.0 if kind == "beta2" else 1.0, select="mv", schedule="two_phase"), 100, seed)
    eng.sims = sims; L = eng.run()
    r = [round(c["regret"] / s, 2) for c in L["checkpoints"]]
    out = dict(arm=arm, seed=seed, variant=kind, regret=r, x_rec=[round(v, 2) for v in L["final"]["x_rec"]], N_S=L["counts"]["N_S"],
               scale=L["baseline_settings"]["proxy_scale_final"], ls=[round(v, 2) for v in L["checkpoints"][-1]["hyper"]["pref"]["lengthscale"]],
               n_plaus_last50=float(np.mean([q["n_plausible"] for q in L["rounds"] if q["action"] == "D"][-50:])), wall=round(time.time() - t0))
    print(json.dumps(out), flush=True)
    open(os.path.join(HERE, "d2_stuck_interventions.jsonl"), "a").write(json.dumps(out) + "\n")
