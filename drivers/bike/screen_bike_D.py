"""BIKE Part D (amendment + addendum) screening; screen_bike.py re-indexed for m_total = 6, plus the extra pass
condition (U optimum passes all 31 geometric checks and SF >= 1) and the reports of PLAN.md Part D.
BIKE step 2b (prefbo env, compute node): problem sanity checks, then method-free lambda screening by the notes/47 §3
rule, exactly as MOPTA08 (screen_v5.screen_one, unchanged), with a = held_back (default TaskConfig, held_back = -1).
usage: python -B screen_bike.py WORKCOPY OUT.json"""
import json, os, sys, time
W = os.path.abspath(sys.argv[1]); OUTF = os.path.abspath(sys.argv[2])
os.chdir(W); sys.path[:0] = [W, os.path.join(W, "scripts")]
os.environ.setdefault("OMP_NUM_THREADS", "1")
import warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
t_start = time.time()
log = lambda *a: print(f"[{time.time() - t_start:8.1f}s]", *a, flush=True)  # noqa: E731

from pmpbo.problems import get_problem, sobol, RANGE_SEED
from pmpbo.util import code_version
import pmpbo.bike_problem as BP
assert "bikebench" not in sys.modules
P = get_problem("BIKE")
log("code_version", code_version(), "BOX_W", BP.BOX_W, "d", P.d, "m_total", P.m_total)
log("out_lo", P.out_lo.tolist()); log("out_hi", P.out_hi.tolist())
spec = json.load(open(BP.SPEC_FILE))
# (1) the reference bike through the problem: x01 of the reference, compare with the spec's stored outputs
ref = torch.tensor(spec["ref_values"], dtype=torch.double)
x_ref = ((ref - P.lb) / (P.ub - P.lb)).unsqueeze(0)
Y = P.module_outputs(x_ref)[0]
log("ref through problem: max|diff| vs spec outputs", float((Y - torch.tensor(spec["ref_outputs"], dtype=torch.double)).abs().max()))
# (2) range-sample statistics (method-free): KS floor, feasibility, correlations
X = sobol(2**16, P.d, RANGE_SEED)
with torch.no_grad():
    Ym = torch.cat([P.module_outputs(c) for c in X.split(8192)])
    R = P.from_module(Ym)
C = Ym[:, 4:6]
log("KS - max c: max %.4f median %.5f; corr(KS, max c) %.6f" % (float((-R[:, 3] - C.max(1).values).max()), float((-R[:, 3] - C.max(1).values).median()),
    float(np.corrcoef(-R[:, 3].numpy(), C.max(1).values.numpy())[0, 1])))
log("geom sd (31):", np.round(P.geom_sd.numpy(), 4).tolist(), "excluded constant checks:", (~P.geom_keep).nonzero().flatten().tolist())
log("geometric-violation outcome: raw min %.4f median %.4f max %.4f; corr with (#violated checks) %.3f" % (
    float(R[:, 4].min()), float(R[:, 4].median()), float(R[:, 4].max()), float(np.corrcoef(R[:, 4].numpy(), (Ym[:, 8:] > 0).sum(1).double().numpy())[0, 1])))
geom = (Ym[:, 8:] <= 0).all(1); val = Ym[:, 7] <= 0; sf = (C <= 0).all(1)
log("range sample: frac geom %.3f, validity %.3f, SF>=1 both %.3f (planar %.3f, ecc %.3f), all %.3f" % (
    geom.double().mean(), val.double().mean(), sf.double().mean(), (C[:, 0] <= 0).double().mean(), (C[:, 1] <= 0).double().mean(), (geom & val & sf).double().mean()))
Yn = (R - P.out_lo) / (P.out_hi - P.out_lo)
log("normalised outcome spread: frac > 0.95 per output", [round(float((Yn[:, k] > 0.95).double().mean()), 4) for k in range(6)],
    "min", Yn.min(0).values.numpy().round(3).tolist(), "max", Yn.max(0).values.numpy().round(3).tolist())
