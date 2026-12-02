"""The self-duel freeze: reproduce results_v2/native pbo_v2_beta05 (dev cell) and rerun with a one-line fix
(if every plausible candidate is a (near-)copy of the incumbent, add the optimistic challenger to the set)."""
import os, sys, json, glob, warnings
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "snapshot_copy")); warnings.filterwarnings("ignore")
import torch; torch.set_num_threads(1)
import numpy as np
from pmpbo.methods import v2, MethodConfig
from pmpbo.task import TaskConfig
orig = v2.plausible_set
def fixed(mu, vt, uh2, beta, dup=None):
    mask, ihat, it = orig(mu, vt, uh2, beta, dup)
    if dup is not None and not bool((mask & ~dup[:, ihat]).any()): mask[it] = True
    return mask, ihat, it
def nself(L): return sum(q["type"] == "D" and q["x1"] == q["x2"] for q in L["queries"])
R = "/global/u2/i/istewart/prefBO/results_v2/native"
for kind, beta, name in (("pbo_v2", 0.5, "pbo_v2_beta05"), ("pbo_v2", 1.0, "pbo_v2_beta1")):
    rows = []
    for s in range(5):
        log = json.load(open(glob.glob(f"{R}/RE37_chebyshev_held_back_lam1_dnat_*__{name}__b60__s{s}.json")[0]))
        v2.plausible_set = orig
        a = v2.run_v2(kind, TaskConfig(), MethodConfig(name=name), 60, s, schedule="adaptive", beta=beta)
        v2.plausible_set = fixed
        b = v2.run_v2(kind, TaskConfig(), MethodConfig(name=name), 60, s, schedule="adaptive", beta=beta)
        rows.append((log["final"]["regret"], a["final"]["regret"], b["final"]["regret"]))
        print(f"{name} seed {s}: logged regret {log['final']['regret']:.4f} self-duels {nself(log)} | snapshot rerun {a['final']['regret']:.4f} self-duels {nself(a)} same queries as log: {a['queries'] == log['queries']} | with fix {b['final']['regret']:.4f} self-duels {nself(b)}")
    r = np.array(rows); se = lambda v: v.std(ddof=1) / np.sqrt(len(v))
    print(f"   {name}: logged {r[:,0].mean():.4f} ± {se(r[:,0]):.4f} | snapshot {r[:,1].mean():.4f} ± {se(r[:,1]):.4f} | fixed {r[:,2].mean():.4f} ± {se(r[:,2]):.4f}")
v2.plausible_set = orig
