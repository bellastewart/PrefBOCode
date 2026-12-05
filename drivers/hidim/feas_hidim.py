"""Method-free feasibility check of the hidim candidates (compute node only). Per candidate:
eval time, finiteness on 1024 Sobol designs, piecewise-constancy (directional FD derivatives at step 1e-6 and central
1e-4, 8 points x every outcome), outcome spread. Mazda extras: constraint sign at the benchmark's initial (production)
design, objective structure (total mass vs sum of car masses), common-gauge-count jumpiness.
usage: python -B feas_hidim.py WORKCOPY OUT.jsonl NAME [NAME ...]    (Mazda: run with PMPBO_MAZDA_CON_SIGN unset or set)"""
import json, os, sys, time
W = os.path.abspath(sys.argv[1]); OUT = sys.argv[2]; NAMES = sys.argv[3:]
os.chdir(W); sys.path[:0] = [W]
os.environ.setdefault("OMP_NUM_THREADS", "1")
import warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo import hidim_problems as H
from pmpbo.problems import sobol


def emit(d):
    print(json.dumps(d, default=str), flush=True)
    with open(OUT, "a") as f:
        f.write(json.dumps(d, default=str) + "\n")


def mazda_extra(name):
    sp = H.SPECS[name]
    ev = H._MazdaEval(sp["bin"], sp["d"], sp["n_obj"], sp["n_con"])
    out = {"problem": name, "phase": "mazda_extra", "sha256_expected": H.MAZDA_SHA[sp["bin"]],
           "sha256_found": H._sha(os.path.join(H.BIN_DIR, sp["bin"]))}
    x0 = ev.x0_phys
    out["x0_in_bounds"] = bool(np.all(x0 >= ev.lb.numpy() - 1e-9) and np.all(x0 <= ev.ub.numpy() + 1e-9))
    t = time.time(); o0, c0 = ev.run_phys(x0[None, :]); out["sec_single"] = time.time() - t
    out.update(obj_initial=o0[0].tolist(), con_initial_min=float(c0.min()), con_initial_max=float(c0.max()),
               con_initial_n_pos=int((c0 > 0).sum()), con_initial_n_neg=int((c0 < 0).sum()))
    X = sobol(512, sp["d"], 5).numpy()
    Xp = ev.lb.numpy() + (ev.ub.numpy() - ev.lb.numpy()) * X
    t = time.time(); O, C = ev.run_phys(Xp); out["sec_per_design_batch512"] = (time.time() - t) / 512
    out["obj_min"] = O.min(0).tolist(); out["obj_max"] = O.max(0).tolist()
    k = sp["n_obj"]
    masses = O[:, 2:k]
    out["total_minus_summass_absmax"] = float(np.abs(O[:, 0] - masses.sum(1)).max())
    out["common_count_distinct"] = sorted(set(np.round(O[:, 1], 6).tolist()))[:40]
    out["n_feasible_if_le0"] = int((C <= 0).all(1).sum()); out["n_feasible_if_ge0"] = int((C >= 0).all(1).sum())
    out["con_frac_pos"] = float((C > 0).mean())
    # jumpiness of the common-gauge count: random coordinate steps of size 0.01 and 1e-6 (unit cube) from 64 designs
    rng = np.random.default_rng(0)
    for step in (1e-6, 1e-2, 1e-1):
        Xs = X[:64].copy(); j = rng.integers(0, sp["d"], 64)
        Xs[np.arange(64), j] = np.clip(Xs[np.arange(64), j] + step, 0, 1)
        O2, C2 = ev.run_phys(ev.lb.numpy() + (ev.ub.numpy() - ev.lb.numpy()) * Xs)
        out[f"count_changed_frac_step{step:g}"] = float((np.abs(O2[:, 1] - O[:64, 1]) > 1e-9).mean())
        out[f"mass_changed_frac_step{step:g}"] = float((np.abs(O2[:, 2] - O[:64, 2]) > 0).mean())
        out[f"con_changed_frac_step{step:g}"] = float((np.abs(C2 - C[:64]).max(1) > 0).mean())
    # is the binary rounding thicknesses to the discrete gauges? small steps changing masses says no
    emit(out)


def generic(name):
    sp = H.SPECS[name]
    out = {"problem": name, "phase": "generic"}
    ev = H._get_eval(name)
    d = ev.d
    X = sobol(1024, d, 5).numpy()
    t = time.time(); R = H.evaluate(name, X); out["sec_per_design"] = (time.time() - t) / 1024
    out["finite_frac"] = float(np.isfinite(R).all(1).mean())
    nobj = ev.n_obj
    C = R[:, nobj:]
    out["frac_feasible"] = float((C <= 0).all(1).mean()); out["con_absmed"] = float(np.median(np.abs(C)))
    out["con_distinct_cols"] = int(sum(len(set(np.round(C[:, j], 12))) > 1 for j in range(C.shape[1])))
    full = None
    try:
        P = H.HidimProblem(name)
        out.update(m_total=P.m_total, keep=P.keep, out_lo=P.out_lo.tolist(), out_hi=P.out_hi.tolist())
        full = P
    except Exception as e:  # noqa: BLE001
        out["problem_error"] = f"{type(e).__name__}: {e}"[:300]
    if full is not None:
        P = full
        g = torch.Generator().manual_seed(3)
        zero, rows = 0, []
        for i in range(8):
            x = 0.1 + 0.8 * torch.rand(d, generator=g, dtype=torch.double); v = torch.randn(d, generator=g, dtype=torch.double); v /= v.norm()
            xr = x.clone().requires_grad_(True); y = P.outcomes(xr.unsqueeze(0)).squeeze(0)
            for k in range(P.m_total):
                (gr,) = torch.autograd.grad(y[k], xr, retain_graph=True)
                with torch.no_grad():
                    cd = float((P.outcomes((x + 1e-4 * v).unsqueeze(0)) - P.outcomes((x - 1e-4 * v).unsqueeze(0)))[0, k] / 2e-4)
                rows.append((float(gr @ v), cd))
                zero += int(abs(float(gr @ v)) < 1e-12 and abs(cd) < 1e-12)
        out["fd_zero_frac"] = zero / len(rows)
        a = np.array(rows); den = np.maximum(np.abs(a[:, 1]), 1e-12)
        out["fd_vs_central_relerr_median"] = float(np.median(np.abs(a[:, 0] - a[:, 1]) / den))
        with torch.no_grad():
            Y = P.outcomes(torch.from_numpy(X))
        out["y_q05_q95"] = torch.quantile(Y, torch.tensor([0.05, 0.95], dtype=torch.double), dim=0).tolist()
        out["y_frac_mode"] = [float((torch.round(Y[:, k], decimals=9) == torch.round(Y[:, k], decimals=9).mode().values).double().mean()) for k in range(Y.shape[1])]
    emit(out)


def run_all():
  for name in NAMES:
    t = time.time()
    try:
        if H.SPECS[name]["kind"] == "mazda" and os.environ.get("MAZDA_EXTRA") == "1":
            mazda_extra(name)
        else:
            generic(name)
    except Exception as e:  # noqa: BLE001
        import traceback; traceback.print_exc()
        emit({"problem": name, "error": f"{type(e).__name__}: {e}"[:400]})
    print(f"{name} done in {time.time() - t:.1f}s", flush=True)


if __name__ == "__main__":
    run_all()
