"""A Task = BOCoDe problem + hidden g + hidden a + lambda + padding + human noise.

    U(x) = g(h(x)) + lambda * c_a * a_raw(x)

* ``h``: measured outcomes (normalized, larger is better).
* ``c_a = std(g o h) / std(a_raw)`` over a fixed Sobol sample (hidden.lambda_scale).
* Bradley-Terry noise scale ``s`` (see ``_noise_scale``).

All statistics (std's, c_a, s) are computed on the NATIVE design space with a
fixed-seed Sobol sample and never depend on lambda or on padding, so the
simulated human is the same person across the lambda and dimension sweeps.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np
import torch
from torch import Tensor

from . import hidden
from .problems import get_problem, sobol, split_outcomes
from .util import locked_json_update, read_json

STATS_FILE = Path(__file__).parent / "data" / "task_stats.json"
STATS_SEED = 20261201
STATS_N = 2**14
STATS_N_OVERRIDE = {"CTS1": 2**10}


@dataclass(frozen=True)
class TaskConfig:
    problem: str = "RE37"
    g: str = "chebyshev"
    g_params: dict = field(default_factory=dict)
    a: str = "held_back"  # "held_back" | "synthetic" | "none"
    held_back: int | None = -1  # output index removed from h (None: keep all outputs in h)
    a_coords: tuple = (0, 1)  # synthetic a: design coordinates it depends on (native dims)
    a_K: int = 2  # synthetic a: number of intervals between standard sizes
    lam: float = 1.0
    pad_d: int | None = None  # total design dimension after padding (None: native)
    sim_noise: float = 0.0  # std of Gaussian simulation noise on normalized outcomes
    target_err: float = 0.2  # Bradley-Terry noise rule, see Task._noise_scale
    tie_nu: float = 0.0  # robustness: Davidson tie parameter (0 = no ties)
    flip_prob: float = 0.0  # robustness: extra label-flip probability

    def __post_init__(self):
        if self.a == "synthetic" and self.held_back == -1:
            object.__setattr__(self, "held_back", None)  # synthetic a: all outputs measured by default
        if self.a == "held_back" and self.held_back is None:
            raise ValueError("a='held_back' needs a held_back output index")
        object.__setattr__(self, "a_coords", tuple(self.a_coords))

    def to_dict(self) -> dict:
        d = asdict(self)
        d["a_coords"] = list(self.a_coords)
        return d

    def hidden_key(self) -> str:
        """Identifies everything except lambda, padding and human-robustness options."""
        d = {k: v for k, v in self.to_dict().items() if k in ("problem", "g", "g_params", "a", "held_back", "a_coords", "a_K", "target_err")}
        return json.dumps(d, sort_keys=True)

    def key(self) -> str:
        """Identifies the true utility U (hidden functions + lambda + padding)."""
        return self.hidden_key() + f"|lam={self.lam:g}|pad={self.pad_d}"

    def short(self) -> str:
        h = hashlib.md5(self.key().encode()).hexdigest()[:6]
        return f"{self.problem}_{self.g}_{self.a}_lam{self.lam:g}_d{self.pad_d or 'nat'}_{h}"


class Task:
    def __init__(self, cfg: TaskConfig):
        self.cfg = cfg
        self.prob = get_problem(cfg.problem)
        self.d_native = self.prob.d
        self.D = cfg.pad_d if cfg.pad_d is not None else self.d_native
        if self.D < self.d_native:
            raise ValueError("pad_d must be >= native dimension")
        if cfg.a == "synthetic" and max(cfg.a_coords) >= self.d_native:
            raise ValueError("synthetic a must depend on native coordinates")
        self._g = hidden.G_FUNCS[cfg.g]
        self.m = self.prob.m_total - (0 if cfg.held_back is None else 1)
        if self.m < 1:
            raise ValueError("no measured outcomes left")
        st = self._stats()
        self.std_g, self.std_a, self.c_a, self.s = st["std_g"], st["std_a"], st["c_a"], st["s"]
        self.stats = st

    # ------------------------------------------------------------ functions
    def _native(self, X: Tensor) -> Tensor:
        if X.shape[-1] != self.D:
            raise ValueError(f"expected designs of dimension {self.D}, got {X.shape[-1]}")
        return X[..., : self.d_native]

    def _h_araw(self, Xn: Tensor) -> tuple[Tensor, Tensor]:
        Yall = self.prob.outcomes(Xn)
        h, held = split_outcomes(Yall, self.cfg.held_back)
        if self.cfg.a == "held_back":
            a_raw = hidden.a_held_back(held)
        elif self.cfg.a == "synthetic":
            a_raw = hidden.a_standard_sizes(Xn, self.cfg.a_coords, self.cfg.a_K)
        else:
            a_raw = torch.zeros(Xn.shape[:-1], dtype=torch.double)
        return h, a_raw

    def h(self, X: Tensor) -> Tensor:
        """Noise-free measured outcomes, (..., m)."""
        return self._h_araw(self._native(X))[0]

    def g(self, Y: Tensor) -> Tensor:
        return self._g(Y, **self.cfg.g_params)

    def a(self, X: Tensor) -> Tensor:
        """Scaled unmeasured part lambda * c_a * a_raw(x)."""
        return self.cfg.lam * self.c_a * self._h_araw(self._native(X))[1]

    def U(self, X: Tensor) -> Tensor:
        h, a_raw = self._h_araw(self._native(X))
        return self.g(h) + self.cfg.lam * self.c_a * a_raw

    def simulate(self, X: Tensor, rng: np.random.Generator) -> Tensor:
        """Simulation query: h(x) + N(0, sim_noise^2) per normalized outcome."""
        with torch.no_grad():
            Y = self.h(X)
        if self.cfg.sim_noise > 0:
            Y = Y + self.cfg.sim_noise * torch.as_tensor(rng.standard_normal(tuple(Y.shape)), dtype=Y.dtype)
        return Y

    # ----------------------------------------------------------------- stats
    def _stats(self) -> dict:
        key = self.cfg.hidden_key()
        cache = read_json(STATS_FILE)
        if key not in cache:
            n = STATS_N_OVERRIDE.get(self.cfg.problem, STATS_N)
            X = sobol(n, self.d_native, STATS_SEED)
            with torch.no_grad():
                h, a_raw = self._h_araw(X)
                gh = self.g(h)
            std_g, std_a = gh.std().item(), a_raw.std().item()
            s, err_all = self._noise_scale(gh)
            entry = {
                "std_g": std_g,
                "std_a": std_a,
                "c_a": hidden.lambda_scale(std_g, std_a),
                "s": s,
                "bt_error_random_pairs": err_all,
                "g_range": [gh.min().item(), gh.max().item()],
                "n_sobol": n,
                "seed": STATS_SEED,
            }
            cache = locked_json_update(STATS_FILE, {key: entry})
        return cache[key]

    def _noise_scale(self, gh: Tensor) -> tuple[float, float]:
        r"""Bradley-Terry noise scale rule.

        s is the value for which a Bradley-Terry human, asked to compare two
        designs drawn at random from the best 10% of the Sobol sample (ranked
        by g(h(x))), picks the worse one with probability ``target_err``
        (default 0.2) on average:

            mean_{pairs in top 10%} sigmoid(-|g(h(x)) - g(h(x'))| / s) = target_err

        solved by bisection over all pairs of the top-10% points. The same s
        is used for outcome and design comparisons and for every lambda and
        padding. Returns (s, resulting mean error over random pairs of the
        whole sample).
        """
        top = gh.sort(descending=True).values[: max(8, gh.numel() // 10)]
        i, j = torch.triu_indices(len(top), len(top), 1)
        diff = (top[i] - top[j]).abs()

        def err(s):
            return torch.sigmoid(-diff / s).mean().item()

        lo, hi = 1e-6, 1e3
        for _ in range(80):
            mid = (lo * hi) ** 0.5
            lo, hi = (lo, mid) if err(mid) > self.cfg.target_err else (mid, hi)
        s = (lo * hi) ** 0.5
        gen = torch.Generator().manual_seed(0)
        p = torch.randperm(gh.numel(), generator=gen)
        err_all = torch.sigmoid(-(gh - gh[p]).abs() / s).mean().item()
        return s, err_all
