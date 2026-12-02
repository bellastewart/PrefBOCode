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
    a: str = "held_back"  # "held_back" | "synthetic" | "bump" (interior optimum on a_coords; h keeps `held_back` removed) | "none"
    held_back: int | None = -1  # output index removed from h (None: keep all outputs in h)
    a_coords: tuple = (0, 1)  # synthetic a: design coordinates it depends on (native dims)
    a_K: int = 2  # synthetic a: number of intervals between standard sizes
    lam: float = 1.0
    pad_d: int | None = None  # total design dimension after padding (None: native)
    sim_noise: float = 0.0  # std of Gaussian simulation noise on normalized outcomes
    target_err: float = 0.3  # Bradley-Terry noise rule, see Task._noise_scale (v2 default 0.3; the pilot used 0.2)
    lift_d: int | None = None  # lifted problem: designs in [0,1]^lift_d, h(x) = h0(A x) (see Task._lift_matrix)
    lift_seed: int = 0
    box_lo: tuple | None = None  # v4 design envelope: the problem's unit cube is mapped affinely onto the sub-box
    box_hi: tuple | None = None  #   [box_lo, box_hi] of the simulator's native unit cube (None: the whole cube)
    a_center: tuple | None = None  # v4, a='bump': centre of the bump on a_coords (None: the 0.3 / 0.7 pattern)
    tie_nu: float = 0.0  # robustness: Davidson tie parameter (0 = no ties)
    flip_prob: float = 0.0  # robustness: extra label-flip probability

    def __post_init__(self):
        if self.a == "synthetic" and self.held_back == -1:
            object.__setattr__(self, "held_back", None)  # synthetic a: all outputs measured by default
        if self.a == "held_back" and self.held_back is None:
            raise ValueError("a='held_back' needs a held_back output index")
        object.__setattr__(self, "a_coords", tuple(self.a_coords))
        for f in ("box_lo", "box_hi", "a_center"):
            if getattr(self, f) is not None:
                object.__setattr__(self, f, tuple(float(v) for v in getattr(self, f)))
        if (self.box_lo is None) != (self.box_hi is None):
            raise ValueError("box_lo and box_hi must be given together")

    def to_dict(self) -> dict:
        d = asdict(self)
        d["a_coords"] = list(self.a_coords)
        for f in ("box_lo", "box_hi", "a_center"):
            if d[f] is not None:
                d[f] = list(d[f])
        return d

    def _env(self) -> str:
        """Key suffix of the v4 envelope fields (empty for pre-v4 tasks, so their cache keys are unchanged)."""
        out = ""
        if self.box_lo is not None:
            out += "|box=" + ",".join(f"{v:g}" for v in self.box_lo) + ";" + ",".join(f"{v:g}" for v in self.box_hi)
        if self.a_center is not None:
            out += "|ac=" + ",".join(f"{v:g}" for v in self.a_center)
        return out

    def hidden_key(self) -> str:
        """Identifies everything except lambda, padding and human-robustness options."""
        d = {k: v for k, v in self.to_dict().items() if k in ("problem", "g", "g_params", "a", "held_back", "a_coords", "a_K", "target_err")}
        return json.dumps(d, sort_keys=True)

    def key(self) -> str:
        """Identifies the true utility U (hidden functions + lambda + padding)."""
        base = self.hidden_key() + f"|lam={self.lam:g}|pad={self.pad_d}" + self._env()
        return base + (f"|lift={self.lift_d},{self.lift_seed}" if self.lift_d is not None else "")

    def short(self) -> str:
        h = hashlib.md5(self.key().encode()).hexdigest()[:6]
        dim = f"L{self.lift_d}" if self.lift_d is not None else f"d{self.pad_d or 'nat'}"
        return f"{self.problem}_{self.g}_{self.a}_lam{self.lam:g}_{dim}_{h}"


