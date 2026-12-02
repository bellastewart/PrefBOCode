"""Models: outcome GP for h, logit PairwiseGP for g, offset PairwiseGP for a,
and the joint additive pairwise model over (y, x, s).

Utility scale. The simulated human answers with sigmoid(difference / s). All
pairwise models use BoTorch's ``PairwiseLogitLikelihood`` (Bradley-Terry with
unit scale), so their latent function is the utility divided by s. The
algorithm never needs s.

Hyperparameters (robustness choices, identical for every method)
----------------------------------------------------------------
* Kernels are ARD RBF on unit-cube inputs. Lengthscales get the
  dimension-scaled LogNormal prior that BoTorch >= 0.12 uses for
  ``SingleTaskGP`` (loc = sqrt(2) + log(dim)/2, scale = sqrt(3); Hvarfner et
  al. 2024) and a lower bound of 0.025. With padded, inactive dimensions the
  ARD lengthscales of those dimensions can grow, and the prior's log(dim)/2
  shift keeps the model from over-fitting in high d. This is the documented
  choice for high padded d.
* Output scales (v2): LogNormal prior with mode 4 and log-sd 1.5, box [1e-3, 1e4]
  (the pilot's SmoothedBoxPrior(1e-2, 1e2) bound at both edges; see ``_scaled``).
* Hyperparameters are fitted by Laplace-MLL + priors (MAP) with L-BFGS
  (``fit_gpytorch_mll``), warm-started from the previous fit. If fitting
  raises, the model keeps the warm-start values and ``FIT_FAILURES`` is
  incremented (the count is written to the run log).
* h: ``SingleTaskGP`` with independent outputs, BoTorch default priors (ARD,
  dimension-scaled), outcome standardization, inferred noise.
"""
from __future__ import annotations

import math
import warnings

import gpytorch
import torch
from botorch.fit import fit_gpytorch_mll
from botorch.optim.fit import fit_gpytorch_mll_scipy
from botorch.models import SingleTaskGP
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood
from botorch.models.transforms import Standardize
from gpytorch.constraints import GreaterThan, Interval
from gpytorch.kernels import Kernel, RBFKernel, ScaleKernel
from gpytorch.means import Mean
from gpytorch.mlls import ExactMarginalLogLikelihood
from gpytorch.priors import LogNormalPrior
from torch import Tensor

FIT_FAILURES = {"count": 0}
MAX_FIT_ITER = 50
LS_LOWER = 2.5e-2


# ------------------------------------------------------------------ kernels
def _rbf(dim: int, active_dims=None) -> RBFKernel:
    prior = LogNormalPrior(loc=math.sqrt(2) + 0.5 * math.log(dim), scale=math.sqrt(3))
    return RBFKernel(
        ard_num_dims=dim,
        active_dims=active_dims,
        lengthscale_prior=prior,
        lengthscale_constraint=GreaterThan(LS_LOWER, transform=None, initial_value=prior.mode.item()),
        dtype=torch.double,
    )


def _scaled(base: Kernel) -> ScaleKernel:
    # v2 (review notes/12, item 3): the pilot's SmoothedBoxPrior(1e-2, 1e2) bound at both edges (62-93 % of refits ended
    # at 100; the offset a-model collapsed to 0.01) and its cliff caused the "ABNORMAL" line-search stops. Replaced by
    # a prior without cliffs, LogNormal with mode 4 in output-scale space and log-sd 1.5 (the same prior as
    # laplace.S2_PRIOR, whose MAP without data is also 4), inside a wide box that is never reached in practice.
    return ScaleKernel(
        base,
        outputscale_prior=LogNormalPrior(loc=math.log(4.0) + 1.5**2, scale=1.5),
        outputscale_constraint=Interval(lower_bound=1e-3, upper_bound=1e4, initial_value=4.0),
        dtype=torch.double,
    )


def make_kernel(dim: int) -> ScaleKernel:
    """ARD RBF with dimension-scaled lengthscale prior (see module docstring)."""
    return _scaled(_rbf(dim)).double()


