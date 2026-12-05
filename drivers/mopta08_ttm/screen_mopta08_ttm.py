"""v15 target-then-minimize robustness run (2026-12-05): MOPTA08 screening with g = target_then_min and feasibility
targets, otherwise IDENTICAL to drivers/mopta08/screen_mopta08.py (same rule, MOPTA_AMENDED=1 as admitted, same cells).
Targets (fixed here before any screening number): y1, y2 at their normalised value for raw 0, i.e. KS(c) = 0 and zero
smoothed violation: t = ((0 - lo)/(hi - lo)) from pmpbo/data/outcome_ranges.json["MOPTA08"] = (1.110, 1.091).
Memo: old chunks from drivers/mopta08/memo_chunks are loaded read-only (same binary, same x -> same outputs).
Original docstring follows.
notes/68a step 2: method-free lambda screening of the MOPTA08 cells by the notes/47 s3 rule (screen_v5.screen_one,
unchanged), run with cwd = the working copy. Same call as drivers/truss_conf/screen_truss_conf.py:
    screen_v5.TaskConfig = partial(TaskConfig, held_back=None); screen_one(P, "chebyshev", "bump", coords, None, None, n=2**14)
Additions (no effect on any number): (i) the binary's outputs on the package's fixed Sobol sets are preloaded into the
memo from feas_out/*_Y.npy after re-evaluating 2 rows of each (exact match required); (ii) wall time and binary-call
counts per phase are logged by wrapping get_optimum / get_refs / polish (pass-through); (iii) an FD-gradient check.
(iv) persistence for resumption across allocations: every new binary output is appended to MEMO_DIR/chunk_*.npz after
each wrapped phase; at start, all chunks are reloaded into the memo (2 rows per chunk re-evaluated, exact match required).
L-BFGS / SLSQP are deterministic, so a resumed run replays finished phases from the memo and reproduces their numbers.
usage: python -B screen_mopta08.py WORKCOPY FEAS_OUT OUT.json CELL [CELL ...]    CELL = A | B"""
import functools, json, os, sys, time
GPAR = json.loads('{"targets": [1.110, 1.091]}')
W = os.path.abspath(sys.argv[1]); FEAS = os.path.abspath(sys.argv[2]); OUTF = os.path.abspath(sys.argv[3]); CELLS_WANTED = sys.argv[4:]
os.chdir(W); sys.path[:0] = [W, os.path.join(W, "scripts")]
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, torch


