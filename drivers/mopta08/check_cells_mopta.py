"""notes/68 §1: per MOPTA08 cell, print task key, u_opt, s, c_a and refs from the copy's caches (no binary call).
Run once with cwd = each copy; the outputs must be identical.  usage: python -B check_cells_mopta.py COPY LAM_A [COORDS_B LAM_B]"""
import json, os, sys
W = os.path.abspath(sys.argv[1]); os.chdir(W); sys.path.insert(0, W)
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import OPT_FILE, REF_FILE
from pmpbo.util import read_json
cells = [((0, 1, 2), float(sys.argv[2]))]
if len(sys.argv) > 4:
    cells.append((tuple(int(c) for c in sys.argv[3].split(",")), float(sys.argv[4])))
opt, ref = read_json(OPT_FILE), read_json(REF_FILE)
for co, lam in cells:
    t = Task(TaskConfig(problem="MOPTA08", g="chebyshev", a="bump", a_coords=co, held_back=None, lam=lam))
    k = t.cfg.key()
    print(json.dumps({"key": k, "s": t.s, "c_a": t.c_a, "u_opt": opt[k]["u_opt"], "refs": ref[k], "ranges": [t.prob.out_lo.tolist(), t.prob.out_hi.tolist()]}, sort_keys=True))