class Task:
    def __init__(self, cfg: TaskConfig):
        self.cfg = cfg
        self.prob = get_problem(cfg.problem)
        self.d_native = self.prob.d
        self.D = cfg.pad_d if cfg.pad_d is not None else self.d_native
        self.A = None
        if cfg.lift_d is not None:
            if cfg.pad_d is not None:
                raise ValueError("use either pad_d or lift_d")
            self.D = cfg.lift_d
            self.A = self._lift_matrix(self.d_native, cfg.lift_d, cfg.lift_seed)
        self.box = None
        if cfg.box_lo is not None:
            if cfg.pad_d is not None or cfg.lift_d is not None:
                raise ValueError("design envelopes (box_lo/box_hi) are defined for native-dimension tasks only")
            lo, hi = torch.tensor(cfg.box_lo, dtype=torch.double), torch.tensor(cfg.box_hi, dtype=torch.double)
            if len(lo) != self.d_native or bool((lo < 0).any()) or bool((hi > 1).any()) or bool((hi <= lo).any()):
                raise ValueError("box_lo/box_hi must be a sub-box of the native unit cube")
            self.box = (lo, hi)
        if self.D < self.d_native:
            raise ValueError("pad_d must be >= native dimension")
        if cfg.a in ("synthetic", "bump") and max(cfg.a_coords) >= self.d_native:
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

    def to_native(self, X: Tensor) -> Tensor:
        """Physical design (simulator's native unit cube) of a design given in this problem's unit cube. A known affine
        map (the design envelope); nothing hidden."""
        if self.box is None:
            return X
        return self.box[0] + (self.box[1] - self.box[0]) * X

    def _h_araw(self, Xn: Tensor) -> tuple[Tensor, Tensor]:
        """Xn: designs in THIS problem's unit cube (native dimension). h is the simulator at the physical design
        to_native(Xn); the unmeasured part is a function of the problem's own coordinates Xn."""
        Yall = self.prob.outcomes(self.to_native(Xn))
        h, held = split_outcomes(Yall, self.cfg.held_back)
        if self.cfg.a == "held_back":
            a_raw = hidden.a_held_back(held)
        elif self.cfg.a == "bump":
            a_raw = hidden.a_bump(Xn, self.cfg.a_coords, self.cfg.a_center)
        elif self.cfg.a == "synthetic":
            a_raw = hidden.a_standard_sizes(Xn, self.cfg.a_coords, self.cfg.a_K)
        else:
            a_raw = torch.zeros(Xn.shape[:-1], dtype=torch.double)
        return h, a_raw

    @staticmethod
    def _lift_matrix(d0: int, d: int, seed: int) -> Tensor:
        r"""Mixing matrix A (d0 x d) of the lifted problem h(x) = h0(A x).

        The d design variables are partitioned into d0 groups: variable j < d0
        goes to group j, the remaining d - d0 variables are dealt to the groups
        in a seeded random order (group sizes differ by at most one). Row j of
        A is supported on group j with seeded weights w ~ U(0.5, 1.5),
        normalised to sum to one. Hence (i) every row lies on the simplex, so
        z = A x stays in [0,1]^{d0} without clipping; (ii) the supports are
        disjoint, so A has full row rank and the map is ONTO [0,1]^{d0}
        (x = 1 on group j and 0 elsewhere gives z = e_j; any z is reached by
        setting every variable of group j to z_j); (iii) every design variable
        enters the outcomes with weight between 1/3 and 3 times the group
        average, so no variable can be switched off by an axis-aligned
        lengthscale; (iv) for d = d0, A is the identity and the lifted task IS
        the native task. A uniformly random x gives z concentrated around 0.5
        (sd about 0.29 / sqrt(group size)): good outcomes are reached only by
        moving whole groups of variables together."""
        g = torch.Generator().manual_seed(1_000_003 * int(seed) + int(d))
        rest = (torch.randperm(d - d0, generator=g) + d0).tolist()
        A = torch.zeros(d0, d, dtype=torch.double)
        w = 0.5 + torch.rand(d, generator=g, dtype=torch.double)
        for j in range(d0):
            A[j, j] = w[j]
        for i, v in enumerate(rest):
            A[i % d0, v] = w[v]
        return A / A.sum(-1, keepdim=True)

    def _split(self, X: Tensor) -> tuple[Tensor, Tensor]:
        """(point at which h0 is evaluated, point at which the held-back / synthetic a is evaluated)."""
        if X.shape[-1] != self.D:
            raise ValueError(f"expected designs of dimension {self.D}, got {X.shape[-1]}")
        xa = X[..., : self.d_native]
        return (X @ self.A.T if self.A is not None else xa), xa

    def _h_a(self, X: Tensor) -> tuple[Tensor, Tensor]:
        """Lift-aware (h(x), a_raw(x)). Lifted tasks: h(x) = h0(A x) depends on ALL d variables, while
        a_raw(x) = a_raw0(x_1..x_d0) keeps depending on the first d0 = d_native variables only."""
        z, xa = self._split(X)
        if self.A is None:
            return self._h_araw(z)
        return self._h_araw(z)[0], self._h_araw(xa)[1]

    def h(self, X: Tensor) -> Tensor:
        """Noise-free measured outcomes, (..., m)."""
        return self._h_a(X)[0]

    def g(self, Y: Tensor) -> Tensor:
        return self._g(Y, **self.cfg.g_params)

    def a(self, X: Tensor) -> Tensor:
        """Scaled unmeasured part lambda * c_a * a_raw(x)."""
        return self.cfg.lam * self.c_a * self._h_a(X)[1]

    def U(self, X: Tensor) -> Tensor:
        h, a_raw = self._h_a(X)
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
        key = self.cfg.hidden_key() + self.cfg._env()
        cache = read_json(STATS_FILE)
        if key not in cache and self.cfg._env():
            # v4 envelope task. The PERSON is the same on every problem of a family: the noise scale s is the one of the
            # parent task (whole native cube, standard rule). The unmeasured part is rescaled per problem so that
            # lambda = 1 means sd(a_k) = sd(g o h_k) over THIS problem's design space.
            from dataclasses import replace

            parent = Task(replace(self.cfg, box_lo=None, box_hi=None, a_center=None)).stats
            n = STATS_N_OVERRIDE.get(self.cfg.problem, STATS_N)
            X = sobol(n, self.d_native, STATS_SEED)
            with torch.no_grad():
                h, a_raw = self._h_araw(X)
                gh = self.g(h)
            std_g, std_a = gh.std().item(), a_raw.std().item()
            entry = {"std_g": std_g, "std_a": std_a, "c_a": hidden.lambda_scale(std_g, std_a), "s": parent["s"],
                     "bt_error_random_pairs": torch.sigmoid(-(gh - gh.flip(0)).abs() / parent["s"]).mean().item(),
                     "g_range": [gh.min().item(), gh.max().item()], "n_sobol": n, "seed": STATS_SEED, "s_from": "parent task (whole native cube)"}
            cache = locked_json_update(STATS_FILE, {key: entry})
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
        on average (v2 default 0.3, "moderate error on near-optimal pairs" as
        the proposal asks; 0.2 is the pilot's rule, kept as a robustness
        setting via ``--target-err 0.2``):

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
