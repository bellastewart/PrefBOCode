"""Round-3 baselines (notes/21, round-3 section): proxy-plus-residual with the v3 continuous search, with and without
being told the set S of design coordinates the unmeasured part depends on (the known-S information setting of
notes/26, section 9: S = the task's a_coords; nothing else is told).

Model (all arms here).  latent f(x) = sum_j w_j phi_j(x) + delta(x)
    phi      the proxy features: one feature p(h_hat(x)) for a fixed scalar proxy (linear guess, true g, BOPE's g_hat),
             or the m predicted outcomes h_hat_j(x) for learned weights;
    w_j      = scale_j * (2 + u_j),  scale_j = 1 / (sqrt(q) sd_j), sd_j the spread of feature j over the method's own
             simulations, u_j ~ N(0, s2_p). The weights are MARGINALISED by the GP: the proxy enters the kernel as the
             linear term s2_p * sum_j scale_j^2 phi_j(x) phi_j(x') and the prior mean as 2 * sum_j scale_j phi_j(x).
             s2_p is a hyperparameter with the amplitude prior of every other latent component (laplace.S2_PRIOR).
    delta    zero-mean GP, ARD RBF on x (reference arms `*_v3`) or on x_S only (`*_knownS`), v2/v3 priors.

Why the weights are marginalised (bug fix, DEV_LEDGER entries 12-13): rounds 1-2 fitted the proxy's scale / weights as a
point estimate inside the prior mean. Their uncertainty then never entered the posterior variance, so the plausible-
optimal set (mean difference + beta * posterior sd >= 0) excluded, as if with certainty, every design that the CURRENT
proxy estimate ranked below its own optimum. With a proxy whose estimate was wrong early (learned weights; a guessed
proxy on few simulations) the set collapsed onto the proxy's optimum, the pair rule then asked only near-ties there,
whose coin-flip answers kept the fitted amplitudes small -- a self-confirming state (runs stuck for 60-100 comparisons).
With the weights marginalised the proxy's uncertainty is part of the posterior covariance and shrinks only with data.
Note: the weights are centred on positive values but their sign is not hard-constrained.

STATUS AFTER THE REPAIR ROUND (DEV_LEDGER entries 15-18). The marginalised model above has a defect of its own: the pair
with the largest posterior variance becomes "the proxy's optimum against a design far away in proxy value", a decided
question; under the Laplace approximation its saturated answer shrinks nothing, every design stays plausible, and the
same pair type is asked for the whole budget (one development run sat at 22 s for 100 comparisons). The registered
round-3 arms therefore use the round-2 POINT-ESTIMATE scale (`_PProxy`: one fitted scale c on a scalar proxy, posterior
variance from the residual GP alone), which never showed either failure for BOPE's g_hat or the true g. The marginalised
classes remain in this file, unregistered, for the record and for the regression test of the defect.

Search: the v3 engine's candidate sets (continuous maximiser of the posterior mean and optimistic challengers, with the
optimiser settings of `MethodConfig` as v5_R3 uses them), the v2/v3 pair rule (max posterior variance of the difference
in the plausible set, beta = 1), the common continuous recommendation. Simulations: the baseline's own schedule (all
N_def before the first design comparison; residual arms 80 % Sobol + 20 % expected improvement on the proxy).
"""
from __future__ import annotations

from .core import told_S
import math
from dataclasses import replace

import torch
from torch import Tensor

from .. import laplace as LP
from ..task import TaskConfig
from .baselines import BETA, ResidualEngine, ScaledProxyPairModel, _cfg
from .baselines2 import FRAC_O_REFINE, BopeRefine
from .v2 import V2_KINDS, V2Engine
from .v3 import V3_KINDS, V3Engine

W0 = 2.0  # prior mean of a standardised proxy weight: sqrt of the amplitude prior's median variance (laplace.S2_PRIOR: 4)