def main():
    from pmpbo import mopta08_bin as MB
    from pmpbo.problems import sobol, RANGE_SEED
    from pmpbo.task import STATS_SEED, TaskConfig
    from pmpbo.scoring import OPT_SEED
    from pmpbo.util import code_version
    import screen_v5
    screen_v5.TaskConfig = functools.partial(TaskConfig, held_back=None, g_params=GPAR)
    OK = {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}
    if os.environ.get("MOPTA_AMENDED") == "1":  # coordinator decision (notes/68 amendment, taken after cell A's row): regret
        OK = OK | {"cached optimum not beaten (> 0.01 s)"}  # is measured against the best-known u_ref, so this check is reported, not used
    # cells: first choice, fallback (rule fixed in notes/68a §3 before any screening number existed)
    CELLS = {"A": ((0, 1, 2), (30, 31, 32)), "B": ((60, 61, 62), (90, 91, 92))}
    t_start = time.time()
    MB._MEMO_MAX = 12_000_000
    MEMO_DIR = os.path.join(os.path.dirname(OUTF), "memo_chunks"); os.makedirs(MEMO_DIR, exist_ok=True)
    import glob
    for f in sorted(glob.glob("/pscratch/sd/i/istewart/prefbo_runs/drivers/mopta08/memo_chunks/chunk_*.npz")) + sorted(glob.glob(os.path.join(MEMO_DIR, "chunk_*.npz"))):
        z = np.load(f); MB.seed_memo(z["X"], z["Y"])
    state = {"n0": len(MB._MEMO)}

    def dump():
        items = list(MB._MEMO.items())[state["n0"]:]
        if items:
            X = np.stack([np.frombuffer(k, dtype=np.float64) for k, _ in items]); Y = np.stack([v for _, v in items])
            f = os.path.join(MEMO_DIR, f"chunk_{int(time.time())}_{len(items)}.npz"); np.savez(f + ".tmp.npz", X=X, Y=Y); os.replace(f + ".tmp.npz", f)
        state["n0"] = len(MB._MEMO)

    import threading
    lock = threading.Lock()
    _dump = dump

    def dump():  # noqa: F811  (serialised: phase-end dumps and the periodic thread)
        with lock:
            _dump()

    def periodic():
        while True:
            time.sleep(600)
            dump()
    threading.Thread(target=periodic, daemon=True).start()
    log = lambda *a: print(f"[{time.time() - t_start:8.1f}s calls={MB.n_calls()}]", *a, flush=True)  # noqa: E731
    for name, n, seed in (("xtest", 512, 424242), ("stats", 2**14, STATS_SEED), ("screen11", 2**14, 11), ("range", 2**16, RANGE_SEED), ("opt", 2**16, OPT_SEED)):
        f = os.path.join(FEAS, f"{name}_Y.npy")
        if os.path.exists(f):
            MB.seed_memo(sobol(n, 124, seed).numpy(), np.load(f)); log("memo seeded", name)
    with lock:
        state["n0"] = len(MB._MEMO)  # the fixed Sobol sets are already on disk (feas_out)
    # FD-gradient check of the autograd Function (method-free): directional derivative vs central difference
    from pmpbo.problems import get_problem
    P = get_problem("MOPTA08"); log("problem ready; ranges", P.out_lo.tolist(), P.out_hi.tolist())
    g = torch.Generator().manual_seed(3)
    x = 0.2 + 0.6 * torch.rand(124, generator=g, dtype=torch.double); v = torch.randn(124, generator=g, dtype=torch.double); v /= v.norm()
    xr = x.clone().requires_grad_(True); y = P.outcomes(xr.unsqueeze(0)).squeeze(0)
    chk = []
    for k in range(3):
        (gr,) = torch.autograd.grad(y[k], xr, retain_graph=True)
        with torch.no_grad():
            cd = (P.outcomes((x + 1e-4 * v).unsqueeze(0)) - P.outcomes((x - 1e-4 * v).unsqueeze(0)))[0, k] / 2e-4
        chk.append({"outcome": k, "autograd_dir": float(gr @ v), "central_dir": float(cd)})
    log("FD gradient check", chk)
    # phase timing (pass-through wrappers)
    for mod, fn in ((screen_v5, "get_optimum"), (screen_v5, "get_refs"), (screen_v5, "polish")):
        orig = getattr(mod, fn)
        def wrap(*a, _o=orig, _n=fn, **k):
            t, c = time.time(), MB.n_calls(); r = _o(*a, **k)
            log(f"{_n} done in {time.time() - t:.1f}s, {MB.n_calls() - c} calls"); dump(); return r
        setattr(mod, fn, wrap)
    rows = json.load(open(OUTF)) if os.path.exists(OUTF) else []
    for cell in CELLS_WANTED:
        for coords in CELLS[cell]:  # fallback screened only if the first choice fails
            tt = time.time()
            try:
                row = screen_v5.screen_one("MOPTA08", "target_then_min", "bump", coords, None, None, n=2**14)
            except Exception as e:  # noqa: BLE001  -- an error is a fail
                import traceback; traceback.print_exc()
                row = dict(problem="MOPTA08", g="target_then_min", a="bump", a_coords=list(coords), error=f"{type(e).__name__}: {e}"[:300])
            row.update(g_params=GPAR, cell=cell, screen_wall_s=time.time() - tt, code_version=code_version(), binary_calls=MB.n_calls(),
                       amended_rule=os.environ.get("MOPTA_AMENDED") == "1", prereg_pass=("fails" in row and row.get("lam") is not None and set(row["fails"]) <= OK), fd_check=chk)
            rows.append(row); print(json.dumps(row, default=str), flush=True)
            json.dump(rows, open(OUTF, "w"), indent=1, default=str)
            if row["prereg_pass"]:
                break
    log("DONE")


if __name__ == "__main__":
    main()
