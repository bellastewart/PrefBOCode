"""MOPTA08 vehicle design (Jones 2008; BOCoDe ``MOPTA08Car``), d = 124, as a partially measurable task (notes/68a).

Task-side only: no method reads this module. Interface as ``problems.BocodeProblem`` / ``eng_problems._Base``:
``name, d, lb, ub, m_total, out_lo, out_hi, raw(x01), outcomes(x01), differentiable``.

* Simulator: BOCoDe's precompiled binary, run in isolation by ``mopta08_bin`` (checksum, private temp dirs, no network).
  Designs are BOCoDe's: x in [0, 1]^124 (the benchmark's own normalised variables), so lb = 0, ub = 1.
* Measured outcomes h (larger is better; m = 3; definitions and engineering reasons in notes/68a §2):
    y_0 = -mass,
    y_1 = -KS_rho(c_1..c_68)         (smooth worst-constraint value; rho = KS_RHO; feasible iff max_i c_i <= 0),
    y_2 = -sum_i tau * softplus(c_i / tau)   (smoothed total constraint violation; tau = VIOL_TAU).
  Normalisation: the package's percentile rule (0.5th / 99.5th percentile over the fixed Sobol range sample).
* Gradients: the binary has none. ``raw`` is a torch autograd Function whose backward is a forward-difference Jacobian
  (step FD_STEP, backward difference at the upper bound) of all 69 outputs, its 124 perturbed designs evaluated as one
  batch (in parallel when PMPBO_MOPTA_WORKERS > 1). Used only by the package optimiser / screening (method-free); no
  method asks for gradients of h. The outputs are smooth to FD steps 1e-1 .. 1e-8 and printed with 16+ digits
  (notes/68a §1), so FD_STEP = 1e-6 gives ~1e-6 relative gradient error.
"""
from __future__ import annotations

import numpy as np
import torch
from torch import Tensor

from . import mopta08_bin as MB
from .problems import RANGE_FILE, RANGE_N, RANGE_SEED, sobol
from .util import locked_json_update, read_json

KS_RHO = 50.0  # as the trusses (eng_problems.KS_RHO); here KS - max(c) <= 0.03 over the range sample (notes/68a §2)
VIOL_TAU = 0.05
FD_STEP = 1e-6


class _MoptaFn(torch.autograd.Function):
    @staticmethod
    def forward(ctx, X: Tensor) -> Tensor:  # X (n, 124) -> (n, 69) raw binary outputs
        X = X.detach().to(torch.double)
        if ctx.needs_input_grad[0] and X.shape[0] <= 8:  # optimiser call: evaluate x and its FD stencil in one batch
            MB.evaluate(torch.cat([X, _stencil(X).reshape(-1, X.shape[1])]).numpy())  # fills the memo; backward reuses it
        Y = torch.from_numpy(MB.evaluate(X.numpy())).to(torch.double)
        ctx.save_for_backward(X.detach(), Y)
        return Y

    @staticmethod
    def backward(ctx, G: Tensor) -> Tensor:
        X, Y = ctx.saved_tensors
        n, d = X.shape
        sgn = torch.where(X + FD_STEP <= 1.0, 1.0, -1.0).to(torch.double)  # (n, d)
        Yp = torch.from_numpy(MB.evaluate(_stencil(X).reshape(-1, d).numpy())).to(torch.double).reshape(n, d, -1)
        J = (Yp - Y.unsqueeze(1)) / (sgn * FD_STEP).unsqueeze(-1)  # (n, d, 69): dY_k / dx_j
        return torch.einsum("njk,nk->nj", J, G)


def _stencil(X: Tensor) -> Tensor:
    """(n, d) -> (n, d, d): x + sgn_j * FD_STEP * e_j (backward step where x_j + FD_STEP > 1)."""
    n, d = X.shape
    sgn = torch.where(X + FD_STEP <= 1.0, 1.0, -1.0).to(torch.double)
    Xp = X.unsqueeze(1).repeat(1, d, 1)
    idx = torch.arange(d)
    Xp[:, idx, idx] = X + sgn * FD_STEP
    return Xp


class Mopta08:
    name = "MOPTA08"
    differentiable = True  # finite-difference autograd (see module docstring)

    def __init__(self):
        self.d, self.m_total = MB.D, 3
        self.lb, self.ub = torch.zeros(self.d, dtype=torch.double), torch.ones(self.d, dtype=torch.double)
        self.out_lo, self.out_hi = self._ranges()

    @staticmethod
    def from_binary(Y69: Tensor) -> Tensor:
        """(..., 69) binary outputs -> (..., 3) raw outcomes (larger is better)."""
        mass, C = Y69[..., 0], Y69[..., 1:]
        mx = C.max(-1, keepdim=True).values
        ks = (mx + torch.log(torch.exp(KS_RHO * (C - mx)).sum(-1, keepdim=True)) / KS_RHO).squeeze(-1)
        viol = (VIOL_TAU * torch.nn.functional.softplus(C / VIOL_TAU)).sum(-1)
        return torch.stack([-mass, -ks, -viol], -1)

    def binary(self, x01: Tensor) -> Tensor:
        shape = x01.shape[:-1]
        X = x01.reshape(-1, self.d).to(torch.double).clamp(0.0, 1.0)
        Y = _MoptaFn.apply(X)
        return Y.reshape(*shape, -1)

    def raw(self, x01: Tensor) -> Tensor:
        return self.from_binary(self.binary(x01))

    def outcomes(self, x01: Tensor) -> Tensor:
        return (self.raw(x01) - self.out_lo) / (self.out_hi - self.out_lo)

    def _ranges(self):
        cache = read_json(RANGE_FILE)
        if self.name not in cache:
            X = sobol(RANGE_N, self.d, RANGE_SEED)
            with torch.no_grad():
                F = torch.cat([self.raw(c) for c in X.split(8192)])
            q = torch.quantile(F, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
            entry = {"lo": q[0].tolist(), "hi": q[1].tolist(), "min": F.min(0).values.tolist(), "max": F.max(0).values.tolist(),
                     "n_sobol": RANGE_N, "seed": RANGE_SEED, "d": self.d,
                     "rule": "0.5th / 99.5th percentile (mopta08_problem raw outcomes: -mass, -KS(c), -smoothed violation)",
                     "ks_rho": KS_RHO, "viol_tau": VIOL_TAU}
            cache = locked_json_update(RANGE_FILE, {self.name: entry})
        e = cache[self.name]
        return torch.tensor(e["lo"], dtype=torch.double), torch.tensor(e["hi"], dtype=torch.double)
