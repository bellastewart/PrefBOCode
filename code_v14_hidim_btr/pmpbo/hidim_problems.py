"""High-dimensional BOCoDe engineering problems for the hidim side study (drivers/hidim/PREREG.md). Task-side only: no
method reads this module. Interface as ``mopta08_problem.Mopta08``: ``name, d, lb, ub, m_total, out_lo, out_hi, raw(x01),
outcomes(x01), differentiable``.

Task construction copies MOPTA08's (notes/68a §2) exactly:
* designs x in [0, 1]^d, mapped affinely onto the benchmark's own bounds;
* measured outcomes (larger is better):
      the problem's objective(s) in BOCoDe's maximisation sign (= -objective for minimised objectives),
      -KS_rho(c_1..c_K)                     (smooth worst constraint, rho = 50; feasible iff max c <= 0),
      -sum_i tau * softplus(c_i / tau)        (smoothed total violation, tau = 0.05),
  with the constraints c in BOCoDe's convention (c <= 0 feasible), raw (no rescaling), as for MOPTA08;
* normalisation by the package's percentile rule (0.5th / 99.5th percentile over the fixed 2^16 Sobol sample);
* an outcome whose percentile range is zero on that sample (constant, e.g. a violation sum that is 0 everywhere) is
  dropped (rule fixed in PREREG.md before screening); a task needs >= 2 outcomes left;
* gradients: forward-difference Jacobian (step 1e-6; Mazda 1e-3, see SPECS; backward step at the upper bound) inside a torch autograd Function,
  the d perturbed designs evaluated in one batch (in parallel with PMPBO_HIDIM_WORKERS > 1). Methods never ask for it.
* Mazda: BOCoDe's precompiled binaries, sha256-checked against untrusted_binaries/PROVENANCE.txt before the first call in
  every process, run from a private executable copy, each call in a fresh temp dir under untrusted_binaries/run_tmp_hidim,
  under ``unshare -rn`` (no network) when available, with a timeout and no shell. Refuses to run on a login node.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import socket
import subprocess
import tempfile
import threading

import numpy as np
import torch
from torch import Tensor

from .problems import RANGE_FILE, RANGE_N, RANGE_SEED, sobol
from .util import locked_json_update, read_json

KS_RHO = 50.0
VIOL_TAU = 0.05
FD_STEP = 1e-6
BIN_DIR = "/pscratch/sd/i/istewart/prefbo_runs/untrusted_binaries"
MAZDA_XLSX = "/pscratch/sd/i/istewart/envs/prefbo/lib/python3.12/site-packages/bocode/opt_problems/engineering/Mazda_Data/Info_Mazda_CdMOBP.xlsx"
MAZDA_SHA = {"mazda_mop": "d16a1d8ae14734a9a98f6e3657792a7d68eded48585941590459eb28c01ba782",
             "mazda_mop_sca": "bab886794fa5f13c438ff1f27b4c0deacf81f1fe3b2c38b5f32f54e70b545115"}

# name -> spec. obj_keep: which objective columns (maximisation sign) are measured outcomes. Mazda choice: PREREG.md §2.
SPECS = {
    # Mazda: outputs printed to 1e-8, so FD step 1e-3 (stable 1e-2..1e-4 within 0.5 %; 1e-6 fails: drivers/hidim/fdstep_mazda.out)
    "HD_MAZDA_SCA": dict(kind="mazda", bin="mazda_mop_sca", d=148, n_obj=4, n_con=36, obj_keep=(2, 3), fd_step=1e-3),
    "HD_MAZDA": dict(kind="mazda", bin="mazda_mop", d=222, n_obj=5, n_con=54, obj_keep=(2, 3, 4), fd_step=1e-3),
    "HD_TRUSS200": dict(kind="bocode", bocode="Truss200D"),
    **{f"HD_CEC_p{i}": dict(kind="bocode", bocode=f"CEC2020_p{i}") for i in
       (6, 7, 26, 33, 44, 45, 46, 47, 48, 49, 50, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43)},
}
# The Mazda binaries write constraints in the benchmark's form g >= 0 feasible (xlsx: "≧"; the production design has all
# 36 / 54 values >= 0, drivers/hidim/feas_mazda.jsonl), so c = -g. BOCoDe 1.0.1 passes g unchanged as c (<= 0 feasible).
MAZDA_CON_SIGN = -1.0


# ------------------------------------------------------------------------------------------------ evaluators
def _on_login_node() -> bool:
    return not os.environ.get("SLURM_JOB_ID") or "login" in socket.gethostname()


class _BocodeEval:
    def __init__(self, bname: str):
        import warnings

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            import bocode

            self.p = bocode.get_problem(bname)()
        b = self.p.torch_bounds.to(torch.double)
        self.lb, self.ub = b[:, 0].clone(), b[:, 1].clone()
        self.d = b.shape[0]
        self.n_obj, self.n_con = self.p.num_objectives, self.p.num_constraints

    def __call__(self, X01: np.ndarray) -> np.ndarray:
        X = self.lb + (self.ub - self.lb) * torch.from_numpy(np.asarray(X01, dtype=np.float64))
        with torch.no_grad():
            v, c = self.p.evaluate(X)
        return np.concatenate([v.double().reshape(len(X), -1).numpy(), c.double().reshape(len(X), -1).numpy()], 1)


def _xlsx_bounds():
    """Columns D:E (optimisation lower, upper bound) of sheet 'Explain_DV_and_Const.' rows 4.. (what bocode reads with
    pandas: values[2:, 3:5] under a one-row header). Plain zip/XML parse: the env has no openpyxl."""
    import re
    import xml.etree.ElementTree as ET
    import zipfile

    z = zipfile.ZipFile(MAZDA_XLSX)
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid = [s.get("{%s}id" % ns["r"]) for s in wb.find("m:sheets", ns) if s.get("name") == "Explain_DV_and_Const."][0]
    target = [r.get("Target") for r in rels if r.get("Id") == rid][0]
    sh = ET.fromstring(z.read("xl/" + target.lstrip("/").replace("xl/", "")))
    rows = {}
    for c in sh.iter("{%s}c" % ns["m"]):
        ref = c.get("r")
        col = re.match(r"[A-Z]+", ref).group()
        row = int(ref[len(col):])
        v = c.find("m:v", ns)
        if row >= 4 and col in ("C", "D", "E") and v is not None and c.get("t") is None:
            rows.setdefault(row, {})[col] = float(v.text)
    keep = [r for r in sorted(rows) if "D" in rows[r] and "E" in rows[r]]
    lb = np.array([rows[r]["D"] for r in keep]); ub = np.array([rows[r]["E"] for r in keep])
    x0 = np.array([rows[r].get("C", np.nan) for r in keep])
    return lb, ub, x0


def _sha(p: str) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


_SETUP_LOCK = threading.Lock()


class _MazdaEval:
    N_COPIES = 16

    def __init__(self, binname: str, d: int, n_obj: int, n_con: int):
        lb, ub, x0 = _xlsx_bounds()
        if len(lb) != 222:
            raise RuntimeError(f"Mazda bounds: expected 222 rows, got {len(lb)}")
        sel = np.arange(222) if d == 222 else np.r_[0:74, 222 - 74:222]  # bocode: vstack(bounds[:74], bounds[-74:])
        self.lb, self.ub, self.x0_phys = torch.from_numpy(lb[sel]), torch.from_numpy(ub[sel]), x0[sel]
        self.d, self.n_obj, self.n_con, self.bin = d, n_obj, n_con, binname
        self.state: dict = {}

    def _setup(self):
        with _SETUP_LOCK:  # thread pool: one setup per process
            return self._setup_locked()

    def _setup_locked(self):
        if self.state:
            return self.state
        if _on_login_node():
            raise RuntimeError("Mazda binary: refusing to execute outside a compute-node job")
        src = os.path.join(BIN_DIR, self.bin)
        if _sha(src) != MAZDA_SHA[self.bin]:
            raise RuntimeError(f"{self.bin}: checksum mismatch, refusing to execute")
        root = os.path.join(BIN_DIR, "run_tmp_hidim")
        exe_dir = os.path.join(root, "exe")
        os.makedirs(exe_dir, exist_ok=True)
        exe = os.path.join(exe_dir, f"{self.bin}.{os.getpid() % self.N_COPIES}")
        if not os.path.exists(exe) or _sha(exe) != MAZDA_SHA[self.bin]:
            tmp = exe + f".tmp{os.getpid()}"
            shutil.copyfile(src, tmp)
            os.chmod(tmp, 0o700)
            os.replace(tmp, exe)
        if _sha(exe) != MAZDA_SHA[self.bin]:
            raise RuntimeError(f"{self.bin}: executable copy checksum mismatch, refusing to execute")
        work = os.path.join(root, f"{socket.gethostname()}_{os.getpid()}")
        os.makedirs(work, exist_ok=True)
        import atexit

        atexit.register(shutil.rmtree, work, True)
        try:
            nonet = subprocess.run(["unshare", "-rn", "true"], capture_output=True, timeout=20).returncode == 0
        except Exception:  # noqa: BLE001
            nonet = False
        self.state.update(exe=exe, work=work, prefix=["unshare", "-rn"] if nonet else [], n_calls=0)
        return self.state

    def run_phys(self, Xp: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Physical thicknesses (n, d) -> (objs (n, n_obj), cons (n, n_con)) exactly as the binary writes them."""
        st = self._setup()
        os.makedirs(st["work"], exist_ok=True)
        d = tempfile.mkdtemp(dir=st["work"])
        try:
            dd = os.path.join(d, "Mazda_Data")
            os.makedirs(dd)
            shutil.copy(MAZDA_XLSX, dd)
            with open(os.path.join(dd, "pop_vars_eval.txt"), "w") as f:
                f.writelines("\t".join(repr(float(v)) for v in x) + "\n" for x in Xp)
            r = subprocess.run(st["prefix"] + [st["exe"], dd], cwd=d, capture_output=True, timeout=1800, start_new_session=True)
            if r.returncode != 0:
                raise RuntimeError(f"{self.bin} failed (rc={r.returncode}): {r.stderr[-300:]!r}")
            objs = np.array([[float(v) for v in l.split()] for l in open(os.path.join(dd, "pop_objs_eval.txt")) if l.strip()])
            cons = np.array([[float(v) for v in l.split()] for l in open(os.path.join(dd, "pop_cons_eval.txt")) if l.strip()])
        finally:
            shutil.rmtree(d, ignore_errors=True)
        if objs.shape != (len(Xp), self.n_obj) or cons.shape != (len(Xp), self.n_con) or not (np.isfinite(objs).all() and np.isfinite(cons).all()):
            raise RuntimeError(f"{self.bin}: malformed output {objs.shape} {cons.shape}")
        st["n_calls"] += len(Xp)
        return objs, cons

    def __call__(self, X01: np.ndarray) -> np.ndarray:
        X01 = np.asarray(X01, dtype=np.float64)
        Xp = self.lb.numpy() + (self.ub.numpy() - self.lb.numpy()) * X01
        objs, cons = self.run_phys(Xp)
        # objectives: binary writes minimisation form (BOCoDe negates them) -> maximisation sign; constraints -> c <= 0 feasible
        return np.concatenate([-objs, MAZDA_CON_SIGN * cons], 1)


