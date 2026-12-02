"""Variant of the frozen `bope_then_refine_knownS` on lifted RE37 (DEVELOPMENT): identical except the residual kernel.
'additive': delta(x) = s2 * [ RBF_ARD(x) + rho * RBF_ARD(x_S) ] -- the known-S kernel of pbo_v3_knownS (laplace 'joint' kernel
with y := x, a_dims = S, same priors), so the residual can also correct the frozen proxy's error outside S.
usage: v2_additive.py d seed [seed ...]"""
import sys, json, time
from dataclasses import replace
from common import *
from pmpbo import laplace as LP, models as M
from pmpbo.methods import baselines3 as B3

class AddKern(LP.Kern):
    """joint kernel with y := x on feature rows z = (x, x, 1, proxy); the last column is ignored."""
    def __init__(self, D, S): super().__init__("joint", m=D, D=D, a_dims=S)
    def __call__(self, th, Z1, Z2, comp=None): return super().__call__(th, Z1[..., :-1], Z2[..., :-1], comp)
    def diag(self, th, Z, comp=None): return super().diag(th, Z[..., :-1], comp)
    def rowwise(self, th, Z1, Z2): return LP._diag_cross(self, th, Z1[..., :-1], Z2[..., :-1], None)

class Additive(B3.PBopeRefine):
    def feat(self, X, Yhat=None):
        Y = self.hmean(X) if Yhat is None else Yhat
        return torch.cat([M.aug_design(X, X), self.p(Y).unsqueeze(-1)], -1)
    def build(self, refit=True):
        with self.timer("fit"):
            prev = self.pm; nf = 2 * self.D + 2
            with torch.no_grad():
                Zw, Zl = (self.feat(self.Xw), self.feat(self.Xl)) if len(self.Xw) else (torch.empty(0, nf, dtype=torch.double),) * 2
            self.pm = B3.PProxyModel(AddKern(self.D, list(self.task.cfg.a_coords)), Zw, Zl, lambda Z: Z[..., -1], self.c_prior,
                                     theta=prev.theta if prev is not None else None, log_c=prev.log_c if prev is not None else None)
            if refit: self.pm.fit()
    def _hyper(self):
        out = B3.V2Engine._hyper(self); out["pref"]["proxy_scale"] = self.pm.c; return out

d = int(sys.argv[1])
cfg = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=3.12 if d == 50 else 3.14, lift_d=d, target_err=0.3)
for seed in map(int, sys.argv[2:]):
    t0 = time.time()
    mc = replace(mcfg("bope_then_refine_knownS_additive"), beta=1.0, select="mv", schedule="two_phase", frac_outcome=0.2, ka_known_S=True)
    L = Additive(cfg, mc, 100, seed).run(); s = L["noise_scale_s"]; c = L["checkpoints"]
    out = dict(d=d, seed=seed, regret=[round(x["regret"] / s, 2) for x in c], split=(round(c[-1]["regret_gh"] / s, 2), round(c[-1]["regret_a"] / s, 2)), counts=L["counts"],
               scale=L["baseline_settings"]["proxy_scale_final"], move60_100=round(max(abs(a - b) for a, b in zip(c[-1]["x_rec"], c[5]["x_rec"])), 3), wall=round(time.time() - t0))
    print(json.dumps(out), flush=True); open(os.path.join(HERE, "v2_additive.jsonl"), "a").write(json.dumps(out) + "\n")
