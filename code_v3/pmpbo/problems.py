"""BOCoDe problem wrapper with explicit conventions.

Conventions (read these before using any number from this module)
------------------------------------------------------------------
* Designs: the algorithm always works in the unit cube ``[0, 1]^D``. The first
  ``d_native`` coordinates are mapped affinely onto the BOCoDe bounds; any
  further coordinates (``pad_d > d_native``) are *inactive padding* and are
  ignored by every hidden function.
* Sign: BOCoDe *maximizes*. For RE/CRE/MODAct problems, whose published
  objectives are minimized, ``bocode`` returns ``-f_published``. We keep the
  BOCoDe sign, so for every outcome **larger is better**.
* Outcome normalization: ``y_j = (f_j - lo_j) / (hi_j - lo_j)`` with
  ``lo_j, hi_j`` the 0.5th and 99.5th percentiles of ``f_j`` over a fixed-seed
  scrambled Sobol sample of the native design space
  (``RANGE_N`` points, seed ``RANGE_SEED``). Percentiles instead of min/max
  keep heavy-tailed outputs (e.g. the constraint-violation objective of RE32)
  from squeezing the bulk of the designs into a sliver of ``[0, 1]``. Values
  are NOT clipped, so ``y`` can leave ``[0, 1]`` slightly in the tails.
  Ranges are cached in ``data/outcome_ranges.json``.
* Precision: the RE implementations in bocode 1.0.1 allocate their output
  with ``torch.zeros`` in the DEFAULT dtype, so with torch's float32 default
  the objectives are silently rounded to single precision. ``pmpbo/__init__``
  therefore sets the default dtype to float64 (process-wide).
* Constraints (v3, notes/16): BOCoDe returns ``c(x)`` with ``c_j(x) <= 0`` =
  satisfied. They are ignored unless the task is ``constrained``; then
  ``constraints`` returns ``c_j / scale_j`` (scale_j = 0.5th..99.5th percentile
  range of c_j over the fixed Sobol sample, cached in
  ``data/constraint_scales.json``) and a design is feasible iff every
  normalised constraint is <= ``FEAS_TOL``.
* Held-back objective: ``held_back=j`` removes output ``j`` from the measured
  outcome vector ``h`` and exposes it as ``held_back_value`` (used as the
  unmeasured part ``a``).
"""
from __future__ import annotations

import json
import os
import warnings
from pathlib import Path

import numpy as np
import torch
from torch import Tensor
from torch.quasirandom import SobolEngine

from .util import locked_json_update, read_json

DATA_DIR = Path(__file__).parent / "data"
RANGE_FILE = DATA_DIR / "outcome_ranges.json"
RANGE_SEED = 20261130
RANGE_N = 2**16
# Problems whose evaluation does not vectorize / is slow get a smaller sample.
RANGE_N_OVERRIDE = {"CTS1": 2**11}
# Problems that are known-bad for this study (see notes/03_infrastructure.md).
AVOID = {
    "RE91": "stochastic (breaks exact regret)",
    "RE36": "piecewise constant",
    "CRE25": "piecewise constant",
}
SUPPORTED = ["RE37", "RE32", "RE33", "RE34", "RE41", "CTS1"]
CON_FILE = DATA_DIR / "constraint_scales.json"
FEAS_TOL = 1e-6  # tolerance on normalised constraints (the constrained optimum sits ON the boundary)

os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")


def sobol(n: int, d: int, seed: int) -> Tensor:
    """Scrambled Sobol sample in [0,1]^d, float64."""
    return SobolEngine(d, scramble=True, seed=seed).draw(n, dtype=torch.double)


