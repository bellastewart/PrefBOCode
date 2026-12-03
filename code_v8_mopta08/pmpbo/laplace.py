"""v2 preference model: Laplace GP for Bradley-Terry duels, solved in DUEL space.

Why a second implementation next to BoTorch's ``PairwiseGP`` (which the BOPE
and PBO-EUBO reference baselines keep using):

* Same statistical model (GP prior on the latent utility, unit-scale logit
  likelihood on utility differences, Laplace approximation), so the posterior
  mean agrees with ``PairwiseGP`` at equal hyperparameters (tested).
* A duel only depends on the difference ``d_i = f(z_i) - f(z'_i)``, and the
  likelihood factorises over the k duels. Working with the k x k Gram matrix
  of the difference features ``K_d = B K B^T`` turns the problem into ordinary
  GP classification (Rasmussen & Williams, Alg. 3.1/5.1): an exact, damped
  Newton MAP in k <= budget unknowns instead of ``scipy.fsolve`` in n = 2k
  unknowns, and an evidence whose gradient is exact. This is also literally
  the estimator of the paper (regularised logistic regression on the features
  psi(x, x'), with the GP posterior variance of psi as the confidence width).
* Hyperparameter priors are smooth and proper. The pilot's 2619 "ABNORMAL"
  L-BFGS stops were traced (notes/13) to the output scale running into the
  cliff of ``SmoothedBoxPrior(1e-2, 1e2)`` at 100: when every answer is
  consistent with the fit, the Laplace evidence increases in the amplitude
  without bound, so the optimiser walks to the box edge where the prior
  log-density drops by thousands within 1e-3 and the line search fails.

Kernels (inputs on the unit cube / normalised outcomes):

    plain:  s2 * RBF_ARD(x, x')
    joint:  s2 * [ RBF_ARD(y, y') + rho * s * s' * RBF_ARD(x, x') ],  z = (y, x, s)

Priors (identical for every method that uses this model):
    lengthscales  LogNormal(sqrt(2) + log(dim)/2, sqrt(3))   (dimension-scaled, Hvarfner et al. 2024;
                  per-variable = ARD, so inactive variables can be switched off)
    s2            LogNormal(log 4, 1.5)   latent amplitude sd in roughly [0.45, 9] noise units (95 %)
    rho           LogNormal(0, 1.5)       "a as variable as g", 95 % range 0.05x - 20x
"""
from __future__ import annotations

import math

import numpy as np
import torch
from scipy.optimize import minimize
from torch import Tensor

LS_BOUNDS = (math.log(2.5e-2), math.log(1e3))
S2_BOUNDS = (math.log(1e-2), math.log(1e3))
RHO_BOUNDS = (math.log(1e-3), math.log(1e3))
S2_PRIOR = (math.log(4.0), 1.5)
RHO_PRIOR = (0.0, 1.5)
LS_PRIOR_SCALE = math.sqrt(3.0)
FIT_STATUS: dict = {}
# SAAS prior, MAP form of BoTorch 0.18.1 (botorch.models.map_saas.add_saas_prior; Eriksson & Jankowiak 2021 defaults):
# tau / l_i^2 ~ HalfCauchy(1), tau ~ HalfCauchy(0.1); bounds and starting values as in BoTorch. Not tuned.
SAAS_LS_BOUNDS = (math.log(1e-2), math.log(1e4))
SAAS_TAU_BOUNDS = (math.log(1e-3), math.log(10.0))
SAAS_TAU_SCALE, SAAS_LS_INIT, SAAS_TAU_INIT = 0.1, 0.0, math.log(0.1)


def ls_prior_loc(dim: int) -> float:
    return math.sqrt(2.0) + 0.5 * math.log(dim)


def _rbf(A: Tensor, B: Tensor, log_ls: Tensor) -> Tensor:
    ls = log_ls.exp()
    A, B = A / ls, B / ls
    d2 = (A * A).sum(-1).unsqueeze(-1) + (B * B).sum(-1).unsqueeze(-2) - 2 * A @ B.transpose(-1, -2)
    return torch.exp(-0.5 * d2.clamp_min(0.0))