# ------------------------------------------------------------------------------- parallel, memoised evaluation
_EVALS: dict = {}
_MEMO: dict = {}
_MEMO_MAX = 400_000
_POOL: dict = {}
_NCALLS = {"n": 0}


def _get_eval(name: str):
    if name not in _EVALS:
        sp = SPECS[name]
        _EVALS[name] = _BocodeEval(sp["bocode"]) if sp["kind"] == "bocode" else _MazdaEval(sp["bin"], sp["d"], sp["n_obj"], sp["n_con"])
    return _EVALS[name]


def _worker_eval(args):
    name, X = args
    return _get_eval(name)(X)


def workers() -> int:
    return max(1, int(os.environ.get("PMPBO_HIDIM_WORKERS", "1")))


def _pool(nw: int, kind: str):
    if _POOL.get("n") != nw:
        from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
        import multiprocessing as mp

        if "ex" in _POOL:
            _POOL["ex"].shutdown()
        # Mazda: the work is in the subprocess, so threads suffice; python problems: spawned worker processes
        ex = ThreadPoolExecutor(nw) if kind == "mazda" else ProcessPoolExecutor(nw, mp_context=mp.get_context("spawn"))
        _POOL.update(n=nw, ex=ex)
    return _POOL["ex"]


def evaluate(name: str, X: np.ndarray) -> np.ndarray:
    """X (n, d) in [0, 1] -> (n, n_obj + n_con) raw [objectives (maximisation sign), constraints (c <= 0 feasible)]."""
    ev = _get_eval(name)
    X = np.ascontiguousarray(np.clip(np.asarray(X, dtype=np.float64).reshape(-1, ev.d), 0.0, 1.0))
    keys = [x.tobytes() for x in X]
    miss = list(dict.fromkeys(k for k in keys if k not in _MEMO))
    new = {}
    if miss:
        Xm = np.stack([np.frombuffer(k, dtype=np.float64) for k in miss])
        nw = workers()
        kind = SPECS[name]["kind"]
        if nw > 1 and len(miss) > 1:
            chunks = np.array_split(Xm, min(len(miss), nw * (1 if kind == "mazda" else 2)))
            fn = ev if kind == "mazda" else _worker_eval
            args = chunks if kind == "mazda" else [(name, c) for c in chunks]
            Y = np.concatenate(list(_pool(nw, kind).map(fn, args)))
        else:
            Y = ev(Xm)
        _NCALLS["n"] += len(miss)
        new = dict(zip(miss, Y))
    out = np.stack([new[k] if k in new else _MEMO[k] for k in keys])
    if len(_MEMO) + len(new) > _MEMO_MAX:
        _MEMO.clear()
    _MEMO.update(new)
    return out