class JointKernel(Kernel):
    r"""Additive composite kernel on the augmented input z = (y, x, s):

        k(z, z') = k_y(y, y') + rho * s * s' * k_a(x, x'),   s in {0, 1}

    k_y: ARD RBF on the m outcome coordinates; k_a: ARD RBF on the D design
    coordinates; rho > 0: relative prior variance of the unmeasured part
    (LogNormal(0, 1.5) prior, i.e. centred on "a as variable as g" but with a
    95% range of about 0.05x to 20x). Wrapped in a ScaleKernel by
    ``make_joint_kernel`` for the overall scale.

    With s = 0 only g is active (outcome comparisons); with s = 1 the latent
    value is g(y) + a(x) (design comparisons).
    """

    def __init__(self, m: int, D: int):
        super().__init__()
        self.m, self.D = m, D
        self.k_y = _rbf(m)
        self.k_a = _rbf(D)
        self.register_parameter("raw_rho", torch.nn.Parameter(torch.zeros(1, dtype=torch.double)))
        self.register_constraint("raw_rho", Interval(1e-3, 1e3, initial_value=1.0))
        self.register_prior("rho_prior", LogNormalPrior(0.0, 1.5), lambda mod: mod.rho, lambda mod, v: mod._set_rho(v))
        self.rho = 1.0

    @property
    def rho(self) -> Tensor:
        return self.raw_rho_constraint.transform(self.raw_rho)

    @rho.setter
    def rho(self, v) -> None:
        self._set_rho(v)

    def _set_rho(self, v) -> None:
        v = torch.as_tensor(v, dtype=torch.double).reshape(1)
        self.initialize(raw_rho=self.raw_rho_constraint.inverse_transform(v))

    def split(self, Z: Tensor) -> tuple[Tensor, Tensor, Tensor]:
        return Z[..., : self.m], Z[..., self.m : self.m + self.D], Z[..., -1]

    def forward(self, z1: Tensor, z2: Tensor, diag: bool = False, **params) -> Tensor:
        y1, x1, s1 = self.split(z1)
        y2, x2, s2 = self.split(z2)
        ky = self.k_y.forward(y1, y2, diag=diag)
        ka = self.k_a.forward(x1, x2, diag=diag)
        ss = s1 * s2 if diag else s1.unsqueeze(-1) * s2.unsqueeze(-2)
        return ky + self.rho * ss * ka


def make_joint_kernel(m: int, D: int) -> ScaleKernel:
    return _scaled(JointKernel(m, D)).double()


def aug_outcome(Y: Tensor, D: int) -> Tensor:
    """Augmented point for an outcome comparison: (y, 0-padding, s=0)."""
    return torch.cat([Y, torch.zeros(*Y.shape[:-1], D + 1, dtype=Y.dtype)], -1)


def aug_design(Yhat: Tensor, X: Tensor) -> Tensor:
    """Augmented point for a design comparison: (h_hat(x), x, s=1)."""
    return torch.cat([Yhat, X, torch.ones(*X.shape[:-1], 1, dtype=X.dtype)], -1)


# ------------------------------------------------------------ outcome model
def fit_outcome_model(X: Tensor, Y: Tensor) -> SingleTaskGP:
    model = SingleTaskGP(X, Y, outcome_transform=Standardize(m=Y.shape[-1]))
    mll = ExactMarginalLogLikelihood(model.likelihood, model)
    _safe_fit(mll, pairwise=False)
    return freeze(model)


def h_mean(model: SingleTaskGP, X: Tensor) -> Tensor:
    """Posterior mean of h at X (..., q, D) -> (..., q, m); differentiable in X."""
    return model.posterior(X).mean


# ---------------------------------------------------------- pairwise models
class OffsetMean(Mean):
    """Fixed prior mean o(x) for a PairwiseGP (o = g_hat(h_hat(x)) in the
    two-phase method). Values at the training inputs are cached because the
    MAP solver and the MLL evaluate the mean there many times."""

    def __init__(self, fn):
        super().__init__()
        self.fn = fn
        self._cx = None
        self._cv = None

    def set_cache(self, x: Tensor) -> None:
        with torch.no_grad():
            self._cx, self._cv = x.detach().clone(), self.fn(x).detach().clone()

    def forward(self, x: Tensor) -> Tensor:
        if self._cx is not None and x.shape[-2:] == self._cx.shape and torch.equal(x, self._cx.expand_as(x)):
            return self._cv.expand(x.shape[:-1])
        return self.fn(x)