class Kern:
    """Kernel with a flat vector of log-parameters ``theta``.

    kind='plain': theta = [log s2, log ls (dim)]
    kind='joint': theta = [log s2, log rho, log ls_y (m), log ls_a (D)]; input z = (y, x, s)
    ``ls_loc_a`` optionally replaces the prior location of the design lengthscales
    (per-variable tensor; used by the documented 'h_relevance' variant)."""

    def __init__(self, kind: str, dim: int = 0, m: int = 0, D: int = 0, ls_loc_a: Tensor | None = None, ls_scale_a: float | None = None,
                 a_dims=None, saas: bool = False):
        """a_dims (joint only): design coordinates the unmeasured-part kernel acts on (None = all D; known-S setting otherwise).
        saas: SAAS prior on the design lengthscales (plain: all; joint: those of k_a) with one extra parameter log tau (last)."""
        self.kind, self.m, self.D, self.saas = kind, m, D, bool(saas)
        self.a_idx = None if a_dims is None else torch.as_tensor(list(a_dims), dtype=torch.long)
        if kind == "joint" and self.a_idx is not None:
            na = len(self.a_idx)
            la = torch.full((na,), ls_prior_loc(na), dtype=torch.double)
            self.ls_loc = torch.cat([torch.full((m,), ls_prior_loc(m), dtype=torch.double), la])
            self.ls_scale = torch.full((m + na,), LS_PRIOR_SCALE, dtype=torch.double)
            self.n_par = 2 + m + na
        elif kind == "plain":
            self.dim = dim
            loc = torch.full((dim,), ls_prior_loc(dim), dtype=torch.double)
            self.ls_loc = loc if ls_loc_a is None else ls_loc_a.double()
            self.ls_scale = torch.full((dim,), LS_PRIOR_SCALE if ls_scale_a is None else ls_scale_a, dtype=torch.double)
            self.n_par = 1 + dim
        elif kind == "joint":
            la = torch.full((D,), ls_prior_loc(D), dtype=torch.double) if ls_loc_a is None else ls_loc_a.double()
            self.ls_loc = torch.cat([torch.full((m,), ls_prior_loc(m), dtype=torch.double), la])
            self.ls_scale = torch.cat([torch.full((m,), LS_PRIOR_SCALE, dtype=torch.double),
                                       torch.full((D,), LS_PRIOR_SCALE if ls_scale_a is None else ls_scale_a, dtype=torch.double)])
            self.n_par = 2 + m + D
        else:
            raise ValueError(kind)
        self.n_a = (len(self.a_idx) if self.a_idx is not None else D) if kind == "joint" else dim  # number of design lengthscales
        self.h = 1 if kind == "plain" else 2  # number of leading scale parameters
        self.a0 = self.h if kind == "plain" else self.h + m  # index of the first design lengthscale
        self.n_base = self.n_par
        if self.saas:
            self.n_par += 1

    def _xa(self, Z: Tensor) -> Tensor:
        """Design coordinates seen by the unmeasured-part kernel (joint kernel)."""
        X = Z[..., self.m : self.m + self.D]
        return X if self.a_idx is None else X[..., self.a_idx]

    # prior mode of a LogNormal(loc, scale) in log space is loc - scale^2; we start at the prior MEDIAN of
    # s2 and rho and at the prior mode of the lengthscales (as BoTorch does)
    def default_theta(self) -> Tensor:
        ls0 = (self.ls_loc - self.ls_scale**2).clamp(*LS_BOUNDS)
        head = [S2_PRIOR[0]] if self.kind == "plain" else [S2_PRIOR[0], RHO_PRIOR[0]]
        th = torch.cat([torch.tensor(head, dtype=torch.double), ls0])
        if self.saas:
            th[self.a0 : self.n_base] = SAAS_LS_INIT
            th = torch.cat([th, torch.tensor([SAAS_TAU_INIT], dtype=torch.double)])
        return th

    def bounds(self) -> list:
        head = [S2_BOUNDS] if self.kind == "plain" else [S2_BOUNDS, RHO_BOUNDS]
        if self.saas:
            return head + [LS_BOUNDS] * (self.a0 - len(head)) + [SAAS_LS_BOUNDS] * self.n_a + [SAAS_TAU_BOUNDS]
        return head + [LS_BOUNDS] * (self.n_par - len(head))

    def log_prior(self, th: Tensor) -> Tensor:
        """Log prior of theta (up to a constant). s2 and rho: Gaussian in log space (MAP without data = prior median)."""
        lp = -0.5 * ((th[0] - S2_PRIOR[0]) / S2_PRIOR[1]) ** 2
        h = 1
        if self.kind == "joint":
            lp = lp - 0.5 * ((th[1] - RHO_PRIOR[0]) / RHO_PRIOR[1]) ** 2
            h = 2
        # lengthscales: LogNormal density in LENGTHSCALE space (as BoTorch/GPyTorch evaluate it), i.e. including the
        # -log(ls) Jacobian term, so that with no data the MAP sits at the prior mode exp(loc - scale^2) and not at
        # the much longer prior median exp(loc)
        if self.saas:
            k = self.a0 - h  # lengthscales that keep the LogNormal prior (outcome kernel of the joint model)
            lp = lp - (th[h : self.a0] + 0.5 * ((th[h : self.a0] - self.ls_loc[:k]) / self.ls_scale[:k]) ** 2).sum()
            log_tau = th[-1]
            x = torch.exp(log_tau - 2.0 * th[self.a0 : self.n_base])  # tau / l^2 ~ HalfCauchy(1)
            return lp - torch.log1p(x**2).sum() - torch.log1p((log_tau.exp() / SAAS_TAU_SCALE) ** 2)  # tau ~ HalfCauchy(0.1)
        return lp - (th[h:] + 0.5 * ((th[h:] - self.ls_loc) / self.ls_scale) ** 2).sum()

    def __call__(self, th: Tensor, Z1: Tensor, Z2: Tensor, comp: str | None = None) -> Tensor:
        """Cross-covariance. comp: None = total; 'y' = g-part only; 'a' = unmeasured part only (joint kernel)."""
        s2 = th[0].exp()
        if self.kind == "plain":
            return s2 * _rbf(Z1, Z2, th[1 : self.n_base])
        m, D = self.m, self.D
        out = 0.0
        if comp in (None, "y"):
            out = out + _rbf(Z1[..., :m], Z2[..., :m], th[2 : 2 + m])
        if comp in (None, "a"):
            ss = Z1[..., -1].unsqueeze(-1) * Z2[..., -1].unsqueeze(-2)
            out = out + th[1].exp() * ss * _rbf(self._xa(Z1), self._xa(Z2), th[2 + m : self.n_base])
        return s2 * out

    def diag(self, th: Tensor, Z: Tensor, comp: str | None = None) -> Tensor:
        s2 = th[0].exp()
        if self.kind == "plain":
            return s2 * torch.ones(Z.shape[:-1], dtype=Z.dtype)
        out = torch.zeros(Z.shape[:-1], dtype=Z.dtype)
        if comp in (None, "y"):
            out = out + 1.0
        if comp in (None, "a"):
            out = out + th[1].exp() * Z[..., -1] ** 2
        return s2 * out