def n_calls() -> int:
    return _NCALLS["n"]


def _step(name: str) -> float:
    return SPECS[name].get("fd_step", FD_STEP)


def _stencil(X: Tensor, h: float) -> Tensor:
    n, d = X.shape
    sgn = torch.where(X + h <= 1.0, 1.0, -1.0).to(torch.double)
    Xp = X.unsqueeze(1).repeat(1, d, 1)
    idx = torch.arange(d)
    Xp[:, idx, idx] = X + sgn * h
    return Xp


class _FDFn(torch.autograd.Function):
    @staticmethod
    def forward(ctx, X: Tensor, name: str) -> Tensor:
        X = X.detach().to(torch.double)
        if ctx.needs_input_grad[0] and X.shape[0] <= 8:  # optimiser call: x and its FD stencil in one batch
            evaluate(name, torch.cat([X, _stencil(X, _step(name)).reshape(-1, X.shape[1])]).numpy())
        Y = torch.from_numpy(evaluate(name, X.numpy())).to(torch.double)
        ctx.save_for_backward(X, Y)
        ctx.name = name
        return Y

    @staticmethod
    def backward(ctx, G: Tensor):
        X, Y = ctx.saved_tensors
        n, d = X.shape
        h = _step(ctx.name)
        sgn = torch.where(X + h <= 1.0, 1.0, -1.0).to(torch.double)
        Yp = torch.from_numpy(evaluate(ctx.name, _stencil(X, h).reshape(-1, d).numpy())).to(torch.double).reshape(n, d, -1)
        J = (Yp - Y.unsqueeze(1)) / (sgn * h).unsqueeze(-1)
        return torch.einsum("njk,nk->nj", J, G), None


