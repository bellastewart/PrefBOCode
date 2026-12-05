#!/usr/bin/env python
"""Method-free screening for the BOPE / engineering high-d block (notes/33). Written before any method run of the block.

Blocks
  A (replication, lambda = 0, BOPE's utilities, BOPE's constant-10% noise): no screening rule; reference numbers only.
  B (BOPE's problems/utilities + unmeasured bump on design coordinates 0,1,2; noise rule target 0.3 among the top 10%;
    lambda matched so that ignoring a costs 10 s): screening rule of notes/26 0.4 via screen_v5.screen_one.
  C (engineering high-d: trusses; bump on S_MEMBERS; same noise and matching): screening rule as B. Per problem the g is
    the FIRST of (chebyshev, target_then_min, priority) whose cell passes (rule fixed here, before any computation);
    a problem with no passing g is excluded.

    python scripts/screen_bopeprobs.py A out.json
    python scripts/screen_bopeprobs.py B out.json
    python scripts/screen_bopeprobs.py C out.json TRUSS25 TRUSS25g ...
"""
import json, os, sys, time, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
import torch
torch.set_num_threads(1)
from pmpbo.problems import sobol
from pmpbo.scoring import get_optimum, get_refs
from pmpbo.task import Task, TaskConfig
from pmpbo.util import code_version
from pmpbo.eng_problems import S_MEMBERS
import functools
import screen_v5
# notes/33: every new task keeps ALL measured outputs in h (held_back = None); screen_v5 builds its tasks through this name
screen_v5.TaskConfig = functools.partial(TaskConfig, held_back=None)
from screen_v5 import screen_one

BOPE_CELLS = [("BOPE_VS", "bope_pwl_vs"), ("BOPE_VS", "bope_kuma_vs"), ("BOPE_CC", "bope_pwl_cc"), ("BOPE_CC", "bope_lin_cc")]
REPL_TARGET_ERR = 1e-3  # BT part made (almost) deterministic; the 10 % errors come from flip_prob = 0.1
GS = ["chebyshev", "target_then_min", "priority"]


def block_A():
    rows = []
    for p, g in BOPE_CELLS:
        t = Task(TaskConfig(problem=p, g=g, a="none", held_back=None, lam=0.0, target_err=REPL_TARGET_ERR, flip_prob=0.1))
        t03 = Task(TaskConfig(problem=p, g=g, a="none", held_back=None, lam=0.0, target_err=0.3))
        o, r = get_optimum(t), get_refs(t)
        X = sobol(2**14, t.D, 7)
        with torch.no_grad():
            U = t.U(X)
            uc = float(t.U(torch.full((1, t.D), 0.5, dtype=torch.double)))
        top = U.sort(descending=True).values[: len(U) // 10]
        i, j = torch.triu_indices(len(top), len(top), 1)
        gap = (top[i] - top[j]).abs()
        rows.append(dict(block="A", problem=p, g=g, d=t.D, m=t.m, u_opt=o["u_opt"], x_opt=o["x_opt_native"],
                         n_boundary=sum(1 for v in o["x_opt_native"] if v < 1e-3 or v > 1 - 1e-3),
                         U_median=float(U.median()), U_q90=float(U.quantile(0.9)), U_max_sobol=float(U.max()), sdU=float(U.std()),
                         centre_regret=o["u_opt"] - uc, corner_regret=r["best_corner_regret"],
                         s_repl=t.s, err_top10_repl=float(torch.sigmoid(-gap / t.s).mean()) * 0.8 + 0.1,
                         s_rule03=t03.s, sdU_over_s03=float(U.std()) / t03.s, centre_s03=(o["u_opt"] - uc) / t03.s,
                         corner_s03=r["best_corner_regret"] / t03.s, key=t.cfg.key(), short=t.cfg.short()))
        print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in rows[-1].items() if k != "x_opt"}), flush=True)
    return rows


def run_cells(cells, first_pass_per_problem):
    rows = []
    for p, gs, coords in cells:
        for g in gs:
            tt = time.time()
            try:
                row = screen_one(p, g, "bump", coords, None, None, n=2**14)
            except Exception as e:  # noqa: BLE001
                import traceback; traceback.print_exc()
                row = dict(problem=p, g=g, a="bump", a_coords=list(coords), error=f"{type(e).__name__}: {e}"[:300], **{"pass": False})
            row["screen_wall_s"] = time.time() - tt
            row["code_version"] = code_version()
            rows.append(row)
            print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items() if k in
                              ("problem", "g", "a_coords", "d", "m", "lam", "cost_s", "cost_min_s", "cost_max_s", "corner_s", "centre_s", "sdU_s",
                               "uopt_check_s", "boundary_share", "pass", "fails", "why", "error", "screen_wall_s")}), flush=True)
            if first_pass_per_problem and row.get("pass"):
                break
    return rows


def main():
    blk, out = sys.argv[1], sys.argv[2]
    if blk == "A":
        rows = block_A()
    elif blk == "B":
        rows = run_cells([(p, [g], (0, 1, 2)) for p, g in BOPE_CELLS], False)
    else:
        probs = sys.argv[3:]
        cells = []
        for p in probs:
            base = p.rstrip("g")
            coords = (0, 1, 2) if p.endswith("g") else S_MEMBERS[base]
            cells.append((p, GS, coords))
        rows = run_cells(cells, True)
    json.dump(rows, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