def _newton(Kd: Tensor, mean_d: Tensor, delta0: Tensor | None = None, tol: float = 1e-10, max_iter: int = 100):
    """MAP of delta (duel differences minus prior mean) for labels 'first wins': GPML Alg. 3.1 with step halving.

    Returns (delta, a, sW, L) with delta = Kd a, L = chol(I + sW Kd sW)."""
    k = Kd.shape[0]
    eye = torch.eye(k, dtype=Kd.dtype)
    a = torch.zeros(k, dtype=Kd.dtype)
    delta = torch.zeros(k, dtype=Kd.dtype)

    def psi(a_, d_):
        return -0.5 * (a_ @ d_) + torch.nn.functional.logsigmoid(d_ + mean_d).sum()

    obj = psi(a, delta)
    for _ in range(max_iter):
        p = torch.sigmoid(delta + mean_d)
        W, t = p * (1 - p), 1 - p
        sW = W.sqrt()
        L = torch.linalg.cholesky(eye + sW[:, None] * Kd * sW[None, :])
        b = W * delta + t
        a_new = b - sW * torch.cholesky_solve((sW * (Kd @ b)).unsqueeze(-1), L).squeeze(-1)
        step, ok = 1.0, False
        while step > 1e-6:
            a_try = a + step * (a_new - a)
            d_try = Kd @ a_try
            o = psi(a_try, d_try)
            if o >= obj - 1e-12:
                ok = True
                break
            step *= 0.5
        if not ok:
            break
        gain = float(o - obj)
        a, delta, obj = a_try, d_try, o
        if gain < tol:
            break
    p = torch.sigmoid(delta + mean_d)
    sW = (p * (1 - p)).sqrt()
    L = torch.linalg.cholesky(eye + sW[:, None] * Kd * sW[None, :])
    return delta, a, sW, L