class LinProxyKern(LP.Kern):
    """Feature rows z = (x_sel (ns columns), phi (q columns)).
    k(z, z') = s2 * RBF_ARD(x_sel, x_sel') + s2_p * sum_j (scale_j phi_j)(scale_j phi_j').
    theta = [log s2, log lengthscales (ns), log s2_p]; lengthscale and s2 priors of the plain kernel of dimension ns;
    s2_p has the s2 prior."""

    def __init__(self, ns: int, scale: Tensor):
        super().__init__("plain", dim=ns)
        self.ns, self.scale, self.q = ns, scale.double().reshape(-1), int(scale.numel())
        self.n_par = self.n_base + 1

    def default_theta(self) -> Tensor:
        return torch.cat([super().default_theta()[: self.n_base], torch.tensor([LP.S2_PRIOR[0]], dtype=torch.double)])

    def bounds(self) -> list:
        return super().bounds()[: self.n_base] + [LP.S2_BOUNDS]

    def log_prior(self, th: Tensor) -> Tensor:
        nb = self.n_base
        lp = -0.5 * ((th[0] - LP.S2_PRIOR[0]) / LP.S2_PRIOR[1]) ** 2 - 0.5 * ((th[-1] - LP.S2_PRIOR[0]) / LP.S2_PRIOR[1]) ** 2
        return lp - (th[1:nb] + 0.5 * ((th[1:nb] - self.ls_loc) / self.ls_scale) ** 2).sum()

    def _sp(self, Z: Tensor) -> tuple[Tensor, Tensor]:
        return Z[..., : self.ns], Z[..., self.ns :] * self.scale

    def __call__(self, th: Tensor, Z1: Tensor, Z2: Tensor, comp: str | None = None) -> Tensor:
        (x1, p1), (x2, p2) = self._sp(Z1), self._sp(Z2)
        out = 0.0
        if comp in (None, "a"):
            out = out + th[0].exp() * LP._rbf(x1, x2, th[1 : self.n_base])
        if comp in (None, "y"):
            out = out + th[-1].exp() * (p1 @ p2.transpose(-1, -2))
        return out

    def diag(self, th: Tensor, Z: Tensor, comp: str | None = None) -> Tensor:
        out = torch.zeros(Z.shape[:-1], dtype=Z.dtype)
        if comp in (None, "a"):
            out = out + th[0].exp()
        if comp in (None, "y"):
            out = out + th[-1].exp() * (self._sp(Z)[1] ** 2).sum(-1)
        return out

    def rowwise(self, th: Tensor, Z1: Tensor, Z2: Tensor) -> Tensor:
        (x1, p1), (x2, p2) = self._sp(Z1), self._sp(Z2)
        return th[0].exp() * torch.exp(-0.5 * (((x1 - x2) / th[1 : self.n_base].exp()) ** 2).sum(-1)) + th[-1].exp() * (p1 * p2).sum(-1)


class ProxyPairModel(LP.PairModel):
    """`laplace.PairModel` with a `LinProxyKern` (only `diff_var` needs the kernel's own row-wise form)."""

    def diff_var(self, Z1: Tensor, Z2: Tensor, comp: str | None = None) -> Tensor:
        Z2 = Z2.expand_as(Z1)
        th, kern = self.theta, self.kern
        v = kern.diag(th, Z1) + kern.diag(th, Z2) - 2 * kern.rowwise(th, Z1, Z2)
        if self.k:
            Ks = kern(th, Z1, self.Z) - kern(th, Z2, self.Z)
            v = v - ((Ks @ self.C) * Ks).sum(-1)
        return v.clamp_min(0.0)