class OffsetLaplaceMLL(PairwiseLaplaceMarginalLogLikelihood):
    """Laplace evidence for a PairwiseGP with a non-zero prior mean.

    The stock BoTorch (0.18.1) implementation uses ``0.5 f^T K^{-1} f`` for
    the log-prior term, i.e. it ignores the prior mean. Here the term is
    ``0.5 (f - mu)^T K^{-1} (f - mu)``; with mu = 0 this is identical to the
    stock class."""

    def forward(self, post, comp):
        model, likelihood = self.model, self.likelihood
        if comp is not model.unconsolidated_comparisons:
            raise RuntimeError("Must train on training data")
        f_map = post.mean.squeeze(-1)
        mu = model._prior_mean(model.transform_inputs(model.datapoints))
        r = f_map - mu
        nll = -torch.sum(likelihood.log_p(utility=f_map, D=model.D), dim=-1)
        quad = 0.5 * (r.unsqueeze(-2) @ torch.cholesky_solve(r.unsqueeze(-1), model.covar_chol)).squeeze(-1).squeeze(-1)
        log_post = -(nll + quad).clamp(min=0)
        B = model.covar @ model.likelihood_hess
        B = B + torch.diag_embed(torch.ones(B.shape[:-1], dtype=B.dtype))
        mll = (-0.5 * torch.logdet(B) + log_post).sum()
        for _, module, prior, closure, _ in self.named_priors():
            mll = mll.add(prior.log_prob(closure(module)).sum())
        return mll


OFFSET_ABS_MAX = 500.0  # PairwiseLogitLikelihood returns NaN once |latent| reaches ~800 (notes/07, hazard 2)


def set_offset(model: PairwiseGP, fn) -> PairwiseGP:
    """Install (or replace) the offset prior mean of a PairwiseGP and redo the MAP.

    This is the ONLY supported way to change the offset. Assigning
    ``model.mean_module`` directly leaves the latent MAP of the old mean in
    place and gives a wrong posterior (notes/07, hazard 1).

    Requirements enforced here:
    * no input transform on the model: the mean module is called on
      TRANSFORMED inputs, so an offset written for raw designs would be
      evaluated on the wrong scale (hazard 3). All pmpbo pairwise models live
      on the unit cube / normalized outcomes and use no transform;
    * |offset| < OFFSET_ABS_MAX at the training points (logit-scale latent).
    """
    if getattr(model, "input_transform", None) is not None:
        raise ValueError("offset PairwiseGP must not have an input_transform (the mean would see transformed inputs)")
    mean = OffsetMean(fn)
    mean.set_cache(model.datapoints)
    if not bool(mean._cv.abs().max() < OFFSET_ABS_MAX):
        raise ValueError(f"offset out of the safe logit range: max |o| = {mean._cv.abs().max().item():.1f}")
    model.mean_module = mean
    with torch.no_grad():
        model._x0 = mean._cv.numpy().copy()  # warm-start the MAP at the offset
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        model._update(model.transform_inputs(model.datapoints))
    if hasattr(model, "_pm_alpha"):
        _prepare_mean_cache(model)
    return model


def freeze(model):
    for p in model.parameters():
        p.requires_grad_(False)
    return model.eval()


def _safe_fit(mll, pairwise: bool = True) -> None:
    """Hyperparameter fit that never raises.

    Pairwise models: one L-BFGS-B run of at most ``MAX_FIT_ITER`` iterations
    from the warm start (``fit_gpytorch_mll_scipy``). We deliberately bypass
    ``fit_gpytorch_mll``'s retry logic: it treats "iteration limit reached" as
    a failure, re-draws the hyperparameters from their priors up to 5 times
    and then raises, which is both slow and discards the warm start.
    Outcome GP: stock ``fit_gpytorch_mll``.
    Counters: FIT_FAILURES['count'] (exception; warm-start values restored),
    FIT_FAILURES['not_converged: <optimizer message>'] (values kept).
    """
    if pairwise and not isinstance(mll, OffsetLaplaceMLL):
        # the stock PairwiseLaplaceMarginalLogLikelihood ignores a non-zero prior mean: it runs
        # silently and roughly doubles the error of an offset model (notes/07). Never allow it.
        raise TypeError("pairwise models must be fitted with OffsetLaplaceMLL, not the stock Laplace MLL")
    state = {k: v.detach().clone() for k, v in mll.model.state_dict().items() if v is not None}
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            if pairwise:
                mll.train()
                res = fit_gpytorch_mll_scipy(mll, options={"maxiter": MAX_FIT_ITER})
                if res.status.name != "SUCCESS":  # e.g. iteration limit or abnormal line search; values are kept
                    key = "not_converged: " + str(res.message)[:60]
                    FIT_FAILURES[key] = FIT_FAILURES.get(key, 0) + 1
                bad = any(not torch.isfinite(p).all() for p in mll.model.parameters())
                if bad:
                    raise RuntimeError("non-finite hyperparameters")
            else:
                fit_gpytorch_mll(mll)
    except Exception:  # noqa: BLE001
        FIT_FAILURES["count"] += 1
        try:
            mll.model.load_state_dict(state, strict=False)
        except Exception:  # noqa: BLE001
            pass
    mll.eval()


