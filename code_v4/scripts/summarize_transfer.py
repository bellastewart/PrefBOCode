#!/usr/bin/env python
"""v4 summary of sequence runs (notes/17): one block per sequence; never pools sequences, budgets or code versions.

    python scripts/summarize_transfer.py results_v4/pilot > results_v4/summary_transfer.md
"""
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

ORDER = ["ours_v2_beta1_tr", "ours_v2_beta1_tr_mult", "ours_v2_beta1_tr_invest", "ours_v2_beta1_tr_invest_oo", "sim_design_composite_v2_beta1_tr", "pbo_v2_beta1_tr",
         "bope_tr", "ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "bope"]
OURS = ["ours_v2_beta1_tr", "ours_v2_beta1_tr_mult", "ours_v2_beta1_tr_invest", "ours_v2_beta1_tr_invest_oo"]
TARGET = 2.0  # noise scales


def load(d):
    out = defaultdict(dict)
    for f in sorted(glob.glob(os.path.join(d, "seq-*.json"))):
        L = json.load(open(f))
        out[(L["sequence"], L["budget"])][(L["method_name"], L["seed"])] = L
    return out


def stats(L):
    s = L["noise_scale_s"]
    K = L["K"]
    R = [np.array([c["regret"] for c in p["checkpoints"]]) / s for p in L["problems"]]
    n = [np.array([c["n_human"] for c in p["checkpoints"]]) for p in L["problems"]]
    A = [float(r.mean()) for r in R]
    F = [float(r[-1]) for r in R]
    T = [float(next((nn for nn, rr in zip(n[k], R[k]) if rr <= TARGET), L["budget"] + 5)) for k in range(K)]
    d = {"A": A, "F": F, "T": T, "A_ge2": float(np.mean(A[1:])), "F_ge2": float(np.mean(F[1:])), "A_1": A[0], "A_sum": float(np.sum(A)),
         "T_ge2": float(np.mean(T[1:])), "N": [(p["counts"]["N_S"], p["counts"]["N_O"], p["counts"]["N_D"]) for p in L["problems"]],
         "fail": sum(p.get("fit_failures", 0) for p in L["problems"])}
    for k in range(K):
        d[f"A_{k + 1}"], d[f"F_{k + 1}"] = A[k], F[k]
    cg = []
    for p in L["problems"]:
        c0 = p["checkpoints"][0].get("diag", {})
        cg.append(c0.get("corr_gh", float("nan")))
    d["corr_gh5"] = cg
    d["cov"] = [((p.get("carried_coverage_diag") or {}).get("dist_opt_to_nearest")) for p in L["problems"]]
    for cD in (1, 2, 4):  # cost-weighted: regret at the last recommendation made within effort E = N_O + c_D N_D <= 20 c_D
        v = []
        for k, p in enumerate(L["problems"]):
            ok = [c["regret"] / s for c in p["checkpoints"] if c["N_O"] + cD * c["N_D"] <= 20 * cD]
            v.append(ok[-1] if ok else float("nan"))
        d[f"E20_c{cD}"] = float(np.mean(v[1:]))
        d[f"Etot_c{cD}"] = float(sum(p["counts"]["N_O"] + cD * p["counts"]["N_D"] for p in L["problems"]))
    return d


def ms(v):
    v = np.asarray(v, float)
    return f"{v.mean():.2f} ± {v.std(ddof=1) / np.sqrt(len(v)):.2f}" if len(v) > 1 else f"{v.mean():.2f}"


def paired(S, a, b, key):
    seeds = sorted(set(S[a]) & set(S[b]))
    if len(seeds) < 2:
        return "–", 0.0, 0
    d = np.array([S[a][s][key] - S[b][s][key] for s in seeds])
    se = d.std(ddof=1) / np.sqrt(len(d))
    z = d.mean() / se if se > 0 else 0.0
    return f"{d.mean():+.2f} ± {se:.2f} ({z:+.1f} SE) [{int((d < 0).sum())}/{len(d)}]", z, len(d)


def main(d):
    data = load(d)
    for (seq, budget), runs in sorted(data.items()):
        vers = sorted({L["code_version"] for L in runs.values()})
        S = defaultdict(dict)
        for (m, seed), L in runs.items():
            S[m][seed] = stats(L)
        K = next(iter(runs.values()))["K"]
        meths = [m for m in ORDER if m in S] + sorted(m for m in S if m not in ORDER)
        s = next(iter(runs.values()))["noise_scale_s"]
        print(f"\n## Sequence `{seq}`, {budget} comparisons per problem, K = {K} (regret in noise scales, s = {s:.4g}; code {', '.join(vers)})\n")
        if len(vers) > 1:
            print("**WARNING: logs from different code versions.**\n")
        print("A_k = mean regret/s over the checkpoints of problem k (area under the curve); F_k = regret/s after the last comparison; T = comparisons to regret <= 2 s (budget + 5 if never).\n")
        print("| method | seeds | N_S/N_O/N_D per problem | " + " | ".join(f"A_{k + 1}" for k in range(K)) + " | **A_{≥2}** | sum A | " + " | ".join(f"F_{k + 1}" for k in range(K)) + " | F_{≥2} | T (k=1..K) | corr(ĝĥ, g∘h) at n=5, k=1..K | fit failures |")
        print("| --- | --- | --- | " + " | ".join("---" for _ in range(2 * K + 6)) + " |")
        for m in meths:
            seeds = sorted(S[m])
            V = [S[m][x] for x in seeds]
            N = np.array([v["N"] for v in V], float).mean(0)
            ntxt = "; ".join(f"{a:.0f}/{b:.1f}/{c:.1f}" for a, b, c in N)
            row = [m, f"{len(seeds)} ({','.join(map(str, seeds))})", ntxt] + [ms([v["A"][k] for v in V]) for k in range(K)] + ["**" + ms([v["A_ge2"] for v in V]) + "**", ms([v["A_sum"] for v in V])]
            row += [ms([v["F"][k] for v in V]) for k in range(K)] + [ms([v["F_ge2"] for v in V])]
            row += [" / ".join(f"{np.mean([v['T'][k] for v in V]):.0f}" for k in range(K))]
            row += [" / ".join(f"{np.nanmean([v['corr_gh5'][k] for v in V]):.2f}" if not all(np.isnan(v['corr_gh5'][k]) for v in V) else "–" for k in range(K))]
            row += [str(sum(v["fail"] for v in V))]
            print("| " + " | ".join(row) + " |")
        print("\nPaired differences (first − second; negative = first better), mean ± SE (SE units) [seeds first better / seeds]\n")
        print("| comparison | A_{≥2} (primary) | F_{≥2} | A_1 | sum A (whole sequence) | " + " | ".join(f"A_{k + 1}" for k in range(1, K)) + " |")
        print("| --- | --- | --- | --- | --- | " + " | ".join("---" for _ in range(1, K)) + " |")
        pairs = [(o, b) for o in OURS for b in ("pbo_v2_beta1", "sim_design_composite_v2_beta1_tr", "pbo_v2_beta1_tr", "ours_v2_beta1", "bope_tr")]
        pairs += [("sim_design_composite_v2_beta1_tr", "sim_design_composite_v2_beta1"), ("sim_design_composite_v2_beta1_tr", "pbo_v2_beta1"),
                  ("pbo_v2_beta1_tr", "pbo_v2_beta1"), ("ours_v2_beta1_tr_invest", "ours_v2_beta1_tr"), ("ours_v2_beta1_tr_mult", "ours_v2_beta1_tr")]
        for a, b in pairs:
            if a in S and b in S:
                print(f"| {a} − {b} | " + " | ".join(paired(S, a, b, k)[0] for k in ["A_ge2", "F_ge2", "A_1", "A_sum"] + [f"A_{k + 1}" for k in range(1, K)]) + " |")
        print("\nDecision rule (notes/17 §0d), per transfer version of ours:\n")
        for o in OURS:
            if not all(x in S for x in (o, "pbo_v2_beta1", "sim_design_composite_v2_beta1_tr")):
                continue
            _, z1, n1 = paired(S, o, "pbo_v2_beta1", "A_ge2")
            _, z2, n2 = paired(S, o, "sim_design_composite_v2_beta1_tr", "A_ge2")
            seeds = sorted(set(S[o]) & set(S["pbo_v2_beta1"]) & set(S["sim_design_composite_v2_beta1_tr"]))
            tot = {x: np.mean([S[x][q]["A_sum"] for q in seeds]) for x in (o, "pbo_v2_beta1", "sim_design_composite_v2_beta1_tr")}
            if n2 < 2:
                print(f"- `{o}`: fewer than 2 paired seeds, no verdict")
                continue
            sup = z1 <= -2 and z2 <= -2 and tot[o] <= min(tot["pbo_v2_beta1"], tot["sim_design_composite_v2_beta1_tr"])
            verdict = "SUPPORTED" if sup else ("refuted for outcome comparisons (sim+design with transfer within 2 SE or better)" if z2 > -2 else "not supported")
            print(f"- `{o}`: vs PBO scratch {z1:+.1f} SE, vs sim+design transfer {z2:+.1f} SE ({n2} seeds); whole-sequence sum A {tot[o]:.1f} vs {tot['pbo_v2_beta1']:.1f} / {tot['sim_design_composite_v2_beta1_tr']:.1f} → **{verdict}**")
        print("\nCost-weighted (effort E = N_O + c_D·N_D, from the same runs): mean over k ≥ 2 of regret/s at the last recommendation within E = 20·c_D; total effort over the sequence.\n")
        print("| method | " + " | ".join(f"c_D={c}: regret at E=20c_D | total effort" for c in (1, 2, 4)) + " |")
        print("| --- | " + " | ".join("--- | ---" for _ in range(3)) + " |")
        for m in meths:
            V = list(S[m].values())
            print(f"| {m} | " + " | ".join(ms([v[f"E20_c{c}"] for v in V]) + " | " + f"{np.mean([v[f'Etot_c{c}'] for v in V]):.0f}" for c in (1, 2, 4)) + " |")
        print("\n| cost-weighted paired difference at E = 20·c_D, k ≥ 2 | c_D=1 | c_D=2 | c_D=4 |\n| --- | --- | --- | --- |")
        for o in OURS:
            if o in S and "sim_design_composite_v2_beta1_tr" in S:
                print(f"| {o} − sim_design_composite_v2_beta1_tr | " + " | ".join(paired(S, o, "sim_design_composite_v2_beta1_tr", f"E20_c{c}")[0] for c in (1, 2, 4)) + " |")
        print("\nDiagnostic (ground truth, not available to methods): distance in outcome space from h_k(x*_k) to the nearest carried outcome-space point (outcome-duel profiles and earlier design duels' predicted outcome vectors), mean over seeds, k = 2..K: "
              + "; ".join(f"`{m}` " + " / ".join(f"{np.mean([v['cov'][k] for v in S[m].values()]):.3f}" for k in range(1, K)) for m in meths if all(v["cov"][1] is not None for v in S[m].values())) + ".")


if __name__ == "__main__":
    main(sys.argv[1])
