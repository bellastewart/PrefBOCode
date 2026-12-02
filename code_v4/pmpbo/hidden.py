"""Hidden functions: trade-off utilities g over normalized outcomes, and
unmeasured parts a over designs.

All g take ``Y`` of shape (..., m) with every outcome normalized to ~[0, 1]
and **larger is better** (see problems.py). Write ``l_j = 1 - y_j`` for the
normalized loss of outcome j. All functions are smooth (C-infinity) so that
they are compatible with the RKHS assumptions of the paper.

The algorithm never sees anything in this module; only the simulated human
(human.py) and the scorer (scoring.py) do.
"""
from __future__ import annotations

import math

import torch
from torch import Tensor


# --------------------------------------------------------------------------- g
def g_chebyshev(Y: Tensor, weights=None, tau: float = 0.05, rho: float = 0.05) -> Tensor:
    r"""Weighted, augmented, smoothed Chebyshev utility.

        g(y) = - [ tau * log sum_j exp(w_j l_j / tau)  +  rho * sum_j w_j l_j ],   l_j = 1 - y_j

    The log-sum-exp is a smooth upper bound of ``max_j w_j l_j`` (gap at most
    ``tau * log m``); the ``rho`` term is the usual augmentation that removes
    weakly Pareto-optimal maximizers. Defaults: uniform weights ``w_j = 1/m``,
    ``tau = 0.05``, ``rho = 0.05``.
    """
    m = Y.shape[-1]
    w = torch.full((m,), 1.0 / m, dtype=Y.dtype) if weights is None else torch.as_tensor(weights, dtype=Y.dtype)
    wl = w * (1.0 - Y)
    return -(tau * torch.logsumexp(wl / tau, dim=-1) + rho * wl.sum(-1))


def g_target_then_min(Y: Tensor, targets=None, kappa: float = 5.0, tau: float = 0.05) -> Tensor:
    r"""Target-then-minimize ("meet the thresholds, then optimize outcome 0").

        g(y) = y_0 - kappa * sum_{j>=1} tau * softplus((t_j - y_j) / tau)

    Outcome 0 is the quantity optimized once the others are acceptable;
    outcome j >= 1 is penalized (slope ``kappa``) when it falls below its
    target ``t_j``; ``tau * softplus(./tau)`` is a smooth hinge. Defaults:
    ``t_j = 0.6``, ``kappa = 5``, ``tau = 0.05``.
    """
    m = Y.shape[-1]
    t = torch.full((m - 1,), 0.6, dtype=Y.dtype) if targets is None else torch.as_tensor(targets, dtype=Y.dtype)
    short = tau * torch.nn.functional.softplus((t - Y[..., 1:]) / tau)
    return Y[..., 0] - kappa * short.sum(-1)


def g_priority(Y: Tensor, thresholds=None, tau: float = 0.1) -> Tensor:
    r"""Priority-ordered smooth (soft lexicographic) utility.

        g(y) = sum_j 2^{-j} * G_j(y) * y_j,   G_0 = 1,   G_j = prod_{k<j} sigmoid((y_k - t_k) / tau)

    Outcome 0 has top priority; outcome j only starts to count once every
    higher-priority outcome k < j has passed its threshold ``t_k`` (smooth
    gate of width ``tau``). Defaults: ``t_k = 0.5``, ``tau = 0.1``.
    """
    m = Y.shape[-1]
    t = torch.full((m,), 0.5, dtype=Y.dtype) if thresholds is None else torch.as_tensor(thresholds, dtype=Y.dtype)
    gates = torch.sigmoid((Y - t) / tau)
    out = Y[..., 0].clone()
    G = torch.ones_like(out)
    for j in range(1, m):
        G = G * gates[..., j - 1]
        out = out + (0.5**j) * G * Y[..., j]
    return out


G_FUNCS = {"chebyshev": g_chebyshev, "target_then_min": g_target_then_min, "priority": g_priority}


# --------------------------------------------------------------------------- a
def a_held_back(y_held: Tensor) -> Tensor:
    r"""Held-back objective: ``a_raw(x) = y_held(x)``, the normalized (larger is
    better) BOCoDe output that was removed from h. Revealed to the algorithm
    only through design comparisons."""
    return y_held


def a_standard_sizes(X: Tensor, coords, K: int = 2) -> Tensor:
    r"""Synthetic low-dimensional manufacturability proxy ("closeness to
    standard sizes").

        a_raw(x) = - (1 / d_a) * sum_{i in S} sin^2(pi * K * x_i)

    S = ``coords`` (d_a design coordinates, unit-cube scale). Each coordinate
    has K + 1 "standard sizes" at x_i = k / K, k = 0..K, where the penalty is
    zero; the penalty is a smooth periodic function peaking (value 1) midway
    between standard sizes. a_raw is in [-1, 0] and depends on d_a variables
    only.
    """
    idx = torch.as_tensor(list(coords), dtype=torch.long)
    return -(torch.sin(math.pi * K * X[..., idx]) ** 2).mean(-1)


def a_bump(X: Tensor, coords, center=None) -> Tensor:
    r"""Synthetic unmeasured part with an INTERIOR optimum on d_a design coordinates (v2, for the regime map and for
    tasks whose optimum is not on the cube boundary):

        a_raw(x) = - (1 / d_a) * sum_{k, i = S[k]} (x_i - c_k)^2,   c_k = 0.3 (k even), 0.7 (k odd)

    S = ``coords``. Smooth, concave, maximal (0) at the interior point c, and independent of every other variable."""
    idx = torch.as_tensor(list(coords), dtype=torch.long)
    c = torch.tensor([0.3 if k % 2 == 0 else 0.7 for k in range(len(idx))] if center is None else list(center), dtype=X.dtype)
    if len(c) != len(idx):
        raise ValueError("a_center needs one value per a_coord")
    return -((X[..., idx] - c) ** 2).mean(-1)


def lambda_scale(std_g: float, std_a: float) -> float:
    r"""Scaling constant c_a so that, with ``a(x) = lambda * c_a * a_raw(x)``,
    lambda = 1 means ``std(a) == std(g o h)`` over the fixed Sobol sample:
    ``c_a = std(g o h) / std(a_raw)``."""
    return std_g / std_a if std_a > 0 else 0.0