class _MProxy:
    """Mixin for the residual engines: marginalised proxy weights, optional known S (see module docstring)."""

    pscale: Tensor | None = None

    def _sel(self) -> list:
        return told_S(self.task) if self.mcfg.ka_known_S else list(range(self.D))

    def _phi(self, X: Tensor | None, Yhat: Tensor | None = None) -> Tensor:
        Y = self.hmean(X) if Yhat is None else Yhat
        return Y if self.proxy_name == "wlin" else self.p(Y).unsqueeze(-1)

    def feat(self, X: Tensor, Yhat: Tensor | None = None) -> Tensor:
        return torch.cat([X[..., self._sel()], self._phi(X, Yhat)], -1)

    def _set_prior(self) -> None:
        with torch.no_grad():
            P = self._phi(None, self.Ys)  # the proxy features at the method's own simulated outcomes
        sd = P.std(0).clamp_min(1e-9)
        self.pscale = 1.0 / (math.sqrt(P.shape[-1]) * sd)
        self.c_prior = ((W0 * self.pscale).tolist(), "prior mean of the weights; deviation ~ N(0, s2_p * scale^2), s2_p fitted")

    def build(self, refit: bool = True) -> None:
        with self.timer("fit"):
            ns, ps = len(self._sel()), self.pscale
            prev = self.pm.theta if self.pm is not None else None
            with torch.no_grad():
                if len(self.Xw):
                    Zw, Zl = self.feat(self.Xw), self.feat(self.Xl)
                else:
                    Zw = Zl = torch.empty(0, ns + len(ps), dtype=torch.double)
            self.pm = ProxyPairModel(LinProxyKern(ns, ps), Zw, Zl, theta=prev, prior_mean=lambda Z: W0 * (Z[..., ns:] * ps).sum(-1))
            if refit:
                self.pm.fit()

    def _w(self) -> Tensor:
        """Posterior mean of the weights on the raw proxy features."""
        pm, ps = self.pm, self.pscale
        if pm.k == 0:
            return W0 * ps
        with torch.no_grad():
            return ps * (W0 + pm.theta[-1].exp() * ((pm.Z[:, len(self._sel()) :] * ps).T @ pm.alpha))

    def gh_fn(self):
        return lambda X: self._phi(X) @ self._w()

    def g_mean_y(self, Y: Tensor) -> Tensor | None:
        return self._phi(None, Y) @ self._w()

    def _scale(self):
        return self._w().tolist()

    def _hyper(self) -> dict:
        out = V2Engine._hyper(self)
        out["pref"].update(proxy_weights=self._w().tolist(), proxy_var=float(self.pm.theta[-1].exp()), residual_dims=self._sel())
        return out


class MResidualV2(_MProxy, ResidualEngine):
    """Marginalised-weights residual engine with the v2 candidate sets (used to check the fix against rounds 1-2)."""


class MResidual(_MProxy, ResidualEngine, V3Engine):
    """Marginalised-weights residual engine with the v3 continuous search."""

    KINDS = {**V2_KINDS, **V3_KINDS}


class MBopeRefine(_MProxy, BopeRefine, V3Engine):
    """`bope_then_refine` with marginalised scale of g_hat and the v3 continuous search."""

    KINDS = {**V2_KINDS, **V3_KINDS}


# ------------------------------------------------------------------ repair round (DEV_LEDGER entries 16-18): point-estimate scale
class SubKern(LP.Kern):
    """Plain ARD kernel on the first ``ns`` columns of the feature rows z = (x_sel, proxy value)."""

    def __init__(self, ns: int):
        super().__init__("plain", dim=ns)
        self.ns = ns

    def __call__(self, th: Tensor, Z1: Tensor, Z2: Tensor, comp: str | None = None) -> Tensor:
        return super().__call__(th, Z1[..., : self.ns], Z2[..., : self.ns], comp)

    def rowwise(self, th: Tensor, Z1: Tensor, Z2: Tensor) -> Tensor:
        d = (Z1[..., : self.ns] - Z2[..., : self.ns]) / th[1 : self.n_base].exp()
        return th[0].exp() * torch.exp(-0.5 * (d**2).sum(-1))


class PProxyModel(ScaledProxyPairModel):
    """Round-2 point-estimate model (latent = c * proxy + delta, c fitted on the evidence) with the residual kernel on a
    subset of the design coordinates: feature rows z = (x_sel, proxy value); the proxy callable reads the last column."""

    def diff_var(self, Z1: Tensor, Z2: Tensor, comp: str | None = None) -> Tensor:
        Z2 = Z2.expand_as(Z1)
        th, kern = self.theta, self.kern
        v = kern.diag(th, Z1) + kern.diag(th, Z2) - 2 * kern.rowwise(th, Z1, Z2)
        if self.k:
            Ks = kern(th, Z1, self.Z) - kern(th, Z2, self.Z)
            v = v - ((Ks @ self.C) * Ks).sum(-1)
        return v.clamp_min(0.0)


