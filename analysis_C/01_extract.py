#!/usr/bin/env python
"""C1 constraints confirmation: completeness check + extraction + independent re-evaluation of every logged design.

Reads the 840 run logs (read-only), compares them with the task file, re-evaluates U, constraints and U_c of every
recommended and queried design with a private copy of the code snapshot (v3_ca90ac5), and writes tidy CSVs:

  runs.csv         one row per run (counts, simulations, duel feasibility shares, first feasible recommendation)
  checkpoints.csv  one row per run and checkpoint (logged regret, re-evaluated U / feasibility / U_c)
  completeness.txt runs vs task file, seed balance, failure records, code versions, logged-vs-recomputed mismatches
  best_feasible.json  best feasible U found among ALL logged designs, per hidden task (for the optimum check)

usage: python 01_extract.py <snapshot_copy_dir>
"""
import glob
import json
import os
import shlex
import sys
from collections import Counter, defaultdict

import numpy as np
import pandas as pd
import torch

SNAP = sys.argv[1]
sys.path.insert(0, SNAP)
from pmpbo.task import Task, TaskConfig  # noqa: E402

torch.set_num_threads(1)
OUT = os.path.dirname(os.path.abspath(__file__))
RUNS = "/pscratch/sd/i/istewart/prefbo_runs"
DIRS = ["v3_C1_constraints", "v3_C1_margin20", "v3_C1_uonly"]
TASKFILE = "/global/u2/i/istewart/prefBO/results_v3/slurm_tasks/C1_constraints.tasks"
rep = []


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    rep.append(s)


# ---------------------------------------------------------------- task file
want = Counter()
for line in open(TASKFILE):
    t = shlex.split(line)
    if not t:
        continue
    g = lambda k, d=None: t[t.index(k) + 1] if k in t else d  # noqa: E731
    want[(os.path.basename(g("--out")), g("--problem"), g("--a"), float(g("--lam")), g("--human", "penalised"), float(g("--pen-margin", 5)), g("--method"),
          int(g("--seed")), int(g("--budget")))] += 1
P(f"task file: {sum(want.values())} lines, {len(want)} distinct")

