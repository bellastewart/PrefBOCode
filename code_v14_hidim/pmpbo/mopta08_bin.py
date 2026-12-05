"""Isolated runner for BOCoDe's precompiled MOPTA08 binary (notes/68a). Task-side only: no method reads this module.

Precautions (user approval, notes/65 change 3 / notes/68a §0):
* the binary stays in ``BIN_DIR`` (outside the project tree); it is never modified. One private executable copy is made
  inside ``BIN_DIR/run_tmp/exe`` (mode 0700) and its sha256 is checked against ``SHA256`` before the first call of every
  process (mismatch -> RuntimeError, nothing is executed);
* every call runs in a fresh temp directory under ``BIN_DIR/run_tmp/<host>_<pid>/`` (cwd inside ``BIN_DIR``), which is
  removed after the output has been read;
* network disabled with ``unshare -rn`` when available; 120 s timeout per call; no shell.
* I/O protocol as in bocode 1.0.1 (``MOPTA08Car``): x in [0, 1]^124, one value per line in ``input.txt``; the binary writes
  ``output.txt``: mass (minimised) followed by 68 constraint values (feasible when <= 0).

Outputs are memoised per process (exact float64 bytes of x -> 69 outputs): the binary is deterministic (checked in
notes/68a), so this changes no number, only avoids re-running fixed test designs.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import socket
import subprocess
import tempfile

import numpy as np

BIN_DIR = os.environ.get("PMPBO_MOPTA_DIR", "/pscratch/sd/i/istewart/prefbo_runs/untrusted_binaries")
BIN_NAME = "mopta08_elf64.bin"
SHA256 = "2ad78a256980134c2a84debd4ff15a53534c812f48175577f9155cdd22d6ffb5"
D, N_OUT = 124, 69
N_COPIES = 16

_STATE: dict = {}
_MEMO: dict[bytes, np.ndarray] = {}
_MEMO_MAX = 3_000_000  # ~5 GB at most; cleared when full (only the screening / reference scripts get near it)


def _sha(p: str) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _setup() -> dict:
    if _STATE:
        return _STATE
    src = os.path.join(BIN_DIR, BIN_NAME)
    if _sha(src) != SHA256:
        raise RuntimeError(f"MOPTA08 binary checksum mismatch at {src}: refusing to execute")
    root = os.path.join(BIN_DIR, "run_tmp")
    exe_dir = os.path.join(root, "exe")
    os.makedirs(exe_dir, exist_ok=True)
    # N_COPIES identical copies: concurrent page faults into ONE Lustre-backed executable serialise (notes/68a §1: 55 vs
    # 130 evaluations/s per node with 1 vs >= 8 copies). A process uses copy (pid mod N_COPIES).
    exe = os.path.join(exe_dir, f"{BIN_NAME}.{os.getpid() % N_COPIES}")
    if not os.path.exists(exe) or _sha(exe) != SHA256:
        tmp = exe + f".tmp{os.getpid()}"
        shutil.copyfile(src, tmp)
        os.chmod(tmp, 0o700)
        os.replace(tmp, exe)
    if _sha(exe) != SHA256:
        raise RuntimeError("MOPTA08 executable copy checksum mismatch: refusing to execute")
    work = os.path.join(root, f"{socket.gethostname()}_{os.getpid()}")
    os.makedirs(work, exist_ok=True)
    import atexit

    atexit.register(shutil.rmtree, work, True)  # this process's own temp dir only
    try:
        nonet = subprocess.run(["unshare", "-rn", "true"], capture_output=True, timeout=20).returncode == 0
    except Exception:  # noqa: BLE001
        nonet = False
    _STATE.update(exe=exe, work=work, prefix=["unshare", "-rn"] if nonet else [], n_calls=0)
    return _STATE


def _run_one(x: np.ndarray) -> np.ndarray:
    st = _setup()
    os.makedirs(st["work"], exist_ok=True)  # recreate if an operator cleanup removed it (notes/68a §5)
    d = tempfile.mkdtemp(dir=st["work"])
    try:
        with open(os.path.join(d, "input.txt"), "w") as f:
            f.writelines(f"{v!r}\n" for v in x.tolist())
        r = subprocess.run(st["prefix"] + [st["exe"]], cwd=d, capture_output=True, timeout=120, start_new_session=True)
        if r.returncode != 0:
            raise RuntimeError(f"MOPTA08 binary failed (rc={r.returncode}): {r.stderr[-300:]!r}")
        with open(os.path.join(d, "output.txt")) as f:
            out = np.array([float(v) for v in f.read().split()], dtype=np.float64)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    if out.shape != (N_OUT,) or not np.isfinite(out).all():
        raise RuntimeError(f"MOPTA08 output malformed: shape {out.shape}")
    st["n_calls"] += 1
    return out


def evaluate(X: np.ndarray) -> np.ndarray:
    """X: (n, 124) in [0, 1] -> (n, 69): [mass, c_1 .. c_68] as returned by the binary (mass minimised, c <= 0 feasible)."""
    X = np.ascontiguousarray(np.asarray(X, dtype=np.float64).reshape(-1, D))
    if (X < 0).any() or (X > 1).any():
        raise ValueError("MOPTA08 designs must lie in [0, 1]^124")
    keys = [x.tobytes() for x in X]
    miss = list(dict.fromkeys(k for k in keys if k not in _MEMO))
    if miss:
        rows = {k: np.frombuffer(k, dtype=np.float64) for k in miss}
        nw = workers()
        if nw > 1 and len(miss) > 1:
            # worker PROCESSES (spawned once, reused): forking the binary from one large torch process serialises on the GIL
            _setup()
            vals = list(_pool(nw).map(_run_one, [rows[k] for k in miss], chunksize=max(1, len(miss) // (4 * nw))))
            _STATE["n_calls"] += len(miss)
        else:
            vals = [_run_one(rows[k]) for k in miss]
        new = dict(zip(miss, vals))
    else:
        new = {}
    out = np.empty((len(X), N_OUT))
    for i, k in enumerate(keys):
        v = _MEMO.get(k)
        out[i] = new[k] if v is None else v
    if len(_MEMO) + len(new) > _MEMO_MAX:
        _MEMO.clear()
    _MEMO.update(new)
    return out


_POOL: dict = {}


def _pool(nw: int):
    if _POOL.get("n") != nw:
        import multiprocessing as mp
        from concurrent.futures import ProcessPoolExecutor

        if "ex" in _POOL:
            _POOL["ex"].shutdown()
        _POOL.update(n=nw, ex=ProcessPoolExecutor(nw, mp_context=mp.get_context("spawn")))
    return _POOL["ex"]


def workers() -> int:
    """Parallel binary calls per batch: env PMPBO_MOPTA_WORKERS (default 1 = sequential; method runs use 1)."""
    return max(1, int(os.environ.get("PMPBO_MOPTA_WORKERS", "1")))


def seed_memo(X: np.ndarray, Y: np.ndarray, n_verify: int = 2) -> None:
    """Load previously computed (X, Y) pairs into the memo after re-evaluating ``n_verify`` of them (exact match required)."""
    X = np.ascontiguousarray(np.asarray(X, dtype=np.float64).reshape(-1, D))
    Y = np.asarray(Y, dtype=np.float64).reshape(-1, N_OUT)
    idx = np.linspace(0, len(X) - 1, n_verify).astype(int) if n_verify > 0 else []
    for i in idx:
        if not np.array_equal(_run_one(X[i]), Y[i]):
            raise RuntimeError("MOPTA08 memo file does not reproduce: refusing to use it")
    for x, y in zip(X, Y):
        _MEMO[x.tobytes()] = y.copy()


def n_calls() -> int:
    return _STATE.get("n_calls", 0)