class _PProxy:
    """Mixin: the round-2 residual model (ONE fitted scale c on a given scalar proxy; the scale is a point estimate, so the
    posterior variance is the residual GP's alone) with the residual on x_S when told S. This is the model the frozen
    round-3 arms use: with the weights marginalised (`_MProxy`) the max-variance pair becomes 'proxy optimum against a far
    design', a decided question whose answer shrinks nothing (reproduced in test_baselines3.py)."""

    def _sel(self) -> list:
        return told_S(self.task) if self.mcfg.ka_known_S else list(range(self.D))

    def feat(self, X: Tensor, Yhat: Tensor | None = None) -> Tensor:
        Y = self.hmean(X) if Yhat is None else Yhat
        return torch.cat([X[..., self._sel()], self.p(Y).unsqueeze(-1)], -1)

    def build(self, refit: bool = True) -> None:
        with self.timer("fit"):
            ns, prev = len(self._sel()), self.pm
            with torch.no_grad():
                if len(self.Xw):
                    Zw, Zl = self.feat(self.Xw), self.feat(self.Xl)
                else:
                    Zw = Zl = torch.empty(0, ns + 1, dtype=torch.double)
            self.pm = PProxyModel(SubKern(ns), Zw, Zl, lambda Z: Z[..., -1], self.c_prior,
                                  theta=prev.theta if prev is not None else None, log_c=prev.log_c if prev is not None else None)
            if refit:
                self.pm.fit()

    def _hyper(self) -> dict:
        out = V2Engine._hyper(self)
        out["pref"].update(proxy_scale=self.pm.c, residual_dims=self._sel())
        return out


class PResidual(_PProxy, ResidualEngine, V3Engine):
    KINDS = {**V2_KINDS, **V3_KINDS}


class PBopeRefine(_PProxy, BopeRefine, V3Engine):
    KINDS = {**V2_KINDS, **V3_KINDS}


def make_residual(cls, proxy: str, problem_cfg, method_cfg, budget: int, seed: int, known_S: bool, sims: str = "upfront"):
    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    mc = replace(_cfg(method_cfg), beta=BETA, select="mv", schedule="two_phase", ka_known_S=known_S)
    eng = cls(proxy, problem_cfg, mc, budget, seed)
    eng.sims = sims
    if proxy == "wlin":
        eng.p = lambda Y: Y.mean(-1)  # phase-1 expected improvement uses the equal-weight guess (no weights are known yet)
    return eng


def _m(proxy: str, known_S: bool, cls=None, weights: str = "point_estimate"):
    def f(problem_cfg, method_cfg, budget, seed):
        L = make_residual(cls or PResidual, proxy, problem_cfg, method_cfg, budget, seed, known_S).run()
        L["baseline_settings"].update(known_S=known_S, search="v3", weights=weights)
        return L

    return f


def _mb(known_S: bool, cls=None, weights: str = "point_estimate"):
    def f(problem_cfg, method_cfg, budget, seed):
        if isinstance(problem_cfg, dict):
            problem_cfg = TaskConfig(**problem_cfg)
        mc = replace(_cfg(method_cfg), beta=BETA, select="mv", schedule="two_phase", frac_outcome=FRAC_O_REFINE, ka_known_S=known_S)
        L = (cls or PBopeRefine)(problem_cfg, mc, budget, seed).run()
        L["baseline_settings"].update(known_S=known_S, search="v3", weights=weights)
        return L

    return f


BASELINES3 = {
    # FROZEN FOR K6 (validated on lifted RE37, DEV_LEDGER entry 18): point-estimate scale, residual on x_S
    "bope_then_refine_knownS": _mb(True),
    # built with the same repaired model and tested, but NOT validated to the K6 standard (compute): not in the task files
    "residual_two_phase_lin_knownS": _m("lin", True),
    "residual_two_phase_trueg_knownS": _m("trueg", True),
    "residual_two_phase_lin_v3": _m("lin", False),
    "residual_two_phase_trueg_v3": _m("trueg", False),
    "bope_then_refine_v3": _mb(False),
}

# The marginalised-weights engines (MResidual, MBopeRefine, MResidualV2; `_wlin`) are kept for the record and for the
# test that reproduces their defect; they are registered under no method name.
