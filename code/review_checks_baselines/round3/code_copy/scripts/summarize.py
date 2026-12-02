#!/usr/bin/env python
"""Summarise a directory of run logs as Markdown tables (reads logs only).

    python scripts/summarize.py ../results/pilot_re37
"""
from __future__ import annotations

import glob
import json
import sys
from collections import defaultdict

import numpy as np

ORDER = ["ours_v2_beta1", "ours_v2", "ours_v2_maxsd", "ours_v2_opt", "ours_v2_eubo", "ours_v2_twophase", "ours_v2_interleaved", "ours_v2_offset", "ours_v2_hyp",
         "ours_v2_hrel", "ours_v2_beta05", "sim_design_composite_v2_beta1", "sim_design_composite_v2", "sim_design_composite_v2_beta05", "sim_design_composite_v2_opt",
         "pbo_v2_beta1", "pbo_v2", "pbo_v2_beta05", "pbo_v2_opt", "pbo_v2_eubo", "ours_joint", "ours_joint_interleaved", "ours_two_phase", "ours_two_phase_fixedhp", "sim_design_composite", "bope", "pbo_eubo", "separate_sum", "oracle"]


def ms(v):
    v = np.asarray(v, float)
    se = v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float("nan")
    return f"{v.mean():.4f} ± {se:.4f}"


def main(d):
    """One report per task group = (task key without lambda, budget): runs of different problems / g / padding / lift /
    noise rule / budget in one directory are never merged (review notes/12, item 2)."""
    groups = defaultdict(lambda: defaultdict(dict))
    for f in sorted(glob.glob(f"{d}/*.json")):
        L = json.load(open(f))
        t = dict(L["task"])
        lam = t.pop("lam")
        gk = (json.dumps(t, sort_keys=True), L["budget"])
        m = L["cli"]["method"] if "cli" in L else L["method"]["name"]
        if L["seed"] in groups[gk][(lam, m)]:
            raise RuntimeError(f"duplicate run for {gk} {lam} {m} seed {L['seed']}")
        groups[gk][(lam, m)][L["seed"]] = L
    failed = sorted(glob.glob(f"{d}/*.failed"))
    if failed:
        print(f"**{len(failed)} failure records (*.failed) in {d}:** " + ", ".join(f.split('/')[-1] for f in failed) + "\n")
    for (tk, budget), runs in groups.items():
        t = json.loads(tk)
        print(f"## task: {t['problem']}, g = {t['g']}, a = {t['a']}, pad_d = {t.get('pad_d')}, lift_d = {t.get('lift_d')}, target_err = {t.get('target_err', 0.2)}, budget = {budget}\n")
        all_seeds = sorted({s for R in runs.values() for s in R})
        miss = {f"{m} (λ={lam:g})": sorted(set(all_seeds) - set(R)) for (lam, m), R in runs.items() if set(all_seeds) - set(R)}
        if miss:
            print(f"**missing seeds (of {all_seeds}):** {miss}\n")
        _report(d, runs, budget)


