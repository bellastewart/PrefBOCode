"""BIKE: bicycle frame design from BikeBench (commit 0198754f), d = 48, a partially measurable task (drivers/bike/PLAN.md).

Task-side only: no method reads this module. Interface as ``problems.BocodeProblem`` / ``eng_problems._Base``:
``name, d, lb, ub, m_total, out_lo, out_hi, raw(x01), outcomes(x01), differentiable``.

* Evaluator: a TorchScript module exported from BikeBench's own evaluators (structural MLP, usability MLP, frame-validity
  MLP, 31 geometric checks) in BikeBench's env, verified bit-identical to BikeBench on 2,000 designs and loaded here
  WITHOUT importing BikeBench (sha256 checked before first use). Input: z float32 (n, 48), physical units; output
  (n, 39): 0 mass, 1 planar / 2 transverse / 3 eccentric compliance, 4 planar / 5 eccentric safety-factor constraint
  (1 - SF, feasible iff <= 0), 6 usability score (lower = more usable), 7 validity (<= 0 valid), 8..38 geometric checks.
  Everything except the 48 continuous variables is fixed at reference bike 1709 (bike_spec.json).
* Design: x01 in [0,1]^48 maps linearly onto the box lb..ub = ref -/+ BOX_W (q99 - q01), clipped to [q01, q99].
  x0, x1, x2 = Saddle height, Stack, CS textfield (the usability inputs).
* Raw outputs (larger is better; m_total = 6, the last is held back as a; PLAN.md Part D amendment):
    y0 = -mass, y1 = -planar compliance, y2 = -transverse compliance, y3 = -KS_rho(c_planar, c_eccentric),
    y4 = -sum_i GEOM_TAU * softplus((c_i / sd_i) / GEOM_TAU) over the 31 geometric checks (c_i > 0 = violated; sd_i =
         sd of c_i over the fixed Sobol range sample in this box, stored with the ranges; checks with sd_i = 0 are
         constant in the box and left out), y5 = -usability score.
  Normalisation: the package's percentile rule (0.5th / 99.5th percentile over the fixed Sobol range sample).
* Precision: the module computes in float32; x is cast inside autograd, so gradients flow (exact autograd of the MLPs).
"""
from __future__ import annotations

import hashlib
import json

import torch
from torch import Tensor

from .eng_problems import _Base
from .problems import RANGE_FILE, RANGE_N, RANGE_SEED, sobol
from .util import locked_json_update, read_json

EXPORT_DIR = "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/export"
MODULE_FILE = EXPORT_DIR + "/bike_f.pt"
MODULE_SHA256 = "f7b09c999e66aa1fb346a9bfaec5fa9e89b9d13e946d0780ef92260a6bb396ce"
SPEC_FILE = EXPORT_DIR + "/bike_spec.json"
SPEC_SHA256 = "8aa90943d826d7c86b1f78c9fec01eb5f33cdb8a12b31803fc6d52a7dcaacda2"
BOX_W = 0.10  # PLAN.md Part D amendment (fixed; Part B rule gave 0.05, whose screening failed on the corner check)
GEOM_TAU = 0.05
AMENDMENT = "D"
KS_RHO = 50.0  # as MOPTA08 / the trusses; c = 1 - SF is O(1), so KS - max(c) <= log(2) / 50

_MOD = None