def fit_pairwise(
    X: Tensor,
    comps: Tensor,
    covar_module: ScaleKernel | None = None,
    offset=None,
    prev: PairwiseGP | None = None,
    refit: bool = True,
) -> PairwiseGP:
    """Logit (Bradley-Terry) PairwiseGP.

    Args:
        X: n x dim points; comps: k x 2 long, ``comps[i] = (winner, loser)`` indices.
        covar_module: kernel (default ``make_kernel(dim)``).
        offset: optional callable x -> prior mean o(x). The latent function is
            then f = o + a with a ~ GP(0, k); ``pairwise_mean(model, x)`` is the
            posterior mean of f, and a_hat = that minus o(x).
        prev: previous fit of the same structure; its kernel hyperparameters
            are used as the starting point.
        refit: if False, keep the (warm-start, or default if ``prev`` is None)
            hyperparameters and only redo the MAP of the latent values.

    No input transform is supported (see ``set_offset``). Runs on CPU (the MAP
    solve is scipy ``fsolve``; GPU was never faster in our timings).
    """
    if covar_module is None:
        covar_module = make_kernel(X.shape[-1])
    if prev is not None:
        try:
            covar_module.load_state_dict(prev.covar_module.state_dict())
        except Exception:  # noqa: BLE001
            pass
    # review notes/12, item 1: a non-finite MAP (FloatingPointError) or PairwiseGP's consolidation of a near-duplicate
    # pair (RuntimeError) must not kill the run: retry once from default hyperparameters, then fall back to the
    # previous model (one comparison stale). Counted in FIT_FAILURES['map_failed'] / ['kept_previous_model'].
    def _build(cm):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            model = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood(), covar_module=cm)
            if offset is not None:
                set_offset(model, offset)
        if refit:
            _safe_fit(OffsetLaplaceMLL(model.likelihood, model))
        model = freeze(model)
        _prepare_mean_cache(model)
        return model

    try:
        return _build(covar_module)
    except (FloatingPointError, RuntimeError):
        FIT_FAILURES["map_failed"] = FIT_FAILURES.get("map_failed", 0) + 1
    try:
        bk = covar_module.base_kernel
        return _build(make_joint_kernel(bk.m, bk.D) if isinstance(bk, JointKernel) else make_kernel(X.shape[-1]))
    except (FloatingPointError, RuntimeError):
        if prev is None:
            raise
        FIT_FAILURES["kept_previous_model"] = FIT_FAILURES.get("kept_previous_model", 0) + 1
        return prev


def _prepare_mean_cache(model: PairwiseGP) -> None:
    with torch.no_grad(), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        Xt = model.datapoints
        model._update(Xt)  # MAP at the final hyperparameters
        if not bool(torch.isfinite(model.utility).all()):
            raise FloatingPointError("PairwiseGP MAP is not finite (latent values out of the logit range?)")
        resid = model.utility.detach() - model._prior_mean(Xt)
        model._pm_alpha = torch.cholesky_solve(resid.unsqueeze(-1), model.covar_chol.detach()).squeeze(-1)


def pairwise_mean(model: PairwiseGP, X: Tensor) -> Tensor:
    """Posterior mean of the latent utility at X (..., q, dim) -> (..., q).

    Same value as ``model.posterior(X).mean`` (tested), without building the
    q x q posterior covariance. Differentiable in X."""
    k = model.covar_module(X, model.datapoints).to_dense()
    return k @ model._pm_alpha + model._prior_mean(X)
