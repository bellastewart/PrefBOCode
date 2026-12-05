"""Hidim pilot analysis (PREREG §5). Reads the run JSONs directly.
usage: python analyze_hidim.py OUT.md TASK [TASK ...]     (TASK = problem name, results under v14_hidim/<TASK>/)"""
import glob, json, os, sys
import numpy as np
from scipy.stats import wilcoxon

R = "/pscratch/sd/i/istewart/prefbo_runs/v14_hidim"
ARMS = ["ours_v3_knownS", "bope_then_refine_knownS", "pbo_v3_knownS", "ours_v3", "bope_then_refine", "pbo_v3"]
LAB = {"ours_v3_knownS": "Joint+S", "bope_then_refine_knownS": "Staged+S", "pbo_v3_knownS": "PBO+S",
       "ours_v3": "Joint", "bope_then_refine": "Staged", "pbo_v3": "PBO"}
COMP = [("pbo_v3_knownS", "ours_v3_knownS"), ("pbo_v3_knownS", "bope_then_refine_knownS"),
        ("pbo_v3", "ours_v3"), ("pbo_v3", "bope_then_refine"),
        ("bope_then_refine_knownS", "ours_v3_knownS"), ("ours_v3_knownS", "bope_then_refine_knownS"),
        ("bope_then_refine", "ours_v3"), ("ours_v3", "bope_then_refine")]  # (other, mochi): delta = other - mochi, one-sided > 0
SEEDS = range(10)


def load(task):
    out = {}
    for f in glob.glob(f"{R}/{task}/*__b100__s*.json"):
        d = json.load(open(f))
        if d["counts"]["N_O"] + d["counts"]["N_D"] != 100:
            continue
        s = d["noise_scale_s"]
        out[(d["method"]["name"], d["seed"])] = dict(r=d["final"]["regret"] / s, gh=d["final"]["regret_gh"] / s,
                                                      a=d["final"]["regret_a"] / s, cv=d["code_version"], counts=d["counts"])
    return out


def wtest(x):
    x = np.asarray(x)
    if len(x) < 2 or np.all(x == 0):
        return float("nan")
    return float(wilcoxon(x, alternative="greater", method="exact", zero_method="wilcox").pvalue)


def ms(x):
    x = np.asarray(x, dtype=float)
    return f"{x.mean():.2f} ± {x.std(ddof=1) / np.sqrt(len(x)):.2f}" if len(x) > 1 else "–"


def comps(data, tasks, lines, title):
    lines.append(f"\n### {title}\n\n| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |\n| --- | --- | --- | --- | --- | --- | --- |")
    for o, m in COMP:
        P = []
        for s in SEEDS:
            v = [data[t][(o, s)]["r"] - data[t][(m, s)]["r"] for t in tasks if (o, s) in data[t] and (m, s) in data[t]]
            if len(v) == len(tasks):
                P.append(np.mean(v))
        if len(P) < 2:
            continue
        P = np.array(P)
        top2 = np.sort(P)[::-1][:2].sum() / P.sum() if P.sum() > 0 else float("nan")
        lines.append(f"| {LAB[o]} − {LAB[m]} | {len(P)} | {ms(P)} | {np.median(P):.2f} | {int((P > 0).sum())}/{len(P)} | {wtest(P):.4f} | {top2:.2f} |")


def main():
    outf, tasks = sys.argv[1], sys.argv[2:]
    data = {t: load(t) for t in tasks}
    L = ["# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)\n"]
    for t in tasks:
        d = data[t]
        L.append(f"\n## {t}\n\n| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |\n| --- | --- | --- | --- | --- | --- | --- | --- |")
        for a in ARMS:
            v = [d[(a, s)] for s in SEEDS if (a, s) in d]
            if not v:
                continue
            r = [x["r"] for x in v]
            L.append(f"| {LAB[a]} | {len(v)} | {ms(r)} | {np.median(r):.2f} | {ms([x['gh'] for x in v])} | {ms([x['a'] for x in v])} | "
                     f"{sum(x > 50 for x in r)} | {','.join(sorted({x['cv'] for x in v}))} |")
        comps(data, [t], L, f"{t}: paired by seed")
    if len(tasks) > 1:
        comps(data, tasks, L, "Pooled (per-seed mean over tasks)")
        for drop in tasks:
            rest = [t for t in tasks if t != drop]
            comps(data, rest, L, f"Pooled without {drop}")
    open(outf, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