def _sha(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def _module():
    global _MOD
    if _MOD is None:
        if _sha(MODULE_FILE) != MODULE_SHA256:
            raise RuntimeError("BIKE: exported module checksum mismatch")
        m = torch.jit.load(MODULE_FILE, map_location="cpu")
        m.eval()
        _MOD = m
    return _MOD


class Bike(_Base):
    name = "BIKE"
    differentiable = True

    def __init__(self):
        if _sha(SPEC_FILE) != SPEC_SHA256:
            raise RuntimeError("BIKE: spec checksum mismatch")
        spec = json.load(open(SPEC_FILE))
        q01, q99, ref = (torch.tensor(spec[k], dtype=torch.double) for k in ("q01", "q99", "ref_values"))
        self.d, self.m_total = len(ref), 6
        assert self.d == 48 and spec["variables"][:3] == ["Saddle height", "Stack", "CS textfield"]
        self.variables = spec["variables"]
        self.lb = torch.maximum(q01, ref - BOX_W * (q99 - q01))
        self.ub = torch.minimum(q99, ref + BOX_W * (q99 - q01))
        self.out_lo, self.out_hi = self._ranges()

    def module_outputs(self, x01: Tensor) -> Tensor:
        """(..., 48) designs in [0,1] -> (..., 39) BikeBench outputs (float64 view of the float32 module output)."""
        shape = x01.shape[:-1]
        Z = self._x(x01.reshape(-1, self.d).clamp(0.0, 1.0))
        Y = _module()(Z.float()).double()
        return Y.reshape(*shape, -1)

    def from_module(self, Y: Tensor) -> Tensor:
        """(..., 39) module outputs -> (..., 6) raw outcomes (larger is better)."""
        C = Y[..., 4:6]
        mx = C.max(-1, keepdim=True).values
        ks = (mx + torch.log(torch.exp(KS_RHO * (C - mx)).sum(-1, keepdim=True)) / KS_RHO).squeeze(-1)
        G = Y[..., 8:][..., self.geom_keep] / self.geom_sd[self.geom_keep]
        viol = (GEOM_TAU * torch.nn.functional.softplus(G / GEOM_TAU)).sum(-1)
        return torch.stack([-Y[..., 0], -Y[..., 1], -Y[..., 2], -ks, -viol, -Y[..., 6]], -1)

    def raw(self, x01: Tensor) -> Tensor:
        return self.from_module(self.module_outputs(x01))

    def _set_geom(self, sd) -> None:
        self.geom_sd = torch.as_tensor(sd, dtype=torch.double)
        self.geom_keep = self.geom_sd > 0

    def _ranges(self):
        cache = read_json(RANGE_FILE)
        if self.name not in cache:
            X = sobol(RANGE_N, self.d, RANGE_SEED)
            with torch.no_grad():
                Ym = torch.cat([self.module_outputs(c) for c in X.split(8192)])
            G = Ym[:, 8:]
            sd = G.std(0)
            const = (sd == 0).nonzero().flatten().tolist()
            if const and bool((G[:, const] > 0).any()):
                raise RuntimeError(f"BIKE: geometric checks {const} are constant AND violated in the box")
            self._set_geom(sd)
            with torch.no_grad():
                F = self.from_module(Ym)
            q = torch.quantile(F, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
            entry = {"lo": q[0].tolist(), "hi": q[1].tolist(), "min": F.min(0).values.tolist(), "max": F.max(0).values.tolist(),
                     "n_sobol": RANGE_N, "seed": RANGE_SEED, "d": self.d,
                     "rule": "0.5th / 99.5th percentile (bike_problem raw outcomes: -mass, -planar, -transverse, -KS(1-SF), "
                             "-geometric violation, -usability)",
                     "ks_rho": KS_RHO, "geom_tau": GEOM_TAU, "geom_sd": sd.tolist(), "geom_constant_excluded": const,
                     "geom_constant_values": [float(G[0, j]) for j in const], "box_w": BOX_W, "amendment": AMENDMENT,
                     "module_sha256": MODULE_SHA256}
            cache = locked_json_update(RANGE_FILE, {self.name: entry})
        e = cache[self.name]
        if e.get("box_w") != BOX_W or e.get("amendment") != AMENDMENT or e.get("module_sha256") != MODULE_SHA256:
            raise RuntimeError("BIKE: stale outcome-range cache entry (box / amendment / module mismatch)")
        self._set_geom(e["geom_sd"])
        return torch.tensor(e["lo"], dtype=torch.double), torch.tensor(e["hi"], dtype=torch.double)
