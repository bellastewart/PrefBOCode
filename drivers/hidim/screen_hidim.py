"""Hidim side study, screening (PREREG.md §3): the MOPTA08 call, unchanged:
    screen_v5.TaskConfig = partial(TaskConfig, held_back=None); screen_one(P, "chebyshev", "bump", coords, None, None, n=2**14)
Cells: first choice variables (0, 1, 2); fallback (30, 31, 32) only if the first fails and d >= 33 (notes/68a §3 rule).
Two verdicts per row (both reported; the gate is PREREG §3):
  strict5     -- all of the user's (i)-(v): cost matched 10 s +- 20 %, near-maximiser min cost >= 3 s, best corner (exact >= 3 s /
                 bound >= 4 s, the code's rule), 2 <= sd(U)/s <= 30, cached optimum not beaten by > 0.01 s;
  mopta_rule  -- the rule MOPTA08 was admitted under (notes/68 §0, MOPTA_AMENDED=1): lambda matched and
                 fails <= {near-maximiser, cube centre, cached optimum}.
usage: python -B screen_hidim.py WORKCOPY OUT.json NAME"""
import functools, json, os, sys, time
W = os.path.abspath(sys.argv[1]); OUTF = os.path.abspath(sys.argv[2]); NAME = sys.argv[3]
os.chdir(W); sys.path[:0] = [W, os.path.join(W, "scripts")]
os.environ.setdefault("OMP_NUM_THREADS", "1")
import warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(1)

MOPTA_OK = {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s", "cached optimum not beaten (> 0.01 s)"}
STRICT_IGNORED = {"cube centre >= 3 s"}  # not among the user's / Appendix C.1's five criteria (reported)


def main():
    from pmpbo import hidim_problems as H
    from pmpbo.task import TaskConfig
    from pmpbo.util import code_version
    import screen_v5
    screen_v5.TaskConfig = functools.partial(TaskConfig, held_back=None)
    t0 = time.time()
    log = lambda *a: print(f"[{NAME} {time.time() - t0:8.1f}s calls={H.n_calls()}]", *a, flush=True)  # noqa: E731
    for mod, fn in ((screen_v5, "get_optimum"), (screen_v5, "get_refs"), (screen_v5, "polish")):
        orig = getattr(mod, fn)
        def wrap(*a, _o=orig, _n=fn, **k):
            t, c = time.time(), H.n_calls(); r = _o(*a, **k)
            log(f"{_n} done in {time.time() - t:.1f}s, {H.n_calls() - c} calls"); return r
        setattr(mod, fn, wrap)
    from pmpbo.problems import get_problem
    P = get_problem(NAME); log("problem ready; m =", P.m_total, "keep", P.keep)
    cells = [(0, 1, 2)] + ([(30, 31, 32)] if P.d >= 33 else [])
    rows = []
    for coords in cells:
        tt = time.time()
        try:
            row = screen_v5.screen_one(NAME, "chebyshev", "bump", coords, None, None, n=2**14)
        except Exception as e:  # noqa: BLE001  -- an error is a fail
            import traceback; traceback.print_exc()
            row = dict(problem=NAME, g="chebyshev", a="bump", a_coords=list(coords), error=f"{type(e).__name__}: {e}"[:300])
        fails = row.get("fails")
        row.update(screen_wall_s=time.time() - tt, code_version=code_version(), calls=H.n_calls(), m=P.m_total, keep=P.keep,
                   strict5=(fails is not None and row.get("lam") is not None and not (set(fails) - STRICT_IGNORED)),
                   mopta_rule=(fails is not None and row.get("lam") is not None and set(fails) <= MOPTA_OK),
                   fallback=coords != cells[0])
        rows.append(row); log(json.dumps(row, default=str))
        json.dump(rows, open(OUTF, "w"), indent=1, default=str)
        if row["mopta_rule"]:
            break
    log("DONE")


if __name__ == "__main__":
    main()
