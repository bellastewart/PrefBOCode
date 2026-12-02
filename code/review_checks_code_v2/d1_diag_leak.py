"""(i) diagnostics on/off -> identical trajectory (v2 engine); (ii) pbo_v2 never touches h / simulate / a / g when diagnostics are off;
(iii) ours never touches task.h / task.a / task.g / task.U outside simulate(), the human and the scorer; exact-h touches h only."""
import os, sys, json, warnings
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy")); warnings.filterwarnings("ignore")
import torch; torch.set_num_threads(1)
import inspect, collections
from pmpbo.methods import v2
from pmpbo.methods import MethodConfig
from pmpbo.task import Task, TaskConfig
cfg = TaskConfig(problem="RE33", a="bump", a_coords=(0, 1, 2, 3), lam=1.0)
calls = collections.Counter()
def wrap(name):
    orig = getattr(Task, name)
    def f(self, *a, **k):
        st = inspect.stack()
        callers = [s.function for s in st[1:6]]
        who = "human" if any(c.startswith("compare_") for c in callers) else "scorer" if any(c in ("utility", "regret") for c in callers) else "simulate" if "simulate" in callers else "U->" if "U" in callers else "METHOD:" + callers[0]
        calls[(name, who)] += 1
        return orig(self, *a, **k)
    setattr(Task, name, f)
for n in ("h", "g", "a", "U", "simulate", "_h_a"): wrap(n)
for kind, kw in (("pbo_v2", {}), ("ours_v2", {}), ("ours_v2", dict(exact_h=True))):
    calls.clear()
    L0 = v2.run_v2(kind, cfg, MethodConfig(name="x", diagnostics=False), 20, 0, schedule="adaptive", beta=1.0, **kw)
    c0 = dict(calls)
    L1 = v2.run_v2(kind, cfg, MethodConfig(name="x", diagnostics=True), 20, 0, schedule="adaptive", beta=1.0, **kw)
    print(kind, kw, "| same queries with diagnostics on/off:", L0["queries"] == L1["queries"], "same recs:", [c["x_rec"] for c in L0["checkpoints"]] == [c["x_rec"] for c in L1["checkpoints"]])
    print("    ground-truth calls with diagnostics OFF:", {f"{k[0]}<-{k[1]}": v for k, v in sorted(c0.items())})
