"""Small shared utilities: locked JSON caches, timers, seeding, versions."""
from __future__ import annotations

import fcntl
import json
import os
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np
import torch


def read_json(path: Path) -> dict:
    path = Path(path)
    if not path.exists():
        return {}
    with open(path) as f:
        return json.load(f)


def locked_json_update(path: Path, new_entries: dict) -> dict:
    """Merge ``new_entries`` into the JSON dict at ``path`` under an exclusive
    file lock (safe with several processes); returns the merged dict."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = str(path) + ".lock"
    with open(lock, "w") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        try:
            cur = read_json(path)
            cur.update(new_entries)
            tmp = str(path) + f".tmp{os.getpid()}"
            with open(tmp, "w") as f:
                json.dump(cur, f, indent=1, sort_keys=True)
            os.replace(tmp, path)
        finally:
            fcntl.flock(lf, fcntl.LOCK_UN)
    return cur


class Timer:
    """Accumulates wall time per category (``fit``, ``acq``, ``rec``, ...)."""

    def __init__(self):
        self.t: dict[str, float] = {}
        self.t0 = time.perf_counter()

    @contextmanager
    def __call__(self, key: str):
        s = time.perf_counter()
        try:
            yield
        finally:
            self.t[key] = self.t.get(key, 0.0) + time.perf_counter() - s

    def total(self) -> float:
        return time.perf_counter() - self.t0

    def summary(self) -> dict:
        out = {k: round(v, 4) for k, v in self.t.items()}
        out["total"] = round(self.total(), 4)
        out["other"] = round(out["total"] - sum(self.t.values()), 4)
        return out


def seed_everything(seed: int) -> None:
    """Seed torch and the *global* numpy RNG (PairwiseGP's MAP initialisation
    draws from ``np.random``)."""
    torch.manual_seed(seed)
    np.random.seed(seed % (2**32))


def library_versions() -> dict:
    import sys

    import bocode
    import botorch
    import gpytorch
    import scipy

    return {
        "python": sys.version.split()[0],
        "torch": torch.__version__,
        "botorch": botorch.__version__,
        "gpytorch": gpytorch.__version__,
        "bocode": getattr(bocode, "__version__", "1.0.1"),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
    }


def code_version() -> str:
    """Short SHA-256 over the package's source files (pmpbo/**/*.py except tests), in sorted path order. Written to
    every run log so that logs from different code states can never be pooled unnoticed."""
    import hashlib

    root = Path(__file__).parent
    h = hashlib.sha256()
    for f in sorted(root.rglob("*.py")):
        if "tests" in f.parts or "__pycache__" in f.parts:
            continue
        h.update(str(f.relative_to(root)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def audit_fields(task, scorer) -> dict:
    """Fields requested by the audit harness: code hash, outcome normalisation ranges, cached optimiser."""
    return {"code_version": code_version(),
            "outcome_ranges": {"lo": task.prob.out_lo.tolist(), "hi": task.prob.out_hi.tolist()},
            "x_opt": scorer.x_opt.tolist()}
