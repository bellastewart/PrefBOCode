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
STATS_N_CON = 2**18  # constrained tasks: statistics over the FEASIBLE part of this sample
MIN_FEASIBLE = 256  # ... which must contain at least this many designs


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
    # ---- v3 (notes/16): hard constraints c(x) <= 0 returned by the simulator
    constrained: bool = False  # use the BOCoDe constraints of the problem
    human: str = "penalised"  # design duels are answered with U_c ('penalised', main) or with U alone ('u_only', secondary)
    pen_margin: float = 5.0  # rejection margin in noise scales: every infeasible design is at least this far below the feasible optimum
    tie_nu: float = 0.0  # robustness: Davidson tie parameter (0 = no ties)
    flip_prob: float = 0.0  # robustness: extra label-flip probability

    def __post_init__(self):
        if self.a == "synthetic" and self.held_back == -1:
            object.__setattr__(self, "held_back", None)  # synthetic a: all outputs measured by default
        if self.a == "held_back" and self.held_back is None:
            raise ValueError("a='held_back' needs a held_back output index")
        object.__setattr__(self, "a_coords", tuple(self.a_coords))
        if self.human not in ("penalised", "u_only"):
            raise ValueError(self.human)
        if self.constrained and (self.pad_d is not None or self.lift_d is not None):
            raise NotImplementedError("constrained tasks are native-dimension only")

    def to_dict(self) -> dict:
        d = asdict(self)
        d["a_coords"] = list(self.a_coords)
        return d

    def hidden_key(self) -> str:
        """Identifies everything except lambda, padding and human-robustness options."""
        d = {k: v for k, v in self.to_dict().items() if k in ("problem", "g", "g_params", "a", "held_back", "a_coords", "a_K", "target_err")}
        if self.constrained:  # statistics of constrained tasks are taken over FEASIBLE designs: separate cache entries
            d["constrained"] = True
        return json.dumps(d, sort_keys=True)

    def key(self) -> str:
        """Identifies the true utility U (hidden functions + lambda + padding)."""
        base = self.hidden_key() + f"|lam={self.lam:g}|pad={self.pad_d}"
        if self.constrained:
            base += f"|human={self.human}|margin={self.pen_margin:g}"
        return base + (f"|lift={self.lift_d},{self.lift_seed}" if self.lift_d is not None else "")

    def short(self) -> str:
        h = hashlib.md5(self.key().encode()).hexdigest()[:6]
        dim = f"L{self.lift_d}" if self.lift_d is not None else f"d{self.pad_d or 'nat'}"
        con = ("_con" + ("" if self.human == "penalised" else "U")) if self.constrained else ""
        return f"{self.problem}_{self.g}_{self.a}_lam{self.lam:g}_{dim}{con}_{h}"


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
        if self.D < self.d_native:
            raise ValueError("pad_d must be >= native dimension")
        if cfg.a in ("synthetic", "bump") and max(cfg.a_coords) >= self.d_native:
            raise ValueError("synthetic a must depend on native coordinates")
        self._g = hidden.G_FUNCS[cfg.g]
        self.m = self.prob.m_total - (0 if cfg.held_back is None else 1)
        if self.m < 1:
            raise ValueError("no measured outcomes left")
        self.constrained = cfg.constrained
        self._pen_delta = None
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
        elif self.cfg.a == "bump":
            a_raw = hidden.a_bump(Xn, self.cfg.a_coords)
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

    # ---------------------------------------------------------- constraints
    def constraints(self, X: Tensor) -> Tensor:
        """Normalised constraints (..., k); c_j <= FEAS_TOL = satisfied."""
        return self.prob.constraints(self._native(X))

    def violation(self, X: Tensor) -> Tensor:
        """Total normalised violation v(x) = sum_j max(0, c_j(x) / scale_j); 0 for unconstrained tasks."""
        if not self.constrained:
            return torch.zeros(X.shape[:-1], dtype=torch.double)
        return self.constraints(X).clamp_min(0.0).sum(-1)

    def feasible(self, X: Tensor) -> Tensor:
        if not self.constrained:
            return torch.ones(X.shape[:-1], dtype=torch.bool)
        from .problems import FEAS_TOL

        return (self.constraints(X) <= FEAS_TOL).all(-1)

    @property
    def pen_delta(self) -> float:
        """Rejection step Delta = (max_box U - max_feasible U) + pen_margin * s, so that EVERY infeasible design is at
        least pen_margin noise scales below the feasible optimum (and the human's optimum is the feasible optimum)."""
        if self._pen_delta is None:
            from .scoring import get_optimum

            o = get_optimum(self)
            self._pen_delta = max(o["u_box"] - o["u_opt"], 0.0) + self.cfg.pen_margin * self.s
        return self._pen_delta

    def U_c(self, X: Tensor) -> Tensor:
        r"""Penalised utility (what an engineer who rejects limit violations feels, and what every method is scored by):

            U_c(x) = U(x)                                   if x is feasible
                   = U(x) - Delta * (1 + v / (v + v_med))   otherwise

        v = total normalised violation, v_med = its median over infeasible Sobol designs (so the degree of violation
        matters, saturating at 2 Delta), Delta = ``pen_delta``."""
        U = self.U(X)
        if not self.constrained:
            return U
        from .problems import FEAS_TOL

        C = self.constraints(X)
        v = C.clamp_min(0.0).sum(-1)
        infeas = ~(C <= FEAS_TOL).all(-1)
        pen = self.pen_delta * (1.0 + v / (v + self.stats["v_med"]))
        return torch.where(infeas, U - pen, U)

    def U_human(self, X: Tensor) -> Tensor:
        """Utility behind the simulated human's design comparisons (setting (i): U_c; setting (ii) 'u_only': U)."""
        return self.U_c(X) if (self.constrained and self.cfg.human == "penalised") else self.U(X)

    def simulate_constraints(self, X: Tensor) -> Tensor:
        """What the simulator returns for the constraints: bilog(c_j / scale_j) = sign(c) log(1 + |c|) (sign-preserving
        squashing of heavy tails, as in SCBO; Eriksson & Poloczek 2021). Noise-free."""
        with torch.no_grad():
            C = self.constraints(X)
        return torch.sign(C) * torch.log1p(C.abs())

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
            extra = {}
            if self.constrained:
                n = STATS_N_CON
            X = sobol(n, self.d_native, STATS_SEED)
            with torch.no_grad():
                if self.constrained:
                    # constrained tasks: std's, c_a and s describe the FEASIBLE designs (the designs the human is meant to
                    # choose among; outcomes outside the limits can be extreme and would set the scales otherwise)
                    from .problems import FEAS_TOL

                    C = torch.cat([self.prob.constraints(c) for c in X.split(16384)])
                    feas = (C <= FEAS_TOL).all(-1)
                    if int(feas.sum()) < MIN_FEASIBLE:
                        raise ValueError(f"{self.cfg.problem}: only {int(feas.sum())} feasible designs among {n} Sobol points (need {MIN_FEASIBLE})")
                    v = C.clamp_min(0.0).sum(-1)[~feas]
                    extra = {"feasible_fraction": float(feas.double().mean()), "n_feasible": int(feas.sum()),
                             "v_med": float(v.median()) if len(v) else 1.0, "stats_over": "feasible designs"}
                    X = X[feas][:STATS_N]  # at most as many designs as the unconstrained statistics use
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
                **extra,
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