def _report(d, runs, budget):
    lams = sorted({k[0] for k in runs})
    any_log = next(iter(next(iter(runs.values())).values()))
    print(f"logs: {d}; {sum(len(v) for v in runs.values())} runs; noise scale s = {any_log['noise_scale_s']:.5f}; std(g∘h) = {any_log['std_g']:.4f}\n")
    for lam in lams:
        l0 = next(iter(next(R for (la, _), R in runs.items() if la == lam).values()))
        refs = l0.get("refs", {})
        ref_txt = f"; best cube corner: regret {refs['best_corner_regret']:.4f}; BOPE floor (argmax g∘h): {refs['bope_floor']:.4f}" if refs else ""
        n1, n2 = budget // 3, 2 * budget // 3
        print(f"### λ = {lam:g}  (u_opt = {l0['u_opt']:.5f}{ref_txt})\n")
        print(f"| Method | seeds | N_S / N_O / N_D | regret @{n1} | regret @{n2} | final regret @{budget} (mean ± SE) | median | final regret / s | min over seeds |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for m in ORDER + sorted({k[1] for k in runs} - set(ORDER)):
            if (lam, m) not in runs:
                continue
            R = runs[(lam, m)]
            seeds = sorted(R)
            at = lambda n: [min(R[s]["checkpoints"], key=lambda c: abs(c["n_human"] - n))["regret"] for s in seeds]  # noqa: E731
            fin = [R[s]["final"]["regret"] for s in seeds]
            c = R[seeds[0]]["counts"]
            print(f"| {m} | {len(seeds)} ({seeds[0]}–{seeds[-1]}) | {c['N_S']} / {c['N_O']} / {c['N_D']} | {ms(at(n1))} | {ms(at(n2))} | {ms(fin)} | {np.median(fin):.4f} | {np.mean(fin) / any_log['noise_scale_s']:.1f} | {min(fin):.4f} |")
        print()
    print("### Paired differences in final regret (same seeds; negative = first method better)\n")
    print("| λ | comparison | mean diff ± SE | seeds where first is better |")
    print("| --- | --- | --- | --- |")
    pairs = [("ours_joint", "bope"), ("ours_joint", "pbo_eubo"), ("ours_joint", "sim_design_composite"), ("ours_joint_interleaved", "sim_design_composite"),
             ("ours_two_phase", "bope"), ("ours_two_phase", "pbo_eubo"), ("ours_two_phase", "ours_joint"), ("ours_two_phase", "separate_sum"),
             ("ours_two_phase_fixedhp", "ours_two_phase"), ("sim_design_composite", "pbo_eubo"), ("sim_design_composite", "bope"),
             ("ours_v2_beta1", "pbo_eubo"), ("ours_v2_beta1", "pbo_v2_beta1"), ("ours_v2_beta1", "bope"), ("ours_v2_beta1", "sim_design_composite_v2_beta1"), ("ours_v2_beta1", "ours_v2")]
    for lam in lams:
        for a, b in pairs:
            if (lam, a) in runs and (lam, b) in runs:
                seeds = sorted(set(runs[(lam, a)]) & set(runs[(lam, b)]))
                dlt = np.array([runs[(lam, a)][s]["final"]["regret"] - runs[(lam, b)][s]["final"]["regret"] for s in seeds])
                print(f"| {lam:g} | {a} − {b} | {ms(dlt)} | {(dlt < -1e-6).sum()}/{len(seeds)} |")
    print("\n### Wall time per run, seconds (mean over seeds and λ; 1 torch thread, 4 runs in parallel)\n")
    print("| Method | runs | total | model fitting | acquisition optimisation | recommendation | other | fits not converged in 50 iters / run | fit exceptions |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for m in ORDER + sorted({k[1] for k in runs} - set(ORDER)):
        Ls = [L for (lam, mm), R in runs.items() if mm == m for L in R.values()]
        if not Ls:
            continue
        t = lambda k: np.mean([L["timing"].get(k, 0.0) for L in Ls])  # noqa: E731
        nc = np.mean([sum(v for k, v in L.get("fit_status", {}).items() if k.startswith("not_converged")) for L in Ls])
        print(f"| {m} | {len(Ls)} | {t('total'):.0f} (max {max(L['timing']['total'] for L in Ls):.0f}) | {t('fit'):.0f} | {t('acq'):.0f} | {t('rec'):.1f} | {t('other') + t('diag'):.1f} | {nc:.1f} | {sum(L['fit_failures'] for L in Ls)} |")
    print("\n### Model-quality diagnostics (ground truth, 512 Sobol test designs, latent scale = utility / s, centred RMSE)\n")
    for lam in lams:
        print(f"λ = {lam:g}\n")
        print("| Method | n_human | RMSE Û | RMSE of own ĝ(ĥ) alone as Û (\"a = 0\") | sd of U/s | RMSE â | RMSE of a = 0 | corr(â, a) | corr(ĝĥ, g∘h) | slope ĝĥ | corr(Û, U) |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for m in ORDER + sorted({k[1] for k in runs} - set(ORDER)):
            if (lam, m) not in runs or m == "oracle":
                continue
            R = runs[(lam, m)]
            for n in (budget // 3, 2 * budget // 3, budget):
                D = [min(L["checkpoints"], key=lambda c: abs(c["n_human"] - n)).get("diag", {}) for L in R.values()]
                g = lambda k: (f"{np.nanmean([x[k] for x in D if k in x]):.2f}" if any(k in x for x in D) else "–")  # noqa: E731
                print(f"| {m} | {n} | {g('rmse_U')} | {g('rmse_U_a0')} | {g('sd_U')} | {g('rmse_a')} | {g('rmse_a_a0')} | {g('corr_a')} | {g('corr_gh')} | {g('slope_gh')} | {g('corr_U')} |")
        print()
    print("### How informative were the model-chosen comparisons? (true utility gap of each asked pair, recomputed from the logged queries)\n")
    print("| λ | Method | type | pairs | median true gap / s | share with gap > 3 s (answer ≥ 95 % predetermined) | mean distance between the two designs |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    import os
    import sys as _sys

    _sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import torch

    from pmpbo.task import Task, TaskConfig

    for lam in lams:
        for m in ORDER + sorted({k[1] for k in runs} - set(ORDER)):
            if (lam, m) not in runs or m == "oracle":
                continue
            L0 = next(iter(runs[(lam, m)].values()))
            task = Task(TaskConfig(**L0["task"]))
            for typ in "OD":
                qs = [q for L in runs[(lam, m)].values() for q in L["queries"] if q["type"] == typ and not q["how"].startswith("random") and q.get("x1") is not None]
                if not qs:
                    continue
                with torch.no_grad():
                    if typ == "O":
                        gap = (task.g(torch.tensor([q["y1"] for q in qs])) - task.g(torch.tensor([q["y2"] for q in qs]))).abs() / task.s
                    else:
                        gap = (task.U(torch.tensor([q["x1"] for q in qs])) - task.U(torch.tensor([q["x2"] for q in qs]))).abs() / task.s
                dist = np.mean([np.linalg.norm(np.array(q["x1"]) - np.array(q["x2"])) for q in qs])
                print(f"| {lam:g} | {m} | {typ} | {len(qs)} | {gap.median().item():.1f} | {(gap > 3).double().mean().item():.2f} | {dist:.2f} |")


if __name__ == "__main__":
    main(sys.argv[1])