# ---------------------------------------------------------------- logs
have = Counter()
tasks = {}
rows, cps = [], []
best = defaultdict(lambda: {"U": -np.inf})
mism = Counter()
max_abs = defaultdict(float)
for d in DIRS:
    fl = sorted(glob.glob(f"{RUNS}/{d}/*"))
    nj = [f for f in fl if not f.endswith(".json")]
    P(f"{d}: {len(fl)} files, non-json: {[os.path.basename(f) for f in nj]}")
    for f in fl:
        if not f.endswith(".json"):
            continue
        L = json.load(open(f))
        t, c = L["task"], L["cli"]
        have[(d, t["problem"], t["a"], float(t["lam"]), t["human"], float(t["pen_margin"]), c["method"], L["seed"], L["budget"])] += 1
        cfgd = dict(t)
        cfgd["a_coords"] = tuple(cfgd["a_coords"])
        cfg = TaskConfig(**cfgd)
        assert cfg.key() == L["task_key"], f
        if L["task_key"] not in tasks:
            tasks[L["task_key"]] = Task(cfg)
        T = tasks[L["task_key"]]
        s = L["noise_scale_s"]
        hid = f"{t['problem']}|{t['a']}|lam={t['lam']:g}"
        setting = "main" if d == "v3_C1_constraints" else ("margin20" if d == "v3_C1_margin20" else "uonly")
        base = dict(dir=d, setting=setting, task_key=L["task_key"], hidden=hid, problem=t["problem"], human=t["human"], pen_margin=t["pen_margin"],
                    method=c["method"], seed=L["seed"], s=s, u_opt=L["u_opt"], pen_delta=L["constraints"]["pen_delta"], v_med=L["constraints"]["v_med"],
                    feasible_fraction=L["refs"]["feasible_fraction"], code=L["code_version"])

        def ev(X):
            X = torch.tensor(np.atleast_2d(np.array(X, float)), dtype=torch.double)
            with torch.no_grad():
                return T.U(X).numpy(), T.feasible(X).numpy(), T.violation(X).numpy(), T.U_c(X).numpy()

        # ---- recommendations
        Xr = [cp["x_rec"] for cp in L["checkpoints"]] + [L["final"]["x_rec"]]
        U, fe, vi, Uc = ev(Xr)
        for i, cp in enumerate(L["checkpoints"]):
            if bool(fe[i]) != bool(cp["feasible"]):
                mism["feasible flag"] += 1
            dr = abs((L["u_opt"] - Uc[i]) - cp["regret"]) / s
            max_abs["regret (s)"] = max(max_abs["regret (s)"], dr)
            if dr > 1e-6:
                mism["regret"] += 1
            cps.append(dict(**base, n_human=cp["n_human"], regret_logged=cp["regret"], feasible=bool(fe[i]), violation=float(vi[i]), U=float(U[i]),
                            Uc=float(Uc[i]), N_S=cp.get("N_S"), N_O=cp.get("N_O"), N_D=cp.get("N_D"),
                            on_boundary=int(np.sum((np.array(cp["x_rec"]) < 1e-3) | (np.array(cp["x_rec"]) > 1 - 1e-3)))))
        if abs((L["u_opt"] - Uc[-1]) - L["final"]["regret"]) / s > 1e-6 or abs(L["final"]["regret"] - L["checkpoints"][-1]["regret"]) / s > 1e-9:
            mism["final vs last checkpoint / recomputed"] += 1
        # ---- queries
        Q = L["queries"]
        allx, tags = [], []
        nd = nd_inf = no = no_inf = 0
        dd_by = Counter()
        nh = 0
        sims_feas = sims = 0
        first_feas_design_shown = None
        for q in Q:
            if q["type"] in ("S", "U"):
                sims += 1
                sims_feas += bool(q.get("feas"))
                if "x" in q:
                    allx.append(q["x"]); tags.append(("sim", None))
            else:
                nh += 1
                allx += [q["x1"], q["x2"]]; tags += [(q["type"], nh), (q["type"], nh)]
        if allx:
            Uq, fq, vq, _ = ev(allx)
            i = 0
            nh = 0
            for q in Q:
                if q["type"] in ("S", "U"):
                    if "x" in q:
                        if "feas" in q and bool(q["feas"]) != bool(fq[i]):
                            mism["sim feas flag"] += 1
                        i += 1
                    continue
                nh += 1
                f1, f2 = bool(fq[i]), bool(fq[i + 1])
                if (bool(q["feas1"]), bool(q["feas2"])) != (f1, f2):
                    mism["duel feas flag"] += 1
                inf = not (f1 and f2)
                if q["type"] == "D":
                    nd += 1; nd_inf += inf
                    w = "le20" if nh <= 20 else ("21_40" if nh <= 40 else "41_60")
                    dd_by[w] += 1; dd_by[w + "_inf"] += inf
                    if (f1 or f2) and first_feas_design_shown is None:
                        first_feas_design_shown = nh
                else:
                    no += 1; no_inf += inf
                i += 2
            fm = fq.astype(bool)
            if fm.any():
                j = int(np.argmax(np.where(fm, Uq, -np.inf)))
                if Uq[j] > best[hid]["U"]:
                    best[hid] = {"U": float(Uq[j]), "x": list(map(float, allx[j])), "from": f"{os.path.basename(f)} query"}
        fm = fe.astype(bool)
        if fm.any():
            j = int(np.argmax(np.where(fm, U, -np.inf)))
            if U[j] > best[hid]["U"]:
                best[hid] = {"U": float(U[j]), "x": list(map(float, Xr[j])), "from": f"{os.path.basename(f)} recommendation"}
        cn = L["counts"]
        if c["method"] != "oracle" and cn["N_O"] + cn["N_D"] != L["budget"]:
            mism["N_O+N_D != budget"] += 1
        if len(L["checkpoints"]) != 12 or [cp["n_human"] for cp in L["checkpoints"]] != list(range(5, 61, 5)):
            mism["checkpoint grid"] += 1
        ff = [cp["n_human"] for cp, fz in zip(L["checkpoints"], fe) if fz]
        # last checkpoint after which every recommendation is feasible
        stay = None
        for cp, fz in zip(L["checkpoints"][::-1], fe[:-1][::-1]):
            if not fz:
                break
            stay = cp["n_human"]
        fs = L.get("feas_sims") or {}
        how = Counter(q.get("how") for q in Q if q["type"] in ("S", "U"))
        rows.append(dict(**base, N_S=cn["N_S"], N_O=cn["N_O"], N_D=cn["N_D"], sims=sims, sims_feasible=sims_feas, sims_init=how.get("sobol_init", 0),
                         feas_search=fs.get("feas_search", 0) if fs else how.get("feas_search", 0), feas_verify=fs.get("feas_verify", 0) if fs else 0,
                         n_design_duels=nd, n_design_duels_infeasible=nd_inf, n_outcome_duels=no, n_outcome_duels_infeasible=no_inf,
                         dd_le20=dd_by["le20"], dd_le20_inf=dd_by["le20_inf"], dd_21_40=dd_by["21_40"], dd_21_40_inf=dd_by["21_40_inf"],
                         dd_41_60=dd_by["41_60"], dd_41_60_inf=dd_by["41_60_inf"],
                         first_feasible_rec=ff[0] if ff else np.nan, feasible_from=stay if stay is not None else np.nan,
                         first_duel_with_feasible_design=first_feas_design_shown if first_feas_design_shown is not None else np.nan,
                         fit_failures=L.get("fit_failures", 0), wall_s=L["timing"]["total"], bope_floor=L["refs"]["bope_floor"],
                         best_feasible_corner=L["refs"]["best_feasible_corner_regret"], random_feasible_60=L["refs"]["random_feasible_60"],
                         random_120=L["refs"]["random_120"], constraint_gain=L["refs"]["constraint_gain"],
                         share_dd_logged=L["constraints"]["share_infeasible_design_duels"]))
        if L["constraints"]["n_design_duels_infeasible"] != nd_inf or L["constraints"]["n_design_duels"] != nd:
            mism["design-duel infeasible count"] += 1