log("corr matrix of normalised outputs (h0..h4, a):\n" + str(np.corrcoef(Yn.numpy().T).round(3)))
from scipy.stats import spearmanr
usab = Ym[:, 6].numpy()
corr_u = {k: dict(pearson=float(np.corrcoef(usab, Yn[:, k].numpy())[0, 1]), spearman=float(spearmanr(usab, Yn[:, k].numpy()).correlation)) for k in range(5)}
log("corr(usability score, outcome k) [k = -mass, -planar, -transverse, -KS, -geomviol]:", json.dumps(corr_u))
frac_geom = float(geom.double().mean())
# (3) FD vs autograd (directional), on h outcomes
g = torch.Generator().manual_seed(3)
x = 0.2 + 0.6 * torch.rand(P.d, generator=g, dtype=torch.double); v = torch.randn(P.d, generator=g, dtype=torch.double); v /= v.norm()
xr = x.clone().requires_grad_(True); y = P.outcomes(xr.unsqueeze(0)).squeeze(0); chk = []
for k in range(6):
    (gr,) = torch.autograd.grad(y[k], xr, retain_graph=True)
    with torch.no_grad():
        cd = (P.outcomes((x + 1e-3 * v).unsqueeze(0)) - P.outcomes((x - 1e-3 * v).unsqueeze(0)))[0, k] / 2e-3
    chk.append({"outcome": k, "autograd_dir": float(gr @ v), "central_dir_h1e-3": float(cd)})
log("FD gradient check", chk)
xg = sobol(64, P.d, 5).requires_grad_(True); P.outcomes(xg).sum().backward()
log("gradients finite on 64 Sobol points:", bool(torch.isfinite(xg.grad).all()), "frac nonzero", float((xg.grad != 0).double().mean()))

# (4) screening, unchanged rule
import screen_v5
OK = {"min cost over near-maximisers >= 3 s", "cube centre >= 3 s"}
tt = time.time()
try:
    row = screen_v5.screen_one("BIKE", "chebyshev", "held_back", (0, 1, 2), None, None, n=2**14)
except Exception as e:  # noqa: BLE001 -- an error is a fail
    import traceback; traceback.print_exc()
    row = dict(problem="BIKE", g="chebyshev", a="held_back", a_coords=[0, 1, 2], error=f"{type(e).__name__}: {e}"[:300])
row.update(a_coords_task=[0, 1, 2], amendment="D", frac_box_geom_all31=frac_geom, corr_usability=corr_u, screen_wall_s=time.time() - tt, code_version=code_version(), box_w=BP.BOX_W, fd_check=chk,
           prereg_pass=("fails" in row and row.get("lam") is not None and set(row["fails"]) <= OK),
           pass_under_mopta_amendment=("fails" in row and row.get("lam") is not None and set(row["fails"]) <= OK | {"cached optimum not beaten (> 0.01 s)"}))
print(json.dumps(row, default=str), flush=True)
json.dump([row], open(OUTF, "w"), indent=1, default=str)