class PairModel:
    """Laplace duel GP. ``Zw[i]`` beat ``Zl[i]`` (feature rows; k x p each).

    prior_mean: optional callable on feature rows -> fixed prior mean o(z) of the latent (offset ablation)."""

    def __init__(self, kern: Kern, Zw: Tensor, Zl: Tensor, theta: Tensor | None = None, prior_mean=None):
        self.kern, self.Zw, self.Zl = kern, Zw.double(), Zl.double()
        self.k = Zw.shape[0]
        self.Z = torch.cat([self.Zw, self.Zl])
        self.B = torch.cat([torch.eye(self.k, dtype=torch.double), -torch.eye(self.k, dtype=torch.double)], 1)  # k x 2k
        self.prior_mean = prior_mean
        self.theta = (kern.default_theta() if theta is None else theta.detach().clone()).double()
        try:
            self._refresh()
        except Exception:  # noqa: BLE001  numerical failure at the warm-start hyperparameters: restart from the prior default
            FIT_STATUS["refresh_failed"] = FIT_STATUS.get("refresh_failed", 0) + 1
            self.theta = kern.default_theta()
            self._refresh()

    # ----------------------------------------------------------------- fitting
    def _mean_d(self) -> Tensor:
        if self.prior_mean is None:
            return torch.zeros(self.k, dtype=torch.double)
        with torch.no_grad():
            return (self.prior_mean(self.Zw) - self.prior_mean(self.Zl)).double()

    def _Kd(self, th: Tensor) -> Tensor:
        return self.B @ self.kern(th, self.Z, self.Z) @ self.B.T

    def _refresh(self) -> None:
        """Recompute the MAP and the prediction caches at the current theta."""
        with torch.no_grad():
            if self.k == 0:
                self.alpha = torch.zeros(0, dtype=torch.double)
                self.C = torch.zeros(0, 0, dtype=torch.double)
                return
            Kd = self._Kd(self.theta)
            self.mean_d = self._mean_d()
            delta, a, sW, L = _newton(Kd, self.mean_d)
            self.delta = delta
            self.alpha = self.B.T @ a  # weights on the 2k points: mean f(z) = o(z) + k(z, Z) alpha
            S = torch.cholesky_solve(torch.diag(sW), L)  # (I + sW Kd sW)^-1 sW
            self.C = self.B.T @ (sW[:, None] * S) @ self.B  # cov(z, z') = k(z, z') - k(z, Z) C k(Z, z')

    def neg_log_post(self, th: Tensor) -> Tensor:
        """-(Laplace log evidence + log prior), differentiable in theta (implicit MAP derivative included)."""
        Kd = self._Kd(th)
        md = self.mean_d
        with torch.no_grad():
            d0, _, _, _ = _newton(Kd, md)
        # one differentiable Newton step from the converged MAP gives the exact first-order dependence of the MAP on theta
        p = torch.sigmoid(d0 + md)
        W, t = p * (1 - p), 1 - p
        sW = W.sqrt()
        eye = torch.eye(self.k, dtype=torch.double)
        L = torch.linalg.cholesky(eye + sW[:, None] * Kd * sW[None, :])
        b = W * d0 + t
        a = b - sW * torch.cholesky_solve((sW * (Kd @ b)).unsqueeze(-1), L).squeeze(-1)
        d1 = Kd @ a
        p1 = torch.sigmoid(d1 + md)
        sW1 = (p1 * (1 - p1)).clamp_min(1e-300).sqrt()
        L1 = torch.linalg.cholesky(eye + sW1[:, None] * Kd * sW1[None, :])
        logz = -0.5 * (a @ d1) + torch.nn.functional.logsigmoid(d1 + md).sum() - torch.log(torch.diagonal(L1)).sum()
        return -(logz + self.kern.log_prior(th))

    def fit(self, extra_starts: int = 1, maxiter: int = 60) -> "PairModel":
        """MAP hyperparameters by L-BFGS-B on the exact Laplace evidence + log prior, from the warm start and
        from the prior default (multi-start; the better optimum is kept). Status counts go to FIT_STATUS."""
        if self.k == 0:
            return self
        self.mean_d = self._mean_d()
        bounds = self.kern.bounds()
        lo, hi = np.array([b[0] for b in bounds]), np.array([b[1] for b in bounds])

        def fun(x):
            th = torch.tensor(x, dtype=torch.double, requires_grad=True)
            v = self.neg_log_post(th)
            (g,) = torch.autograd.grad(v, th)
            return v.item(), g.numpy()

        starts = [self.theta.numpy()]
        if extra_starts:
            starts.append(self.kern.default_theta().numpy())
        best = None
        for x0 in starts:
            try:
                res = minimize(fun, np.clip(x0, lo, hi), jac=True, method="L-BFGS-B", bounds=bounds, options={"maxiter": maxiter})
            except Exception as e:  # noqa: BLE001  (e.g. a Cholesky failure at extreme hyperparameters)
                FIT_STATUS["exception"] = FIT_STATUS.get("exception", 0) + 1
                continue
            msg = res.message if isinstance(res.message, str) else res.message.decode()
            key = "ok" if res.success else "not_converged: " + msg[:40]
            FIT_STATUS[key] = FIT_STATUS.get(key, 0) + 1
            if np.isfinite(res.fun) and (best is None or res.fun < best.fun):
                best = res
        keep = self.theta.clone()
        if best is not None:
            self.theta = torch.tensor(best.x, dtype=torch.double)
        try:
            self._refresh()
        except Exception:  # noqa: BLE001
            FIT_STATUS["refresh_failed"] = FIT_STATUS.get("refresh_failed", 0) + 1
            self.theta = keep
            self._refresh()
        return self

    # -------------------------------------------------------------- prediction
    def mean(self, Zs: Tensor, comp: str | None = None) -> Tensor:
        """Posterior mean of the latent (or of one additive component) at feature rows Zs (..., p). Differentiable in Zs."""
        out = self.kern(self.theta, Zs, self.Z, comp) @ self.alpha if self.k else 0.0 * Zs.sum(-1)
        if self.prior_mean is not None and comp is None:
            out = out + self.prior_mean(Zs)
        return out

    def cov(self, Zs: Tensor, comp: str | None = None) -> Tensor:
        """Posterior covariance matrix (N x N) of the latent / of one component at Zs."""
        Kss = self.kern(self.theta, Zs, Zs, comp)
        if not self.k:
            return Kss
        Ks = self.kern(self.theta, Zs, self.Z, comp)
        return Kss - Ks @ self.C @ Ks.T

    def cross_cov(self, Z1: Tensor, Z2: Tensor, comp2: str) -> Tensor:
        """Posterior Cov(total latent at Z1, component ``comp2`` at Z2) (N1 x N2)."""
        out = self.kern(self.theta, Z1, Z2, comp2)
        if self.k:
            out = out - self.kern(self.theta, Z1, self.Z) @ self.C @ self.kern(self.theta, self.Z, Z2, comp2)
        return out

    def var(self, Zs: Tensor, comp: str | None = None) -> Tensor:
        v = self.kern.diag(self.theta, Zs, comp)
        if self.k:
            Ks = self.kern(self.theta, Zs, self.Z, comp)
            v = v - ((Ks @ self.C) * Ks).sum(-1)
        return v.clamp_min(0.0)

    def diff_var(self, Z1: Tensor, Z2: Tensor, comp: str | None = None) -> Tensor:
        """Posterior variance of f(Z1[i]) - f(Z2[i]) (row-wise; Z2 may be a single row). Differentiable."""
        Z2 = Z2.expand_as(Z1)
        v = self.kern.diag(self.theta, Z1, comp) + self.kern.diag(self.theta, Z2, comp) - 2 * _diag_cross(self.kern, self.theta, Z1, Z2, comp)
        if self.k:
            Ks = self.kern(self.theta, Z1, self.Z, comp) - self.kern(self.theta, Z2, self.Z, comp)
            v = v - ((Ks @ self.C) * Ks).sum(-1)
        return v.clamp_min(0.0)


def _diag_cross(kern: Kern, th: Tensor, Z1: Tensor, Z2: Tensor, comp) -> Tensor:
    """k(Z1[i], Z2[i]) row-wise."""
    s2 = th[0].exp()
    if kern.kind == "plain":
        return s2 * torch.exp(-0.5 * (((Z1 - Z2) / th[1 : kern.n_base].exp()) ** 2).sum(-1))
    m, D = kern.m, kern.D
    out = torch.zeros(Z1.shape[:-1], dtype=Z1.dtype)
    if comp in (None, "y"):
        out = out + torch.exp(-0.5 * (((Z1[..., :m] - Z2[..., :m]) / th[2 : 2 + m].exp()) ** 2).sum(-1))
    if comp in (None, "a"):
        out = out + th[1].exp() * Z1[..., -1] * Z2[..., -1] * torch.exp(-0.5 * (((kern._xa(Z1) - kern._xa(Z2)) / th[2 + m : kern.n_base].exp()) ** 2).sum(-1))
    return s2 * out
