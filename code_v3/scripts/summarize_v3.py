#!/usr/bin/env python
"""v3 summary for constrained tasks: one table per task (never pooled), reading logs only.

    python scripts/summarize_v3.py ../results_v3/eval [more dirs] [--at 60] [--json out.json]

Per task and method: seeds; final regret under the penalised utility U_c in units of the noise scale s (mean ± SE,
median); regret at 20 / 40 comparisons; infeasible-recommendation rate (final; all checkpoints); feasible-regret (mean
over the seeds whose final recommendation is feasible); share of design duels / of all human comparisons with at least
one infeasible design; simulations (total; feasibility search / incumbent simulations; share of simulations feasible);
action split; wall time; fits not converged. Then paired differences on equal seeds, and the reference levels.
Missing seeds and failure records are printed per cell.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

ORDER = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "ours_v2_beta1_noverify", "ours_v2_beta1_nocon", "bope", "pbo_v2_beta1", "pbo_eubo",
         "pbo_v2_beta1_feasoracle", "oracle"]
PAIRS = [("ours_v2_beta1", "pbo_v2_beta1"), ("ours_v2_beta1", "pbo_eubo"), ("ours_v2_beta1", "bope"), ("ours_v2_beta1", "sim_design_composite_v2_beta1"),
         ("ours_v2_beta1", "pbo_v2_beta1_feasoracle"), ("pbo_v2_beta1_feasoracle", "pbo_v2_beta1"), ("sim_design_composite_v2_beta1", "pbo_v2_beta1"),
         ("ours_v2_beta1", "ours_v2_beta1_noverify"), ("ours_v2_beta1", "ours_v2_beta1_nocon"), ("bope", "pbo_v2_beta1")]


def ms(v, n=2):
    v = np.asarray(v, float)
    if len(v) == 0:
        return "–"
    se = v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float("nan")
    return f"{v.mean():.{n}f} ± {se:.{n}f}"


def at(L, n):
    c = [cp for cp in L["checkpoints"] if cp["n_human"] <= n]
    return c[-1] if c else L["checkpoints"][0]


def load(dirs):
    tasks = defaultdict(lambda: defaultdict(dict))  # (task_key, budget) -> method -> seed -> log
    failed = defaultdict(list)
    for d in dirs:
        for f in sorted(glob.glob(os.path.join(d, "*.json"))):
            L = json.load(open(f))
            if not L["task"].get("constrained"):
                continue
            tasks[(L["task_key"], L["budget"])][L["cli"]["method"]][L["seed"]] = L
        for f in sorted(glob.glob(os.path.join(d, "*.failed"))):
            F = json.load(open(f))
            failed[(F["task_key"], F["budget"])].append((F["method"], F["seed"], F["error"][:80]))
    return tasks, failed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--at", type=int, default=None, help="score the last recommendation made within this many comparisons (default: final)")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    tasks, failed = load(a.dirs)
    out = {}
    for (key, budget), meth in sorted(tasks.items(), key=lambda kv: -next(iter(next(iter(kv[1].values())).values()))["constraints"]["feasible_fraction"]):
        L0 = next(iter(next(iter(meth.values())).values()))
        t, s, r, c0 = L0["task"], L0["noise_scale_s"], L0["refs"], L0["constraints"]
        assert all(L["task_key"] == key for m in meth.values() for L in m.values())
        n_at = a.at or budget
        a_tag = "held-back objective" if t["a"] == "held_back" else f"bump{list(t['a_coords'])}"
        title = f"{t['problem']}, a = {a_tag}, λ = {t['lam']:g}, human = {t['human']}, budget {budget}, scored at {n_at}"
        print(f"\n### {title}\n")
        fr = lambda v: "none" if v is None else f"{v / s:.1f}"  # noqa: E731
        print(f"feasible fraction {100 * c0['feasible_fraction']:.2f} %; s = {s:.4g}; Δ = {c0['pen_delta'] / s:.1f} s; references in s: BOPE floor {fr(r['bope_floor'])}, "
              f"best feasible corner {fr(r['best_feasible_corner_regret'])}, best of 60 random feasible {fr(r['random_feasible_60'])}, best of 120 random (U_c) {fr(r['random_120'])}; "
              f"code {sorted({L.get('code_version') for m in meth.values() for L in m.values()})}\n")
        print("| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |")
        print("|" + " --- |" * 16)
        res = {}
        allseeds = sorted({sd for m in meth.values() for sd in m})
        for m in [x for x in ORDER if x in meth] + sorted(set(meth) - set(ORDER)):
            logs = meth[m]
            seeds = sorted(logs)
            cps = [at(logs[sd], n_at) for sd in seeds]
            reg = np.array([cp["regret"] / s for cp in cps])
            infe = np.array([not cp["feasible"] for cp in cps], float)
            inf_all = np.mean([np.mean([not cp["feasible"] for cp in logs[sd]["checkpoints"]]) for sd in seeds])
            rf = [cp["regret_feas"] / s for cp in cps if cp["feasible"]]
            cc = [logs[sd]["constraints"] for sd in seeds]
            dd = [c["share_infeasible_design_duels"] for c in cc if c["share_infeasible_design_duels"] is not None]
            allc = [c["share_infeasible_comparisons"] for c in cc if c["n_comparisons_with_designs"]]
            fs = [logs[sd].get("feas_sims", {}) for sd in seeds]
            ns = np.mean([c["n_sims"] for c in cc])
            sf = np.mean([c["n_sims_feasible"] / c["n_sims"] for c in cc if c["n_sims"]]) if ns else None
            miss = [sd for sd in allseeds if sd not in logs]
            res[m] = {"seeds": seeds, "regret_s": reg.tolist(), "infeasible_final": infe.tolist(), "infeasible_all": float(inf_all), "feasible_regret_s": rf,
                      "share_infeasible_design_duels": dd, "share_infeasible_comparisons": allc, "n_sims": float(ns)}
            print(f"| {m} | {len(seeds)} ({','.join(map(str, seeds))}){' missing ' + str(miss) if miss else ''} | {ms(reg)} | {np.median(reg):.2f} | "
                  f"{ms([at(logs[sd], 20)['regret'] / s for sd in seeds])} | {ms([at(logs[sd], 40)['regret'] / s for sd in seeds])} | {int(infe.sum())}/{len(seeds)} | {inf_all:.2f} | "
                  f"{ms(rf) if rf else '–'} ({len(rf)}) | {ms(dd) if dd else '–'} | {ms(allc) if allc else '–'} | "
                  f"{ns:.0f} ({np.mean([f.get('feas_search', 0) for f in fs]):.0f} / {np.mean([f.get('feas_verify', 0) for f in fs]):.0f}) | {'–' if sf is None else f'{sf:.2f}'} | "
                  f"{np.mean([logs[sd]['counts']['N_O'] for sd in seeds]):.1f} / {np.mean([logs[sd]['counts']['N_D'] for sd in seeds]):.1f} | "
                  f"{np.mean([logs[sd]['timing']['total'] for sd in seeds]):.0f} | {sum(logs[sd].get('fit_failures', 0) for sd in seeds)} |")
        print("\n| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |")
        print("| --- | --- | --- | --- | --- |")
        pairs = {}
        for m1, m2 in PAIRS:
            if m1 in meth and m2 in meth:
                common = sorted(set(meth[m1]) & set(meth[m2]))
                if not common:
                    continue
                d = np.array([(at(meth[m1][sd], n_at)["regret"] - at(meth[m2][sd], n_at)["regret"]) / s for sd in common])
                se = d.std(ddof=1) / np.sqrt(len(d)) if len(d) > 1 else float("nan")
                z = d.mean() / se if se and se > 0 else float("nan")
                pairs[f"{m1} - {m2}"] = {"mean": float(d.mean()), "se": float(se), "seeds": common, "n_better": int((d < 0).sum())}
                print(f"| {m1} − {m2} | {d.mean():.2f} ± {se:.2f} | {z:.1f} | {int((d < 0).sum())}/{len(d)} | {','.join(map(str, common))} |")
        for m, sd, err in failed.get((key, budget), []):
            print(f"\nFAILED: {m} seed {sd}: {err}")
        out[title] = {"task": t, "s": s, "refs": r, "feasible_fraction": c0["feasible_fraction"], "methods": res, "pairs": pairs}
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
