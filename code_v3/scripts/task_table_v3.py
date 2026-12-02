#!/usr/bin/env python
"""Screening table for constrained tasks (notes/16_constraints.md, design question (d)). Hidden functions only; no
method is run.

    python scripts/task_table_v3.py --problems CRE21 CRE22 CRE23 CRE24 CRE31 CRE32 CRE51 [--json out.json]

For each problem the candidate unmeasured parts are tried in a fixed order and the FIRST one that passes is the task:
    held-back last objective (only if the problem has >= 3 objectives), lambda = 1, 2, 4;
    then the interior `bump` on the first min(4, d) coordinates with every objective measured, lambda = 1, 2, 4.
Keep rule (all in units of the noise scale s, computed over feasible designs):
    R1  at least 256 feasible designs among 2^18 Sobol points (feasible fraction >= 0.1 %)
    R2  constraints active: max_box U - max_feasible U >= 3 s  (the unconstrained optimum is infeasible and it matters)
    R3  BOPE floor >= 3 s            (regret of the feasible maximiser of g(h) alone)
    R4  best FEASIBLE corner >= 3 s  (or no feasible corner)
    R5  2 <= sd(U over feasible designs) / s <= 30
    R6  optimum validated: >= 3 SLSQP starts agree with the best value to 1e-6 and the derivative-free polish gains < 0.05 s
"""
import argparse
import json
import os
import sys
import time
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
warnings.filterwarnings("ignore")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--problems", nargs="+", required=True)
    ap.add_argument("--json", default=None)
    ap.add_argument("--pen-margin", type=float, default=5.0)
    a = ap.parse_args()
    import torch

    from pmpbo.problems import get_problem, sobol
    from pmpbo.scoring import get_optimum, get_refs
    from pmpbo.task import Task, TaskConfig

    rows, chosen = [], {}
    print("| problem | a | λ | d | m (measured) | constraints | feasible fraction | s | sd(U_feas)/s | sd(U_c)/s | constraint gain / s | box optimum infeasible | active at optimum | BOPE floor / s | best feasible corner / s | best of 60 random feasible / s | Δ / s | SLSQP agree | ms per 1000 designs | fails | keep |")
    print("|" + " --- |" * 21)
    for p in a.problems:
        try:
            prob = get_problem(p)
            X = sobol(1000, prob.d, 3)
            t0 = time.perf_counter()
            with torch.no_grad():
                _, C = prob.raw_all(X)
            ms = (time.perf_counter() - t0) * 1e3
            k = C.shape[-1]
        except Exception as e:  # noqa: BLE001
            print(f"| {p} | – | – | error: {type(e).__name__}: {str(e)[:70]} |")
            continue
        cands = ([("held_back", lam) for lam in (1.0, 2.0, 4.0)] if prob.m_total >= 3 else []) + [("bump", lam) for lam in (1.0, 2.0, 4.0)]
        for akind, lam in cands:
            kw = dict(problem=p, a=akind, lam=lam, constrained=True, pen_margin=a.pen_margin)
            if akind == "bump":
                kw.update(a_coords=tuple(range(min(4, prob.d))), held_back=None)
            cfg = TaskConfig(**kw)
            try:
                t = Task(cfg)
            except ValueError as e:
                print(f"| {p} | {akind} | {lam:g} | {prob.d} | – | {k} | < 0.1 % | – | – | – | – | – | – | – | – | – | – | – | {ms:.1f} | R1 ({str(e)[:60]}) | no |")
                rows.append({"problem": p, "a": akind, "lam": lam, "keep": False, "fails": ["R1"]})
                break
            o, r, s = get_optimum(t), get_refs(t), t.s
            fails = []
            gain = r["constraint_gain"] / s
            if gain < 3 or o["box_optimum_feasible"]:
                fails.append("R2")
            if r["bope_floor"] / s < 3:
                fails.append("R3")
            bfc = r["best_feasible_corner_regret"]
            if bfc is not None and bfc / s < 3:
                fails.append("R4")
            if not (2 <= r["sd_latent"] <= 30):
                fails.append("R5")
            if o["n_agree"] < 3 or o["polish_gain"] / s >= 0.05:
                fails.append("R6")
            keep = not fails
            row = {"problem": p, "a": akind, "lam": lam, "d": t.D, "m": t.m, "k": k, "feasible_fraction": t.stats["feasible_fraction"], "s": s,
                   "sd_feas": r["sd_latent"], "sd_Uc": r["sd_latent_Uc"], "gain_s": gain, "box_infeasible": not o["box_optimum_feasible"], "active": o["active"],
                   "floor_s": r["bope_floor"] / s, "feas_corner_s": None if bfc is None else bfc / s, "rand60_s": None if r["random_feasible_60"] is None else r["random_feasible_60"] / s,
                   "delta_s": r["pen_delta"] / s, "n_agree": o["n_agree"], "n_starts": o["n_starts"], "polish_gain_s": o["polish_gain"] / s, "ms_per_1000": ms,
                   "fails": fails, "keep": keep, "key": cfg.key(), "short": cfg.short(), "x_opt": o["x_opt_native"], "u_opt": o["u_opt"]}
            rows.append(row)
            f = lambda v, n=1: "–" if v is None else f"{v:.{n}f}"  # noqa: E731
            print(f"| {p} | {akind} | {lam:g} | {t.D} | {t.m} | {k} | {100 * row['feasible_fraction']:.2f} % | {s:.4g} | {r['sd_latent']:.1f} | {r['sd_latent_Uc']:.1f} | {gain:.1f} | "
                  f"{'yes' if row['box_infeasible'] else 'no'} | {o['active']} | {f(row['floor_s'])} | {f(row['feas_corner_s']) if bfc is not None else 'none feasible'} | {f(row['rand60_s'])} | {row['delta_s']:.1f} | "
                  f"{o['n_agree']}/{o['n_starts']} (+{row['polish_gain_s']:.3f}) | {ms:.1f} | {', '.join(fails) or '–'} | {'**yes**' if keep else 'no'} |", flush=True)
            if keep:
                chosen[p] = row
                break
    if a.json:
        json.dump({"rows": rows, "chosen": chosen}, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
