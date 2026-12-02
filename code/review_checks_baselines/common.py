"""Shared set-up for the review checks of notes/27. Imports the package from a COPY of the frozen snapshot
(code_copy/, code hash 86f912d7d92840dd); nothing is written to the snapshot or to any results directory.
Method runs use the DEVELOPMENT task only (RE37, bump a on coordinates 0-3, lambda = 1)."""
import os, sys, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "code_copy"))
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[k] = "1"
import torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig  # noqa: E402
from pmpbo.methods import MethodConfig  # noqa: E402
DEV = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2, 3), lam=1.0, target_err=0.3)
def mcfg(name, **kw):
    return MethodConfig(name=name, checkpoint_every=10, **kw)