# ------------------------------------------------------------------------------------------------- problem
class HidimProblem:
    differentiable = True

    def __init__(self, name: str):
        self.name = name
        sp = SPECS[name]
        if sp["kind"] == "bocode":
            ev = _get_eval(name)
            self.d, self.n_obj, self.n_con = ev.d, ev.n_obj, ev.n_con
            self.obj_keep = tuple(range(self.n_obj))
        else:
            self.d, self.n_obj, self.n_con, self.obj_keep = sp["d"], sp["n_obj"], sp["n_con"], tuple(sp["obj_keep"])
        self.lb, self.ub = torch.zeros(self.d, dtype=torch.double), torch.ones(self.d, dtype=torch.double)
        self.out_lo, self.out_hi, self.keep = self._ranges()
        self.m_total = len(self.keep)

    def _full(self, R: Tensor) -> Tensor:
        """(..., n_obj + n_con) raw -> (..., len(obj_keep) + 2) candidate outcomes (larger is better)."""
        V, C = R[..., : self.n_obj][..., list(self.obj_keep)], R[..., self.n_obj:]
        mx = C.max(-1, keepdim=True).values
        ks = (mx + torch.log(torch.exp(KS_RHO * (C - mx)).sum(-1, keepdim=True)) / KS_RHO).squeeze(-1)
        viol = (VIOL_TAU * torch.nn.functional.softplus(C / VIOL_TAU)).sum(-1)
        return torch.cat([V, (-ks).unsqueeze(-1), (-viol).unsqueeze(-1)], -1)

    def binary(self, x01: Tensor) -> Tensor:
        shape = x01.shape[:-1]
        X = x01.reshape(-1, self.d).to(torch.double).clamp(0.0, 1.0)
        return _FDFn.apply(X, self.name).reshape(*shape, -1)

    def raw(self, x01: Tensor) -> Tensor:
        return self._full(self.binary(x01))[..., list(self.keep)]

    def outcomes(self, x01: Tensor) -> Tensor:
        return (self.raw(x01) - self.out_lo) / (self.out_hi - self.out_lo)

    def _ranges(self):
        cache = read_json(RANGE_FILE)
        if self.name not in cache:
            X = sobol(RANGE_N, self.d, RANGE_SEED)
            with torch.no_grad():
                R = torch.cat([torch.from_numpy(evaluate(self.name, c.numpy())) for c in X.split(8192)])
                F = self._full(R)
            if not torch.isfinite(F).all():
                raise RuntimeError(f"{self.name}: non-finite outcomes in the range sample")
            q = torch.quantile(F, torch.tensor([0.005, 0.995], dtype=torch.double), dim=0)
            span = q[1] - q[0]
            keep = [j for j in range(F.shape[-1]) if float(span[j]) > 1e-12 * max(1.0, float(q[1, j].abs()))]
            C = R[:, self.n_obj:]
            ks = -F[:, -2]
            entry = {"lo": q[0, keep].tolist(), "hi": q[1, keep].tolist(), "keep": keep,
                     "lo_all": q[0].tolist(), "hi_all": q[1].tolist(), "min": F.min(0).values.tolist(), "max": F.max(0).values.tolist(),
                     "n_sobol": RANGE_N, "seed": RANGE_SEED, "d": self.d, "obj_keep": list(self.obj_keep),
                     "rule": "0.5th / 99.5th percentile (hidim_problems: objectives (max sign), -KS50(c), -sum tau softplus(c/tau)); zero-span outcomes dropped",
                     "ks_rho": KS_RHO, "viol_tau": VIOL_TAU,
                     "diag": {"frac_feasible": float((C <= 0).all(-1).double().mean()),
                              "n_violated_median": float((C > 0).sum(-1).double().median()),
                              "maxc_q": torch.quantile(C.max(-1).values, torch.tensor([0.005, 0.5, 0.995], dtype=torch.double)).tolist(),
                              "ks_minus_max_median": float((ks - C.max(-1).values).median()),
                              "ks_minus_max_max": float((ks - C.max(-1).values).max())}}
            cache = locked_json_update(RANGE_FILE, {self.name: entry})
        e = cache[self.name]
        return torch.tensor(e["lo"], dtype=torch.double), torch.tensor(e["hi"], dtype=torch.double), list(e["keep"])
