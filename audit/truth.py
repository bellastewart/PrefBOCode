"""Independent ground truth for the audit: a minimal reimplementation of the task.

Nothing in this file imports pmpbo. BOCoDe is called directly.

    U(x) = g(h(x)) + lam * c_a * a_raw(x)

* h: BOCoDe outputs (maximisation sign), affinely normalised with (lo, hi) per
  output, minus the held-back output.
* g: hidden trade-off (formulas re-typed from the paper / docstrings).
* a_raw: the held-back normalised output, or the synthetic "standard sizes"
  function, or zero.
* c_a = std(g o h) / std(a_raw), s = Bradley-Terry scale; both are recomputed
  here from their definitions and compared with what the logs claim.

The normalisation ranges (lo, hi) are an INPUT (they are not in the logs; they
are read from <code-dir>/pmpbo/data/outcome_ranges.json, or --ranges) and are
re-estimated here from their stated rule as a separate consistency check.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import warnings
from pathlib import Path

import numpy as np
import torch
from scipy.optimize import minimize

torch.set_default_dtype(torch.float64)  # bocode's RE problems allocate outputs in the default dtype
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")

# Constants of the *protocol* (seeds / sample sizes of the stated rules). They are needed to
# reproduce sample-defined quantities (ranges, c_a, s); they are not taken from pmpbo at run time.
RANGE_SEED, RANGE_N = 20261130, 2**16
STATS_SEED, STATS_N = 20261201, 2**14
SMALL_SAMPLE = {"CTS1": {"range_n": 2**11, "stats_n": 2**10}}
AUDIT_OPT_SEED = 9_150_331  # the audit's own seed for the optimum search (differs from pmpbo's)

OPT_CACHE: str | None = None  # JSON file with the audit's own optima (set by audit.py); None = no file cache
_OPT_MEMO: dict = {}
_PROBLEMS: dict = {}


class CannotAudit(Exception):
    """A task uses a feature this harness does not implement. Never defaulted silently: the task is
    reported as CANNOT AUDIT (neither PASS nor FAIL) and the audit exits non-zero."""

    def __init__(self, field: str, value, why: str = ""):
        self.field, self.value, self.why = field, value, why
        super().__init__(f"CANNOT AUDIT: unknown {field}={value!r}" + (f" ({why})" if why else ""))


# Everything the audit knows about a task config. A field or value outside this table is CANNOT AUDIT.
A_KINDS = ("held_back", "synthetic", "bump", "none")
TASK_FIELDS = {"problem", "g", "g_params", "a", "held_back", "a_coords", "a_K", "lam", "pad_d", "sim_noise", "target_err",
               "lift_d", "lift_seed", "tie_nu", "flip_prob"}
TASK_REQUIRED = ("problem", "g", "a", "lam", "target_err")
NOT_IN_U = ("target_err", "sim_noise", "tie_nu", "flip_prob")  # fields that do not enter U (optimum cache key)


def sobol(n: int, d: int, seed: int) -> torch.Tensor:
    return torch.quasirandom.SobolEngine(d, scramble=True, seed=seed).draw(n, dtype=torch.double)


def _problem(name: str):
    if name not in _PROBLEMS:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            import bocode

            p = bocode.get_problem(name)()
        b = p.torch_bounds.to(torch.double)
        _PROBLEMS[name] = (p, b[:, 0].clone(), b[:, 1].clone())
    return _PROBLEMS[name]


def raw_outputs(name: str, x01: torch.Tensor) -> torch.Tensor:
    """BOCoDe outputs (larger is better) at unit-cube native designs (n, d)."""
    p, lb, ub = _problem(name)
    vals, _ = p.evaluate(lb + (ub - lb) * x01.to(torch.double))
    return vals.to(torch.double)


def native_dim(name: str) -> int:
    return _problem(name)[1].numel()


def estimate_ranges(name: str) -> dict:
    """Re-estimate (lo, hi) from the stated rule: 0.5th / 99.5th percentile over a scrambled Sobol sample."""
    n = SMALL_SAMPLE.get(name, {}).get("range_n", RANGE_N)
    X = sobol(n, native_dim(name), RANGE_SEED)
    with torch.no_grad():
        F = torch.cat([raw_outputs(name, c) for c in X.split(4096)])
    q = torch.quantile(F, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
    return {"lo": q[0].tolist(), "hi": q[1].tolist()}


# ------------------------------------------------------------------ hidden g
def g_chebyshev(Y, weights=None, tau=0.05, rho=0.05):
    m = Y.shape[-1]
    w = torch.full((m,), 1.0 / m) if weights is None else torch.as_tensor(weights, dtype=torch.double)
    loss = w * (1.0 - Y)
    mx = loss.max(-1, keepdim=True).values  # own log-sum-exp
    lse = mx.squeeze(-1) + tau * torch.log(torch.exp((loss - mx) / tau).sum(-1))
    return -(lse + rho * loss.sum(-1))


def g_target_then_min(Y, targets=None, kappa=5.0, tau=0.05):
    m = Y.shape[-1]
    t = torch.full((m - 1,), 0.6) if targets is None else torch.as_tensor(targets, dtype=torch.double)
    z = (t - Y[..., 1:]) / tau
    softplus = torch.clamp(z, min=0) + torch.log1p(torch.exp(-z.abs()))
    return Y[..., 0] - kappa * tau * softplus.sum(-1)


def g_priority(Y, thresholds=None, tau=0.1):
    m = Y.shape[-1]
    t = torch.full((m,), 0.5) if thresholds is None else torch.as_tensor(thresholds, dtype=torch.double)
    gate = 1.0 / (1.0 + torch.exp(-(Y - t) / tau))
    out = Y[..., 0].clone()
    G = torch.ones_like(out)
    for j in range(1, m):
        G = G * gate[..., j - 1]
        out = out + 0.5**j * G * Y[..., j]
    return out


G = {"chebyshev": g_chebyshev, "target_then_min": g_target_then_min, "priority": g_priority}


def lift_structure_violations(A: torch.Tensor, d0: int) -> list[str]:
    """Check a lift matrix against its WRITTEN definition (notes/13): d0 x d, rows with disjoint supports,
    variable j < d0 in group j, the other variables dealt to the groups (sizes differ by at most one),
    weights U(0.5, 1.5) normalised to sum to one per row. Independent of how the matrix was generated."""
    out = []
    if A.shape[0] != d0:
        return [f"shape {tuple(A.shape)}, expected {d0} rows"]
    d = A.shape[1]
    sup = A > 0
    if bool((A < 0).any()):
        out.append("negative weights")
    if not bool((sup.sum(0) == 1).all()):
        out.append("supports of the rows are not disjoint / a variable is in no group")
    if not all(bool(sup[j, j]) for j in range(d0)):
        out.append("variable j < d0 is not in group j")
    sizes = sup.sum(1)
    if int(sizes.max() - sizes.min()) > 1:
        out.append(f"group sizes {sizes.tolist()} differ by more than one")
    if float((A.sum(1) - 1).abs().max()) > 1e-12:
        out.append("rows do not sum to one")
    for j in range(d0):
        w = A[j][sup[j]]
        if float(w.max() / w.min()) > 3.0 + 1e-9:
            out.append(f"row {j}: weight ratio {float(w.max() / w.min()):.2f} > 3 (not from U(0.5, 1.5))")
    if d == d0 and float((A - torch.eye(d0)).abs().max()) > 1e-12:
        out.append("d = d0 but A is not the identity")
    return out


def lift_matrix(d0: int, d: int, seed: int) -> torch.Tensor:
    """Mixing matrix of a lifted task. NOT independent: the written definition does not fix the random
    stream, so this replicates pmpbo's generator calls. The matrix is not in the logs. The audit therefore
    (i) checks the matrix against the written structure (lift_structure_violations), (ii) compares it with
    the matrix of the code directory when one is given, and (iii) reports lifted ground truth as
    "verified against pmpbo's matrix only"."""
    gen = torch.Generator().manual_seed(1_000_003 * int(seed) + int(d))
    rest = (torch.randperm(d - d0, generator=gen) + d0).tolist()
    A = torch.zeros(d0, d)
    w = 0.5 + torch.rand(d, generator=gen, dtype=torch.double)
    for j in range(d0):
        A[j, j] = w[j]
    for i, v in enumerate(rest):
        A[i % d0, v] = w[v]
    return A / A.sum(-1, keepdim=True)


def cfg_key(task: dict) -> str:
    """Canonical identity of a task (everything in the logged task config)."""
    return json.dumps(task, sort_keys=True)


def cfg_label(task: dict) -> str:
    dim = f"lift{task['lift_d']}" if task.get("lift_d") else (f"pad{task['pad_d']}" if task.get("pad_d") else "native")
    akind = task.get("a", "?") + ("[" + ",".join(map(str, task.get("a_coords") or [])) + "]" if task.get("a") in ("bump", "synthetic") else "")
    extra = "".join(f",{k}={task[k]:g}" for k in ("sim_noise", "tie_nu", "flip_prob") if task.get(k))
    return f"{task.get('problem')}/{task.get('g')}/{akind}/lam={task.get('lam', float('nan')):g}/{dim}/err={task.get('target_err', float('nan')):g}{extra}"


class Truth:
    def __init__(self, task: dict, ranges: dict, A=None):
        self.task = dict(task)
        unknown = sorted(set(task) - TASK_FIELDS)
        if unknown:
            raise CannotAudit(f"task.{unknown[0]}", task[unknown[0]], "task field the harness does not know" + (f"; also {unknown[1:]}" if unknown[1:] else ""))
        for k in TASK_REQUIRED:
            if k not in task or task[k] is None:
                raise CannotAudit(f"task.{k}", task.get(k), "required field missing")
        self.name = task["problem"]
        try:
            self.d0 = native_dim(self.name)
        except Exception as e:  # noqa: BLE001
            raise CannotAudit("task.problem", self.name, f"BOCoDe problem not available: {type(e).__name__}") from e
        self.lo = torch.tensor(ranges["lo"], dtype=torch.double)
        self.hi = torch.tensor(ranges["hi"], dtype=torch.double)
        self.m_total = self.lo.numel()
        self.lam = float(task["lam"])
        self.a_kind = task["a"]
        if self.a_kind not in A_KINDS:
            raise CannotAudit("task.a", self.a_kind, f"unmeasured part not implemented; known kinds {A_KINDS}")
        if "held_back" not in task:
            raise CannotAudit("task.held_back", None, "field missing: which output is removed from h is not stated")
        hb = task["held_back"]
        if self.a_kind == "held_back" and hb is None:
            raise CannotAudit("task.held_back", hb, "a='held_back' needs the index of the held-back output")
        if self.a_kind == "synthetic" and hb == -1:
            hb = None  # protocol: synthetic a keeps all outputs measured unless an index is given
        if hb is not None and not (-self.m_total <= int(hb) < self.m_total):
            raise CannotAudit("task.held_back", hb, f"problem has {self.m_total} outputs")
        self.hb = None if hb is None else int(hb) % self.m_total
        self.keep = [j for j in range(self.m_total) if j != self.hb]
        self.m = len(self.keep)
        if self.a_kind in ("synthetic", "bump"):
            ac = task.get("a_coords")
            if not ac or any((not isinstance(i, int)) or i < 0 or i >= self.d0 for i in ac):
                raise CannotAudit("task.a_coords", ac, f"must be native coordinates 0..{self.d0 - 1}")
            self.a_coords = [int(i) for i in ac]
            if self.a_kind == "synthetic":
                if not isinstance(task.get("a_K"), int) or task["a_K"] < 1:
                    raise CannotAudit("task.a_K", task.get("a_K"), "synthetic a needs a positive integer a_K")
                self.a_K = task["a_K"]
        if task["g"] not in G:
            raise CannotAudit("task.g", task["g"], f"hidden utility not implemented; known {tuple(G)}")
        self.gfun = G[task["g"]]
        self.gpar = task.get("g_params") or {}
        import inspect

        okpar = set(inspect.signature(self.gfun).parameters) - {"Y"}
        badpar = sorted(set(self.gpar) - okpar)
        if badpar:
            raise CannotAudit(f"task.g_params.{badpar[0]}", self.gpar[badpar[0]], f"g='{task['g']}' takes {sorted(okpar)}")
        for k in ("sim_noise", "tie_nu", "flip_prob"):
            v = task.get(k, 0.0) or 0.0
            if not isinstance(v, (int, float)) or v < 0:
                raise CannotAudit(f"task.{k}", v, "must be a non-negative number")
        if not (0 < float(task["target_err"]) < 0.5):
            raise CannotAudit("task.target_err", task["target_err"], "noise rule needs an error rate in (0, 0.5)")
        self.A, self.A_source = None, None
        if task.get("lift_d") is not None and task.get("pad_d") is not None:
            raise CannotAudit("task.pad_d+lift_d", (task["pad_d"], task["lift_d"]), "padding and lifting together are not defined")
        if task.get("lift_d") is not None:
            self.D = int(task["lift_d"])
            if "lift_seed" not in task:
                raise CannotAudit("task.lift_seed", None, "lifted task without a seed for the mixing matrix")
            if A is not None:
                self.A, self.A_source = torch.as_tensor(A, dtype=torch.double), "code directory"
            else:
                self.A, self.A_source = lift_matrix(self.d0, self.D, task["lift_seed"]), "replicated generator"
            if tuple(self.A.shape) != (self.d0, self.D):
                raise CannotAudit("task.lift_d", task["lift_d"], f"lift matrix has shape {tuple(self.A.shape)}")
        else:
            self.D = int(task["pad_d"]) if task.get("pad_d") is not None else self.d0
        if self.D < self.d0:
            raise CannotAudit("task.pad_d", task.get("pad_d"), f"smaller than the native dimension {self.d0}")
        self._stats = None
        self._opt = None

    # ------------------------------------------------------------- pieces
    def all_outcomes_native(self, Z: torch.Tensor) -> torch.Tensor:
        return (raw_outputs(self.name, Z) - self.lo) / (self.hi - self.lo)

    def _a_raw_native(self, Z: torch.Tensor, Yall: torch.Tensor | None = None) -> torch.Tensor:
        if self.a_kind == "held_back":
            Yall = self.all_outcomes_native(Z) if Yall is None else Yall
            return Yall[..., self.hb]
        if self.a_kind == "synthetic":  # a_raw = -(1/d_a) sum_i sin^2(pi K x_i)
            return -(torch.sin(math.pi * self.a_K * Z[..., self.a_coords]) ** 2).mean(-1)
        if self.a_kind == "bump":  # a_raw = -(1/d_a) sum_k (x_{S[k]} - c_k)^2, c_k = 0.3 (k even), 0.7 (k odd)
            tot = torch.zeros(Z.shape[:-1], dtype=torch.double)
            for k, i in enumerate(self.a_coords):
                tot = tot + (Z[..., i] - (0.3 if k % 2 == 0 else 0.7)) ** 2
            return -tot / len(self.a_coords)
        if self.a_kind == "none":
            return torch.zeros(Z.shape[:-1], dtype=torch.double)
        raise CannotAudit("task.a", self.a_kind)

    def _split(self, X: torch.Tensor):
        X = torch.as_tensor(X, dtype=torch.double)
        if X.shape[-1] != self.D:
            raise ValueError(f"design dimension {X.shape[-1]} != {self.D}")
        xa = X[..., : self.d0]
        return (X @ self.A.T if self.A is not None else xa), xa

    def h(self, X) -> torch.Tensor:
        z, _ = self._split(X)
        return self.all_outcomes_native(z)[..., self.keep]

    def held_back_value(self, X) -> torch.Tensor | None:
        """Normalised held-back output at the point where h is evaluated (for the leak check)."""
        if self.hb is None:
            return None
        z, _ = self._split(X)
        return self.all_outcomes_native(z)[..., self.hb]

    def g(self, Y) -> torch.Tensor:
        return self.gfun(torch.as_tensor(Y, dtype=torch.double), **self.gpar)

    def a_raw(self, X) -> torch.Tensor:
        _, xa = self._split(X)
        return self._a_raw_native(xa)

    def gh(self, X) -> torch.Tensor:
        return self.g(self.h(X))

    def a(self, X) -> torch.Tensor:
        return self.lam * self.stats()["c_a"] * self.a_raw(X)

    def U(self, X) -> torch.Tensor:
        return self.gh(X) + self.a(X)

    # -------------------------------------------------------------- stats
    def stats(self) -> dict:
        """std(g o h), std(a_raw), c_a and s recomputed from their definitions (native space)."""
        if self._stats is None:
            n = SMALL_SAMPLE.get(self.name, {}).get("stats_n", STATS_N)
            Z = sobol(n, self.d0, STATS_SEED)
            with torch.no_grad():
                Yall = self.all_outcomes_native(Z)
                gh = self.g(Yall[..., self.keep])
                ar = self._a_raw_native(Z, Yall)
            std_g, std_a = float(gh.std()), float(ar.std())
            top = np.sort(gh.numpy())[::-1][: max(8, n // 10)].copy()
            i, j = np.triu_indices(len(top), 1)
            diff = np.abs(top[i] - top[j])
            target = float(self.task["target_err"])
            lo, hi = math.log(1e-6), math.log(1e3)
            for _ in range(100):  # bisection on log s: mean sigmoid(-|diff|/s) is increasing in s
                mid = 0.5 * (lo + hi)
                err = float(np.mean(1.0 / (1.0 + np.exp(diff / math.exp(mid)))))
                lo, hi = (lo, mid) if err > target else (mid, hi)
            self._stats = {"std_g": std_g, "std_a": std_a, "c_a": std_g / std_a if std_a > 0 else 0.0, "s": math.exp(0.5 * (lo + hi))}
        return self._stats

    # ------------------------------------------------------------ optimum
    def _active_dim(self) -> int:
        return self.D if self.A is not None else self.d0

    def embed(self, Xa: torch.Tensor) -> torch.Tensor:
        """Active coordinates -> full design (padding set to 0.5)."""
        if self.A is not None or self.D == self.d0:
            return Xa
        return torch.cat([Xa, torch.full((*Xa.shape[:-1], self.D - self.d0), 0.5, dtype=torch.double)], -1)

    def _fun(self, z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        u = self.U(self.embed(x.unsqueeze(0))).squeeze(0)
        (gr,) = torch.autograd.grad(u, x)
        return -u.item(), -gr.numpy()

    def polish(self, x0: np.ndarray) -> tuple[float, np.ndarray]:
        d = self._active_dim()
        try:
            res = minimize(self._fun, np.clip(x0, 0, 1), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * d,
                           options={"maxiter": 1000, "ftol": 1e-15, "gtol": 1e-11})
            x = np.clip(res.x, 0, 1)
        except Exception:  # noqa: BLE001  (non-differentiable problem)
            res = minimize(lambda z: self._fun_nograd(z), np.clip(x0, 0, 1), method="L-BFGS-B", bounds=[(0.0, 1.0)] * d)
            x = np.clip(res.x, 0, 1)
        with torch.no_grad():
            u = float(self.U(self.embed(torch.tensor(x).unsqueeze(0))))
        return u, x

    def _fun_nograd(self, z):
        with torch.no_grad():
            return -float(self.U(self.embed(torch.tensor(z, dtype=torch.double).unsqueeze(0))))

    def corners(self, max_exact: int = 16, n_random: int = 2**15) -> tuple[torch.Tensor, bool]:
        d = self._active_dim()
        if d <= max_exact:
            return torch.tensor(list(itertools.product([0.0, 1.0], repeat=d)), dtype=torch.double), True
        gen = torch.Generator().manual_seed(AUDIT_OPT_SEED)
        return (torch.rand(n_random, d, generator=gen) < 0.5).double(), False

    def optimum(self, extra: torch.Tensor | None = None, n_sobol: int = 2**17, n_starts: int = 64) -> dict:
        """The audit's own optimum: Sobol (own seed) + cube corners + designs supplied by the caller
        (every design that appears in the logs) -> L-BFGS-B from the best n_starts of each source."""
        if self._opt is not None and extra is None:
            return self._opt
        ckey = cfg_key({k: v for k, v in self.task.items() if k not in NOT_IN_U}) + "|U|" + ranges_hash({"lo": self.lo.tolist(), "hi": self.hi.tolist()})
        if self.A is not None:
            ckey += "|A" + hashlib.md5(json.dumps(self.A.tolist()).encode()).hexdigest()[:8]
        if extra is None:
            if ckey not in _OPT_MEMO and OPT_CACHE and os.path.exists(OPT_CACHE):
                with open(OPT_CACHE) as f:
                    _OPT_MEMO.update(json.load(f))
            if ckey in _OPT_MEMO:
                self._opt = _OPT_MEMO[ckey]
                return self._opt
        d = self._active_dim()
        with torch.no_grad():
            Xs = sobol(n_sobol if d <= 12 else 2**15, d, AUDIT_OPT_SEED)
            Us = torch.cat([self.U(self.embed(c)) for c in Xs.split(16384)])
            C, exact = self.corners()
            Uc = self.U(self.embed(C))
            if not exact:  # too many vertices to enumerate: greedy single-coordinate flips from the best random vertices
                best = C[Uc.topk(16).indices].clone()
                bu = self.U(self.embed(best))
                for _ in range(50):
                    improved = False
                    for j in range(d):
                        W = best.clone()
                        W[:, j] = 1 - W[:, j]
                        wu = self.U(self.embed(W))
                        better = wu > bu
                        if bool(better.any()):
                            best[better], bu[better], improved = W[better], wu[better], True
                    if not improved:
                        break
                C, Uc = torch.cat([C, best]), torch.cat([Uc, bu])
        starts = [Xs[i].numpy() for i in Us.topk(n_starts).indices] + [C[i].numpy() for i in Uc.topk(min(8, len(C))).indices]
        if self.A is not None:  # group-constant embedding of good native points (the lift is onto)
            grp = (self.A > 0).double().argmax(0)
            Zs = sobol(2**14, self.d0, AUDIT_OPT_SEED)
            nat = Truth({**self.task, "lift_d": None}, {"lo": self.lo.tolist(), "hi": self.hi.tolist()})
            with torch.no_grad():
                Un = nat.U(Zs)
            starts += [Zs[i][grp].numpy() for i in Un.topk(16).indices]
            starts.append(torch.tensor(nat.optimum()["x"])[grp].numpy())
        best_u, best_x, src = -math.inf, None, None
        cand = [("sobol", float(Us.max()), Xs[Us.argmax()].numpy()), ("corner", float(Uc.max()), C[Uc.argmax()].numpy())]
        if extra is not None and len(extra):
            with torch.no_grad():
                Ue = self.U(extra)
            E = extra if self.A is not None else extra[..., : self.d0]
            cand.append(("logged design", float(Ue.max()), E[Ue.argmax()].numpy()))
            starts += [E[i].numpy() for i in Ue.topk(min(8, len(E))).indices]
        for x0 in starts:
            u, x = self.polish(np.asarray(x0, dtype=float))
            cand.append(("lbfgs", u, x))
        for s_, u, x in cand:
            if u > best_u:
                best_u, best_x, src = u, x, s_
        self._opt = {"u": best_u, "x": [float(v) for v in best_x], "source": src, "sobol_best": float(Us.max()),
                     "corner_best": float(Uc.max()), "corner_exact": exact, "corner_x": C[Uc.argmax()].tolist()}
        if extra is None:
            _OPT_MEMO[ckey] = self._opt
            if OPT_CACHE:
                cur = {}
                if os.path.exists(OPT_CACHE):
                    with open(OPT_CACHE) as f:
                        cur = json.load(f)
                cur[ckey] = self._opt
                tmp = OPT_CACHE + f".tmp{os.getpid()}"
                with open(tmp, "w") as f:
                    json.dump(cur, f, indent=1)
                os.replace(tmp, OPT_CACHE)
        return self._opt

    def reference_levels(self, n_rand: int = 2**16, seed: int = 0) -> dict:
        """Regret of trivial strategies. All regrets are relative to the audit's own optimum."""
        opt = self.optimum()
        out = {"u_opt": opt["u"], "x_opt": opt["x"], "best_corner_regret": opt["u"] - opt["corner_best"], "corner_exact": opt["corner_exact"],
               "opt_coords_on_boundary": int(sum(min(v, 1 - v) < 1e-6 for v in opt["x"])), "active_dim": self._active_dim()}
        with torch.no_grad():
            centre = torch.full((1, self.D), 0.5, dtype=torch.double)
            out["centre_regret"] = opt["u"] - float(self.U(centre))
            gen = torch.Generator().manual_seed(seed)
            R = torch.rand(n_rand, self.D, generator=gen, dtype=torch.double)
            ur = torch.cat([self.U(c) for c in R.split(16384)])
            out["_random_regrets_sorted"] = np.sort(opt["u"] - ur.numpy())
            out["sd_latent"] = float(ur.std()) / self.stats()["s"]
            out["range_latent"] = float(ur.max() - ur.min()) / self.stats()["s"]
            # share of random pairs answered against the true order by the Bradley-Terry human
            p = torch.randperm(n_rand, generator=gen)
            out["bt_error_random_pairs"] = float(torch.sigmoid(-(ur - ur[p]).abs() / self.stats()["s"]).mean())
        # BOPE floor: regret under U of the maximiser of g o h alone. Lifted tasks: the maximiser of g o h is a set
        # (the lift is onto); the group-constant representative of the native maximiser is used and flagged.
        rg = {"lo": self.lo.tolist(), "hi": self.hi.tolist()}
        t0 = Truth({**self.task, "lam": 0.0, **({"lift_d": None} if self.A is not None else {})}, rg)
        x0 = torch.tensor(t0.optimum()["x"], dtype=torch.double)
        if self.A is not None:
            x0 = x0[(self.A > 0).double().argmax(0)]
        with torch.no_grad():
            out["bope_floor"] = opt["u"] - float(self.U(self.embed(x0.unsqueeze(0))))
        out["argmax_gh"] = x0.tolist()
        out["floor_set_valued"] = self.A is not None
        return out

    @staticmethod
    def best_of_n(sorted_regrets: np.ndarray, n: int) -> float:
        """Expected regret of the best of n uniform random designs (from the empirical distribution)."""
        N = len(sorted_regrets)
        k = np.arange(N)
        # P(min = r_(k)) = ((N-k)/N)^n - ((N-k-1)/N)^n
        w = ((N - k) / N) ** n - ((N - k - 1) / N) ** n
        return float((w * sorted_regrets).sum())


def ranges_hash(ranges: dict) -> str:
    return hashlib.md5(json.dumps([ranges["lo"], ranges["hi"]]).encode()).hexdigest()[:8]


def load_ranges(path: str | Path) -> dict:
    with open(path) as f:
        return json.load(f)
