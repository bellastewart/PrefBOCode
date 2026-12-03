"""Part D: the btr copy computes its own BIKE ranges / stats; they must equal v11_bike's (determinism across copies)."""
import json, os, sys
W = "/pscratch/sd/i/istewart/prefbo_runs/workcopies/v11_bike_btr"; os.chdir(W); sys.path.insert(0, W)
import warnings; warnings.filterwarnings("ignore")
from pmpbo.task import Task, TaskConfig
from pmpbo.util import code_version
t = Task(TaskConfig(problem="BIKE", g="chebyshev", a="held_back", a_coords=(0, 1, 2), lam=0.0))
A = json.load(open(W + "/pmpbo/data/outcome_ranges.json"))["BIKE"]
B = json.load(open("/pscratch/sd/i/istewart/prefbo_runs/workcopies/v11_bike/pmpbo/data/outcome_ranges.json"))["BIKE"]
SA = json.load(open(W + "/pmpbo/data/task_stats.json")); SB = json.load(open("/pscratch/sd/i/istewart/prefbo_runs/workcopies/v11_bike/pmpbo/data/task_stats.json"))
k = t.cfg.hidden_key()
print("btr code_version", code_version(), "ranges identical:", A == B, "stats identical:", SA[k] == SB[k])