P(f"logs: {sum(have.values())} runs, {len(have)} distinct cells")
P("in task file but no log:", sorted(set(want) - set(have)))
P("log but not in task file:", sorted(set(have) - set(want)))
P("duplicates:", [k for k, v in have.items() if v > 1], [k for k, v in want.items() if v > 1])
R, C = pd.DataFrame(rows), pd.DataFrame(cps)
bal = R.groupby(["setting", "task_key", "method"]).seed.apply(lambda v: tuple(sorted(v)))
P("seed sets per (setting, task, method):", Counter(bal.values))
P("code versions:", Counter(R.code))
P("fit failures (sum per method):", R.groupby("method").fit_failures.sum().to_dict())
P("logged-vs-recomputed mismatches:", dict(mism), "| max |regret recomputed - logged| in s:", dict(max_abs))
P("failure records (*.failed) anywhere:", sum(len(glob.glob(f"{RUNS}/{d}/*.failed")) for d in DIRS))
P("\nu_opt / s / Delta per task key:")
for k, g in R.groupby("task_key"):
    P(f"  {g.problem.iloc[0]} human={g.human.iloc[0]} margin={g.pen_margin.iloc[0]:g}: u_opt={g.u_opt.unique()} s={g.s.unique()} Delta/s={(g.pen_delta / g.s).unique()} "
      f"feasible_fraction={g.feasible_fraction.unique()} n={len(g)}")
C["regret_s"] = (C.u_opt - C.Uc) / C.s
P("\nnegative regrets (recomputed, in s) per task key:")
neg = C[C.regret_s < -1e-9]
P(neg.groupby(["problem", "setting", "method"]).regret_s.agg(["count", "min"]).to_string() if len(neg) else "  none")
P("feasible recommendations with U > u_opt:", int(((C.U > C.u_opt) & C.feasible).sum()))
P("\nbest feasible U among all logged designs vs cached optimum:")
for hid, b in best.items():
    g = R[R.hidden == hid]
    P(f"  {hid}: best logged feasible U = {b['U']:.9f}, cached u_opt = {g.u_opt.unique()}, excess = {(b['U'] - g.u_opt.iloc[0]) / g.s.iloc[0]:+.4f} s ({b['from']})")
json.dump(best, open(f"{OUT}/best_feasible.json", "w"), indent=1)
R.to_csv(f"{OUT}/runs.csv", index=False)
C.to_csv(f"{OUT}/checkpoints.csv", index=False)
open(f"{OUT}/completeness.txt", "w").write("\n".join(rep) + "\n")
