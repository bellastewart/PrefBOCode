"""Re-run one pilot configuration (optionally instrumented, optionally with another thread count or diagnostics off)
and compare the result with the pilot log.   usage: c8_rerun.py METHOD LAM SEED THREADS [nodiag] [budget=N] [problem=NAME]"""
import glob, json, os, sys, copy
method, lam, seed, threads = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
opts = sys.argv[5:]
os.environ["OMP_NUM_THREADS"] = str(threads); os.environ["MKL_NUM_THREADS"] = str(threads)
import numpy as np, torch, warnings
torch.set_num_threads(threads)
sys.path.insert(0, ".")
import pmpbo
from pmpbo import models as M
from pmpbo.methods import MethodConfig, run
from pmpbo.task import TaskConfig
warnings.simplefilter("ignore")
budget = next((int(o.split("=")[1]) for o in opts if o.startswith("budget=")), 60)
problem = next((o.split("=")[1] for o in opts if o.startswith("problem=")), "RE37")
HYP = []
_orig = M.fit_pairwise


def wrapped(X, comps, covar_module=None, offset=None, prev=None, refit=True):
    m = _orig(X, comps, covar_module=covar_module, offset=offset, prev=prev, refit=refit)
    k = m.covar_module
    rec = {"n_cmp": int(len(comps)), "dim": int(X.shape[-1]), "offset": offset is not None, "refit": refit, "outputscale": float(k.outputscale)}
    bk = k.base_kernel
    if hasattr(bk, "rho"):
        rec["rho"] = float(bk.rho); rec["ls_y"] = bk.k_y.lengthscale.flatten().tolist(); rec["ls_a"] = bk.k_a.lengthscale.flatten().tolist()
    else:
        rec["ls"] = bk.lengthscale.flatten().tolist()
    rec["max_abs_f"] = float(m.utility.abs().max())
    HYP.append(rec)
    return m


M.fit_pairwise = wrapped
cap = next((float(o.split("=")[1]) for o in opts if o.startswith("cap=")), None)
if cap is not None:  # counterfactual: widen the output-scale prior box / constraint (reviewer's script only)
    from gpytorch.kernels import ScaleKernel
    from gpytorch.priors import SmoothedBoxPrior
    from gpytorch.constraints import Interval
    M._scaled = lambda base: ScaleKernel(base, outputscale_prior=SmoothedBoxPrior(a=1e-2, b=cap), outputscale_constraint=Interval(lower_bound=5e-3, upper_bound=2 * cap, initial_value=1.0), dtype=torch.double)
mc = MethodConfig(name=method, diagnostics="nodiag" not in opts)
log = run(method, TaskConfig(problem=problem, lam=lam), mc, budget, seed)
log["hyp_trace"] = HYP
tag = f"{problem}_{method}_lam{lam:g}_s{seed}_t{threads}_b{budget}" + ("_nodiag" if "nodiag" in opts else "") + (f"_cap{cap:g}" if cap else "")
json.dump(log, open(f"review_checks_code/rerun_{tag}.json", "w"))


def strip(L, diag=True):
    L = copy.deepcopy(L)
    for k in ("timing", "cli", "threads", "hyp_trace", "method"):
        L.pop(k, None)
    for c in L["checkpoints"]:
        c.pop("wall_s", None)
        if not diag:
            c.pop("diag", None)
    return L


print(f"[{tag}] final regret {log['final']['regret']:.6f}; fit_status {log.get('fit_status')}; wall {log['timing']['total']:.0f}s")
if problem == "RE37" and budget == 60:
    f = glob.glob(f"../results/pilot_re37/RE37_chebyshev_held_back_lam{lam:g}_dnat_*__{method}__b60__s{seed}.json")[0]
    P = json.load(open(f))
    a, b = strip(log, "nodiag" not in opts), strip(P, "nodiag" not in opts)
    same = a == b
    qa, qb = a["queries"], b["queries"]
    n = 0
    while n < min(len(qa), len(qb)) and qa[n] == qb[n]:
        n += 1
    ra, rb = [c["regret"] for c in a["checkpoints"]], [c["regret"] for c in b["checkpoints"]]
    print(f"[{tag}] identical to pilot log (1 thread): {same}; first differing query index {n} of {len(qb)}; max |regret diff| over checkpoints {max(abs(x - y) for x, y in zip(ra, rb)):.3e}; final pilot {rb[-1]:.6f} vs rerun {ra[-1]:.6f}")
if HYP:
    osc = np.array([h["outputscale"] for h in HYP if h["refit"]])
    print(f"[{tag}] refits: {len(osc)}; outputscale after refit: min {osc.min():.2f} median {np.median(osc):.2f} max {osc.max():.2f}; share within 1% of the prior edge 100: {(np.abs(osc - (cap or 100)) < 0.01 * (cap or 100)).mean():.2f}; share >= 95: {(osc >= 95).mean():.2f}")
    for kind in (False, True):
        o = np.array([h["outputscale"] for h in HYP if h["refit"] and h["offset"] == kind])
        if len(o):
            print(f"[{tag}]   offset={kind}: n={len(o)} outputscale median {np.median(o):.2f} [min {o.min():.3f}, max {o.max():.2f}] last {o[-1]:.2f}")