# (5) method-free description of the optima (reported, decides nothing)
if row.get("lam") is not None:
    from pmpbo.scoring import get_optimum
    from pmpbo.task import Task, TaskConfig
    out = {}
    for lam in (0.0, row["lam"]):
        t = Task(TaskConfig(problem="BIKE", g="chebyshev", a="held_back", a_coords=(0, 1, 2), lam=lam))
        o = get_optimum(t); xo = torch.tensor(o["x_opt_native"], dtype=torch.double).unsqueeze(0)
        with torch.no_grad():
            Yo = P.module_outputs(xo)[0]; ho = t.h(xo)[0]
        out[str(lam)] = dict(u_opt=o["u_opt"], h=ho.tolist(), a_raw_norm=float(P.outcomes(xo)[0, 5]), mass=float(Yo[0]),
                             SF_planar=float(1 - Yo[4]), SF_ecc=float(1 - Yo[5]), usability_score=float(Yo[6]), validity=float(Yo[7]),
                             geom_pass=bool((Yo[8:] <= 0).all()), n_geom_fail=int((Yo[8:] > 0).sum()),
                             geom_failed=[spec["output_names"][8 + j] for j in (Yo[8:] > 0).nonzero().flatten().tolist()],
                             sf_ge_1=bool((Yo[4:6] <= 0).all()),
                             x_usab=xo[0, :3].tolist(), n_boundary=int(((xo < 1e-3) | (xo > 1 - 1e-3)).sum()))
        log("optimum at lam", lam, json.dumps(out[str(lam)]))
    # ---- addendum: extra pass condition + best U among passing vs failing designs
    lam = row["lam"]; ou = out[str(lam)]
    extra_ok = bool(ou["geom_pass"] and ou["sf_ge_1"])
    from scipy.optimize import minimize
    from pmpbo import scoring as SC
    t = Task(TaskConfig(problem="BIKE", g="chebyshev", a="held_back", a_coords=(0, 1, 2), lam=lam)); s_ = t.s; u_opt = out[str(lam)]["u_opt"]
    n_opt = SC.OPT_N_OVERRIDE.get("BIKE", SC.OPT_N)
    Xo = sobol(n_opt, P.d, SC.OPT_SEED)
    with torch.no_grad():
        Uo = torch.cat([SC._native_U(t, c) for c in Xo.split(8192)])
    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True); u = SC._native_U(t, x.unsqueeze(0)).squeeze(0)
        (g,) = torch.autograd.grad(u, x); return -u.item(), -g.numpy()
    ends = []
    for i in Uo.argsort(descending=True)[:SC.OPT_STARTS]:
        res = minimize(fun, Xo[i].numpy(), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * P.d,
                       options={"maxiter": 500, "ftol": 1e-14, "gtol": 1e-10})
        ends.append(np.clip(res.x, 0.0, 1.0))
    E = torch.tensor(np.array(ends))
    pool = torch.cat([E, X, Xo])  # endpoints, range sample, optimiser's Sobol sample
    src = np.array(["endpoint"] * len(E) + ["range"] * len(X) + ["opt_sobol"] * len(Xo))
    with torch.no_grad():
        Up = torch.cat([t.U(c) for c in pool.split(8192)]); Yp = torch.cat([P.module_outputs(c) for c in pool.split(8192)])
    okp = ((Yp[:, 8:] <= 0).all(1) & (Yp[:, 4:6] <= 0).all(1)).numpy()
    def best(mask):
        if not mask.any(): return None
        j = int(np.where(mask)[0][np.argmax(Up.numpy()[mask])]); return dict(regret_s=(u_opt - float(Up[j])) / s_, source=str(src[j]))
    feas_cmp = dict(n_endpoints=len(E), endpoints_pass=int(okp[:len(E)].sum()),
                    best_pass=best(okp), best_fail=best(~okp),
                    best_pass_endpoints=best(okp & (src == "endpoint")), best_fail_endpoints=best(~okp & (src == "endpoint")))
    log("extra condition (U optimum passes 31 checks and SF>=1):", extra_ok)
    log("best U among passing vs failing designs (regret in s):", json.dumps(feas_cmp))
    verdict = dict(original_rule_pass=row["prereg_pass"], extra_condition_pass=extra_ok, final_pass=bool(row["prereg_pass"] and extra_ok),
                   mopta_amended_rule_pass=row["pass_under_mopta_amendment"], corner_s=row.get("corner_s"))
    log("VERDICT", json.dumps(verdict))
    json.dump(dict(row=row, optima=out, feasibility_compare=feas_cmp, verdict=verdict), open(OUTF.replace(".json", "_optima.json"), "w"), indent=1, default=str)
log("DONE")