class BocodeProblem:
    """Thin wrapper around one BOCoDe problem (native dimension, all outputs)."""

    def __init__(self, name: str, allow_avoided: bool = False):
        if name in AVOID and not allow_avoided:
            raise ValueError(f"{name} is on the avoid list: {AVOID[name]}")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            import bocode

            self._prob = bocode.get_problem(name)()
        self.name = name
        b = self._prob.torch_bounds.to(torch.double)
        self.lb, self.ub = b[:, 0].clone(), b[:, 1].clone()
        self.d = b.shape[0]
        self._differentiable: bool | None = None
        lo, hi = self._load_or_estimate_ranges()
        self.out_lo, self.out_hi = lo, hi
        self.m_total = lo.numel()

    # ------------------------------------------------------------------ raw
    def raw(self, x01: Tensor) -> Tensor:
        """BOCoDe outputs (larger is better) at unit-cube designs ``x01`` (..., d)."""
        shape = x01.shape[:-1]
        X = self.lb + (self.ub - self.lb) * x01.reshape(-1, self.d).to(torch.double)
        if self.differentiable or not X.requires_grad:
            vals, _ = self._prob.evaluate(X)
        else:
            vals, _ = self._prob.evaluate(X.detach())
        return vals.to(torch.double).reshape(*shape, -1)

    def raw_all(self, x01: Tensor) -> tuple[Tensor, Tensor]:
        """(objectives, constraints) of BOCoDe at unit-cube designs; constraints: c_j <= 0 = satisfied."""
        shape = x01.shape[:-1]
        X = self.lb + (self.ub - self.lb) * x01.reshape(-1, self.d).to(torch.double)
        if not self.differentiable and X.requires_grad:
            X = X.detach()
        vals, cons = self._prob.evaluate(X)
        return vals.to(torch.double).reshape(*shape, -1), cons.to(torch.double).reshape(*shape, -1)

    def constraints(self, x01: Tensor) -> Tensor:
        """Normalised constraints c_j(x) / scale_j, shape (..., k); <= FEAS_TOL = satisfied."""
        return self.raw_all(x01)[1] / self.con_scale

    @property
    def con_scale(self) -> Tensor:
        if getattr(self, "_con_scale", None) is None:
            cache = read_json(CON_FILE)
            if self.name not in cache:
                X = sobol(RANGE_N_OVERRIDE.get(self.name, RANGE_N), self.d, RANGE_SEED)
                with torch.no_grad():
                    C = torch.cat([self.raw_all(c)[1] for c in X.split(4096)])
                if C.shape[-1] == 0:
                    raise ValueError(f"{self.name} has no constraints")
                if not torch.isfinite(C).all():
                    raise RuntimeError(f"{self.name}: non-finite constraints in the range sample")
                q = torch.quantile(C, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
                entry = {"scale": (q[1] - q[0]).clamp_min(1e-12).tolist(), "feasible_fraction": float((C <= 0).all(-1).double().mean()),
                         "satisfied_fraction_per_constraint": (C <= 0).double().mean(0).tolist(), "n_sobol": len(X), "seed": RANGE_SEED,
                         "rule": "scale_j = 99.5th - 0.5th percentile of c_j; c_j <= 0 = satisfied (BOCoDe convention)"}
                cache = locked_json_update(CON_FILE, {self.name: entry})
            self._con_scale = torch.tensor(cache[self.name]["scale"], dtype=torch.double)
        return self._con_scale

    @property
    def differentiable(self) -> bool:
        """Whether autograd passes through ``bocode``'s ``evaluate``."""
        if self._differentiable is None:
            x = torch.full((1, self.d), 0.37, dtype=torch.double, requires_grad=True)
            try:
                with torch.enable_grad():  # this property may first be touched inside a no_grad block
                    X = self.lb + (self.ub - self.lb) * x
                    v, _ = self._prob.evaluate(X)
                    v.sum().backward()
                self._differentiable = x.grad is not None and bool(torch.isfinite(x.grad).all())
            except Exception:  # noqa: BLE001  (numpy inside, in-place ops, ...)
                self._differentiable = False
        return self._differentiable

    # ----------------------------------------------------------- normalized
    def outcomes(self, x01: Tensor) -> Tensor:
        """All outputs, normalized to ~[0, 1], larger is better. Shape (..., m_total)."""
        return (self.raw(x01) - self.out_lo) / (self.out_hi - self.out_lo)

    def _load_or_estimate_ranges(self) -> tuple[Tensor, Tensor]:
        cache = read_json(RANGE_FILE)
        if self.name not in cache:
            n = RANGE_N_OVERRIDE.get(self.name, RANGE_N)
            X = sobol(n, self.d, RANGE_SEED)
            with torch.no_grad():
                F = torch.cat([self.raw(c) for c in X.split(4096)])
            if not torch.isfinite(F).all():
                raise RuntimeError(f"{self.name}: non-finite outputs in the range sample")
            q = torch.quantile(F, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
            entry = {
                "lo": q[0].tolist(),
                "hi": q[1].tolist(),
                "min": F.min(0).values.tolist(),
                "max": F.max(0).values.tolist(),
                "n_sobol": n,
                "seed": RANGE_SEED,
                "rule": "0.5th / 99.5th percentile of BOCoDe outputs (maximization sign)",
                "d": self.d,
            }
            cache = locked_json_update(RANGE_FILE, {self.name: entry})
        e = cache[self.name]
        return torch.tensor(e["lo"], dtype=torch.double), torch.tensor(e["hi"], dtype=torch.double)


_PROBLEM_CACHE: dict[str, BocodeProblem] = {}


def get_problem(name: str) -> BocodeProblem:
    if name not in _PROBLEM_CACHE:
        _PROBLEM_CACHE[name] = BocodeProblem(name)
    return _PROBLEM_CACHE[name]


def split_outcomes(Y_all: Tensor, held_back: int | None) -> tuple[Tensor, Tensor | None]:
    """Split all normalized outputs into (measured h, held-back output or None)."""
    if held_back is None:
        return Y_all, None
    m = Y_all.shape[-1]
    hb = held_back % m
    keep = [j for j in range(m) if j != hb]
    return Y_all[..., keep], Y_all[..., hb]


def dump_ranges() -> str:
    return json.dumps(read_json(RANGE_FILE), indent=1)


__all__ = ["BocodeProblem", "get_problem", "split_outcomes", "sobol", "SUPPORTED", "AVOID", "np"]
