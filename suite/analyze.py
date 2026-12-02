#!/usr/bin/env python
"""Suite analysis (notes/18). Reads run logs directly, keys every table on the full task key (+ budget + costs), never
pools tasks, and writes Markdown + CSV.

    python analyze.py DIR [DIR ...] --out OUTDIR [--sweeps frozen_sweeps.json] [--expect-seeds 20] [--grid 10]

Definitions (all regrets divided by the task's noise scale s; checkpoints on the grid n = 10, 20, ..., budget):
  R20/R40/R60/R100  regret at that checkpoint (blank if the budget is shorter)
  Rfinal            regret at the last checkpoint (= R100 for the suite)
  N1, N3            first grid checkpoint with regret <= 1 s / 3 s; CENSORED (">budget") if none
  N1s, N3s          sustained version: first grid checkpoint from which regret stays <= target to the end
  AUC               mean over the grid checkpoints of min(regret / s, 10)
Paired differences A - B are per task on the seeds both methods have; a cell whose two seed sets differ is flagged.
Cross-task summaries use the per-task mean paired difference, averaged within a problem (unit = problem), with an exact
two-sided Wilcoxon signed-rank test and the sign count; the task-level version is printed as sensitivity analysis.
A method run with --n-init-sim is a separate arm, labelled "<method>+NS".
"""
import argparse, csv, glob, itertools, json, math, os, sys
from collections import Counter, defaultdict

OURS, SIMD, PBO, EUBO, BOPE = "ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "pbo_eubo", "bope"
OEX, SEX = "ours_v2_beta1_exacth", "sim_design_composite_v2_beta1_exacth"
PAIRS = [(OURS, BOPE), (OURS, PBO), (OURS, EUBO), (OURS, SIMD), (OEX, OURS), (OEX, PBO), (SEX, SIMD), (SIMD, PBO), (BOPE, PBO),
         (OURS + "+NS", OURS), (OEX, OURS + "+NS"), (OURS + "+NS", PBO), ("pbo_restricted_ts", PBO), ("pbo_restricted_ts", EUBO), ("pbo_restricted_ts", BOPE), ("pbo_restricted_ts", OURS),
         ("pbo_restricted_ts[free rec]", PBO), ("pbo_restricted_ts[free rec]", "pbo_restricted_ts")]
CONFIRM = [("T1 (P1)", OURS, BOPE, "Rfinal"), ("T2 (P2)", OURS, PBO, "AUC")]  # Holm family of the breadth block
RK = (20, 40, 60, 100)
METRICS = ["R20", "R40", "R60", "R100", "Rfinal", "AUC"]
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
        16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086, 21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064, 25: 2.060, 26: 2.056, 27: 2.052, 28: 2.048, 29: 2.045, 30: 2.042}


# ------------------------------------------------------------------ statistics (no scipy needed)
def mean(v):
    return sum(v) / len(v) if v else float("nan")


def se(v):
    n = len(v)
    if n < 2:
        return float("nan")
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (n - 1) / n)


def median(v):
    v = sorted(v)
    n = len(v)
    if n == 0:
        return float("nan")
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2 if math.isfinite(v[n // 2]) else float("inf")


def midranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def wilcoxon_exact(d):
    """Exact two-sided Wilcoxon signed-rank p (zeros dropped, mid-ranks for ties). Returns (n_nonzero, W+, p)."""
    d = [x for x in d if x != 0 and math.isfinite(x)]
    n = len(d)
    if n == 0:
        return 0, float("nan"), float("nan")
    r2 = [int(round(2 * x)) for x in midranks([abs(x) for x in d])]
    obs = sum(r for r, x in zip(r2, d) if x > 0)
    dist = Counter({0: 1})
    for r in r2:
        nd = Counter()
        for s, c in dist.items():
            nd[s] += c
            nd[s + r] += c
        dist = nd
    tot, mu = 2 ** n, sum(r2) / 2
    p = sum(c for s, c in dist.items() if abs(s - mu) >= abs(obs - mu) - 1e-9) / tot
    return n, obs / 2, p


def sign_test(d):
    d = [x for x in d if x != 0 and math.isfinite(x)]
    n, k = len(d), sum(x < 0 for x in d)
    if n == 0:
        return 0, 0, float("nan")
    p = sum(math.comb(n, i) for i in range(n + 1) if abs(i - n / 2) >= abs(k - n / 2) - 1e-9) / 2 ** n
    return n, k, p


def holm(ps):
    """Holm-adjusted p-values (dict name -> p)."""
    items = sorted(((p, k) for k, p in ps.items() if p == p), key=lambda t: t[0])
    out, run, m = {}, 0.0, len(items)
    for i, (p, k) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p))
        out[k] = run
    return out


def spearman(x, y):
    rx, ry = midranks(x), midranks(y)
    mx, my = mean(rx), mean(ry)
    sx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    sy = math.sqrt(sum((b - my) ** 2 for b in ry))
    return sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sx * sy) if sx > 0 and sy > 0 else float("nan")


def slope(x, y):
    mx, my = mean(x), mean(y)
    den = sum((a - mx) ** 2 for a in x)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / den if den > 0 else float("nan")


def f(v, n=2):
    if v is None or (isinstance(v, float) and v != v):
        return "–"
    return f"{v:.{n}f}"


def pm(v, n=2):
    return f"{f(mean(v), n)} ± {f(se(v), n)}" if v else "–"


# ------------------------------------------------------------------ loading
def load(dirs, grid):
    runs, flags, failed = [], [], []
    seen = {}
    for d in dirs:
        failed += glob.glob(os.path.join(d, "*.failed"))
        for path in sorted(glob.glob(os.path.join(d, "*.json"))):
            try:
                L = json.load(open(path))
            except Exception as e:  # noqa: BLE001
                flags.append(f"unreadable log {path}: {type(e).__name__}")
                continue
            if not isinstance(L, dict) or "checkpoints" not in L or "task_key" not in L:
                continue
            # a log may carry a second recommendation rule (pbo_restricted_ts: unrestricted posterior-mean maximiser)
            for rk, suf in (("regret", ""), ("regret_free", "[free rec]")):
                if not all(rk in c for c in L["checkpoints"]):
                    continue
                t, mc, s = L["task"], L["method"], L["noise_scale_s"]
                name = mc["name"] if isinstance(mc, dict) else str(mc)
                nis = mc.get("n_init_sim") if isinstance(mc, dict) else None
                label = name + ("+NS" if nis is not None else "") + suf
                costs = tuple(mc.get(k, None) for k in ("c_S", "c_O", "c_D")) if isinstance(mc, dict) else ()
                cell = (L["task_key"], L["budget"], costs if costs not in ((0.5, 1.0, 1.0), (None, None, None)) else ())
                cps = {c["n_human"]: c[rk] / s for c in L["checkpoints"]}
                g = sorted(n for n in cps if n % grid == 0)
                want = list(range(grid, L["budget"] + 1, grid))
                r = dict(path=path, cell=cell, label=label, method=name, seed=L["seed"], budget=L["budget"], s=s, n_init_sim=nis, task=t, cps=cps,
                         grid_ok=(g == want), neg=sum(v < -1e-9 for v in cps.values()), counts=L.get("counts", {}), code=L.get("code_version"),
                         refs=L.get("refs", {}), wall=L.get("timing", {}).get("total"), threads=L.get("threads"),
                         d=len(L["x_opt"]) if L.get("x_opt") else None,
                         m=(len(L["outcome_ranges"]["lo"]) - (0 if t.get("held_back") is None else 1)) if L.get("outcome_ranges") else None)
                fs = L.get("fit_status") or {}
                r["fit_ok"] = fs.get("ok", 0)
                r["fit_bad"] = {k: v for k, v in fs.items() if k not in ("ok", "count") and v}
                r["fit_limit"] = sum(v for k, v in r["fit_bad"].items() if "ITERATIONS" in k.upper() or "not_converged" in k)
                r["self_duels"] = sum(1 for q in L.get("queries", []) if q.get("type") == "D" and q.get("x1") == q.get("x2"))
                if not r["grid_ok"]:
                    flags.append(f"checkpoint grid incomplete ({g} vs every {grid} to {L['budget']}): {path}")
                    continue
                rg = [cps[n] for n in want]
                for k in RK:
                    r[f"R{k}"] = cps.get(k, float("nan")) if k <= L["budget"] else float("nan")
                r["Rfinal"] = rg[-1]
                r["AUC"] = mean([min(v, 10.0) for v in rg])
                for tau in (1, 3):
                    hit = [n for n, v in zip(want, rg) if v <= tau]
                    r[f"N{tau}"] = hit[0] if hit else float("inf")
                    sus = float("inf")
                    for n, v in zip(reversed(want), reversed(rg)):
                        if v <= tau:
                            sus = n
                        else:
                            break
                    r[f"N{tau}s"] = sus
                k2 = (cell, label, L["seed"])
                if k2 in seen:
                    flags.append(f"duplicate run (same task, method, seed) ignored: {path} (kept {seen[k2]})")
                    continue
                seen[k2] = path
                runs.append(r)
    return runs, flags, failed


def task_label(t, cell):
    a = "held-back" if t["a"] == "held_back" else f"{t['a']}{t['a_coords']}".replace(" ", "") if t["a"] in ("bump", "synthetic") else t["a"]
    dim = f", lifted d={t['lift_d']}" if t.get("lift_d") else f", padded d={t['pad_d']}" if t.get("pad_d") else ""
    extra = (f", target_err={t['target_err']:g}" if t.get("target_err", 0.3) != 0.3 else "") + (f", costs={cell[2]}" if cell[2] else "")
    return f"{t['problem']} {t['g']} a={a} λ={t['lam']:g}{dim}{extra} (budget {cell[1]})"


def nmed(v, budget):
    """median of comparisons-to-target with censoring -> (text, n_censored)."""
    c = sum(1 for x in v if not math.isfinite(x))
    md = median(v)
    return (f">{budget}" if not math.isfinite(md) else f"{md:g}"), c


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sweeps", default=None)
    ap.add_argument("--expect-seeds", type=int, default=None)
    ap.add_argument("--grid", type=int, default=10)
    ap.add_argument("--dev-problems", nargs="*", default=["RE37", "RE33"], help="problems used in development / earlier runs (sensitivity analysis without them)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    runs, flags, failed = load(a.dirs, a.grid)
    md = [f"# Suite analysis of {', '.join(a.dirs)}", "", f"{len(runs)} usable logs, {len(failed)} `.failed` records. Regrets in units of the noise scale s; checkpoint grid every {a.grid} comparisons. "
          "Definitions: see the docstring of `suite/analyze.py` and notes/18."]
    cells = defaultdict(lambda: defaultdict(dict))  # cell -> label -> seed -> run
    for r in runs:
        cells[r["cell"]][r["label"]][r["seed"]] = r
    tinfo = {}
    for c, by in cells.items():
        r0 = next(iter(next(iter(by.values())).values()))
        t = r0["task"]
        tinfo[c] = dict(label=task_label(t, c), problem=t["problem"], g=t["g"], a=t["a"], lam=t["lam"], d=r0["d"], m=r0["m"], budget=c[1], s=r0["s"],
                        cost=(r0["refs"].get("bope_floor", float("nan")) / r0["s"]) if r0["refs"] else float("nan"),
                        corner=(r0["refs"].get("best_corner_regret", float("nan")) / r0["s"]) if r0["refs"] else float("nan"),
                        lift=t.get("lift_d"), a_coords=t.get("a_coords"), key=c[0])
    order = sorted(cells, key=lambda c: (tinfo[c]["problem"], tinfo[c]["g"], tinfo[c]["a"], str(tinfo[c]["a_coords"]), tinfo[c]["lift"] or 0, tinfo[c]["lam"], c[1]))
    codes = Counter(r["code"] for r in runs)
    if len(codes) > 1:
        flags.append(f"MIXED code versions: {dict(codes)}")
    if any(r["neg"] for r in runs):
        flags.append(f"NEGATIVE regret in {sum(1 for r in runs if r['neg'])} runs (cached optimum beaten)")
    if any(r["threads"] not in (1, None) for r in runs):
        flags.append("runs with threads != 1 present")
    for p in failed:
        flags.append(f".failed record: {p}")

    # ---------- per-cell table
    cell_rows = []
    md += ["", "## 1. Per task and method", ""]
    for c in order:
        ti, by = tinfo[c], cells[c]
        B = c[1]
        allseeds = set().union(*[set(v) for v in by.values()])
        exp = a.expect_seeds or max(len(v) for v in by.values())
        md += [f"### {ti['label']}", "", f"d = {ti['d']}, m = {ti['m']}, s = {ti['s']:.4g}, cost of ignoring a = {f(ti['cost'], 1)} s, best corner = {f(ti['corner'], 1)} s", "",
               "| method | seeds | N_S / N_O / N_D | " + " | ".join(f"R{k}" for k in RK if k <= B) + " | AUC | N₁ median (censored) | N₃ median (censored) | N₃ sustained (censored) | limit stops (runs) | self-duels | wall s |",
               "| --- | --- | --- | " + " | ".join("---" for k in RK if k <= B) + " | --- | --- | --- | --- | --- | --- | --- |"]
        for lab in sorted(by):
            rs = [by[lab][s_] for s_ in sorted(by[lab])]
            n = len(rs)
            miss = sorted(allseeds - set(by[lab]))
            note = ""
            if n < exp or miss:
                note = f" ⚠ {n}/{exp}" + (f", missing {miss}" if miss else "")
                flags.append(f"seed set: {ti['label']} / {lab}: {n} of {exp} seeds" + (f", missing {miss}" if miss else ""))
            n1, c1 = nmed([r["N1"] for r in rs], B)
            n3, c3 = nmed([r["N3"] for r in rs], B)
            n3s, c3s = nmed([r["N3s"] for r in rs], B)
            lim, limr = sum(r["fit_limit"] for r in rs), sum(1 for r in rs if r["fit_limit"])
            sd = sum(r["self_duels"] for r in rs)
            cnt = " / ".join(f(mean([r["counts"].get(k, 0) for r in rs]), 1) for k in ("N_S", "N_O", "N_D"))
            cens_flag = lambda cc: " ⚑" if cc * 2 >= n else ""
            md.append(f"| {lab} | {n}{note} | {cnt} | " + " | ".join(pm([r[f'R{k}'] for r in rs]) for k in RK if k <= B) + f" | {pm([r['AUC'] for r in rs])} | {n1} ({c1}/{n}){cens_flag(c1)} | {n3} ({c3}/{n}){cens_flag(c3)} | {n3s} ({c3s}/{n}) | {lim} ({limr}) | {sd} | {f(median([r['wall'] or float('nan') for r in rs]), 0)} |")
            row = dict(task=ti["label"], task_key=ti["key"], problem=ti["problem"], g=ti["g"], a=ti["a"], a_coords=ti["a_coords"], lam=ti["lam"], lift_d=ti["lift"], d=ti["d"], m=ti["m"], budget=B,
                       method=lab, n_seeds=n, seeds=" ".join(map(str, sorted(by[lab]))), missing_seeds=" ".join(map(str, miss)),
                       N1_median=n1, N1_censored=c1, N3_median=n3, N3_censored=c3, N1s_median=nmed([r["N1s"] for r in rs], B)[0], N1s_censored=nmed([r["N1s"] for r in rs], B)[1],
                       N3s_median=n3s, N3s_censored=c3s, limit_stops=lim, runs_with_limit_stops=limr, self_duels=sd,
                       N_S=mean([r["counts"].get("N_S", 0) for r in rs]), N_O=mean([r["counts"].get("N_O", 0) for r in rs]), N_D=mean([r["counts"].get("N_D", 0) for r in rs]),
                       wall_median=median([r["wall"] or float("nan") for r in rs]), cost_s=ti["cost"], corner_s=ti["corner"])
            for k in METRICS:
                v = [r[k] for r in rs if r[k] == r[k]]
                row[k + "_mean"], row[k + "_se"], row[k + "_median"] = mean(v), se(v), median(v)
            cell_rows.append(row)
        md.append("")
    md.append("⚑ = at least half of the seeds censored (median is \">budget\"). ⚠ = seed set smaller than expected or unequal within the task.")

    # ---------- paired differences per task
    pair_rows, dtask = [], defaultdict(dict)  # (A,B,metric) -> cell -> mean diff
    md += ["", "## 2. Paired differences per task (A − B on equal seeds; negative = A better / A needs fewer comparisons)", ""]
    for A, Bm in PAIRS:
        have = [c for c in order if A in cells[c] and Bm in cells[c]]
        if not have:
            continue
        md += [f"### {A} − {Bm}", "", "| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for c in have:
            ra, rb, ti = cells[c][A], cells[c][Bm], tinfo[c]
            common = sorted(set(ra) & set(rb))
            uneq = set(ra) != set(rb)
            if uneq:
                flags.append(f"unequal seed sets, paired on {len(common)} common seeds: {ti['label']} / {A} vs {Bm}")
            row = dict(task=ti["label"], task_key=ti["key"], problem=ti["problem"], m=ti["m"], d=ti["d"], lam=ti["lam"], budget=c[1], A=A, B=Bm, n_common=len(common), unequal_seed_sets=uneq)
            txt = {}
            for k in METRICS:
                dv = [ra[s_][k] - rb[s_][k] for s_ in common if ra[s_][k] == ra[s_][k] and rb[s_][k] == rb[s_][k]]
                row[k + "_diff_mean"], row[k + "_diff_se"], row[k + "_A_better"] = mean(dv), se(dv), sum(x < 0 for x in dv)
                txt[k] = f"{pm(dv)} [{sum(x < 0 for x in dv)}/{len(dv)}]" if dv else "–"
                if dv:
                    dtask[(A, Bm, k)][c] = mean(dv)
            for tau in (1, 3):
                k = f"N{tau}"
                e = sum(ra[s_][k] < rb[s_][k] for s_ in common)
                l = sum(ra[s_][k] > rb[s_][k] for s_ in common)
                ma, ca = nmed([ra[s_][k] for s_ in common], c[1])
                mb, cb = nmed([rb[s_][k] for s_ in common], c[1])
                row.update({f"{k}_A_earlier": e, f"{k}_tie": len(common) - e - l, f"{k}_A_later": l, f"{k}_median_A": ma, f"{k}_median_B": mb, f"{k}_censored_A": ca, f"{k}_censored_B": cb})
                txt[k] = (f"{e} / {len(common) - e - l} / {l}", f"{ma} ({ca} cens.) vs {mb} ({cb} cens.)")
                num = lambda t_: (c[1] + a.grid) if t_.startswith(">") else float(t_)
                dtask[(A, Bm, k + "_median")][c] = num(ma) - num(mb)
            pair_rows.append(row)
            md.append(f"| {ti['label']}{' ⚠ unequal seeds' if uneq else ''} | {ti['m']} | {ti['d']} | {len(common)} | {txt['Rfinal']} | {txt['AUC']} | {txt['R20']} | {txt['R40']} | {txt['R60']} | {txt['N3'][0]} | {txt['N3'][1]} | {txt['N1'][0]} | {txt['N1'][1]} |")
        md.append("")

    # ---------- cross-task summaries (native-d tasks of one budget only; lifted/padded tasks belong to the sweeps)
    md += ["", "## 3. Cross-task summaries (unit = problem; exact two-sided Wilcoxon signed-rank; native-d tasks only)", "",
           "Per-task value = mean paired difference (or difference of median comparisons-to-target, censored medians set to budget + grid step). Problem value = mean over the problem's tasks. "
           "A group of tasks is summarised only if all its tasks have the same budget.", ""]
    cross_rows, pvals = [], {}
    nat = [c for c in order if not tinfo[c]["lift"] and not cells[c][next(iter(cells[c]))][next(iter(cells[c][next(iter(cells[c]))]))]["task"].get("pad_d")]
    md += ["| comparison | metric | tasks | problems | mean over problems | 95 % t-interval | problems A better | Wilcoxon p (problems) | sign-test p | Wilcoxon p over tasks (sensitivity) | without " + "/".join(a.dev_problems) + ": problems A better, Wilcoxon p |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for (A, Bm, k), dv in dtask.items():
        cs = [c for c in nat if c in dv]
        if not cs or len({c[1] for c in cs}) > 1:
            if cs:
                flags.append(f"cross-task summary skipped for {A} − {Bm} / {k}: tasks with different budgets in the input")
            continue
        byp = defaultdict(list)
        for c in cs:
            byp[tinfo[c]["problem"]].append(dv[c])
        Dp = {p: mean(v) for p, v in byp.items()}
        vals = list(Dp.values())
        n, W, p = wilcoxon_exact(vals)
        ns, ks, ps = sign_test(vals)
        nt, Wt, pt = wilcoxon_exact([dv[c] for c in cs])
        held = [v for p_, v in Dp.items() if p_ not in a.dev_problems]
        nh, Wh, ph = wilcoxon_exact(held)
        ci = (mean(vals) - T975.get(len(vals) - 1, 1.96) * se(vals), mean(vals) + T975.get(len(vals) - 1, 1.96) * se(vals)) if len(vals) > 1 else (float("nan"), float("nan"))
        cross_rows.append(dict(A=A, B=Bm, metric=k, n_tasks=len(cs), n_problems=len(vals), mean_over_problems=mean(vals), ci_lo=ci[0], ci_hi=ci[1], problems_A_better=sum(v < 0 for v in vals),
                               wilcoxon_p_problems=p, sign_p_problems=ps, wilcoxon_p_tasks=pt, tasks_A_better=sum(dv[c] < 0 for c in cs), heldout_problems=len(held), heldout_A_better=sum(v < 0 for v in held), heldout_wilcoxon_p=ph,
                               per_problem=json.dumps({p_: round(v, 4) for p_, v in sorted(Dp.items())})))
        pvals[(A, Bm, k)] = p
        if k in ("Rfinal", "AUC", "N3_median", "N1_median"):
            md.append(f"| {A} − {Bm} | {k} | {len(cs)} | {len(vals)} | {f(mean(vals))} | [{f(ci[0])}, {f(ci[1])}] | {sum(v < 0 for v in vals)}/{len(vals)} | {f(p, 4)} | {f(ps, 4)} | {f(pt, 4)} ({sum(dv[c] < 0 for c in cs)}/{len(cs)} tasks) | {sum(v < 0 for v in held)}/{len(held)}, {f(ph, 4)} |")
    md.append("")
    fam = {name: pvals[(A, Bm, k)] for name, A, Bm, k in CONFIRM if (A, Bm, k) in pvals}
    if fam:
        hp = holm(fam)
        md += ["**Confirmatory family of the breadth block (Holm over " + str(len(fam)) + " tests, α = 0.05):** " + "; ".join(f"{k}: raw p = {f(fam[k], 4)}, Holm p = {f(hp[k], 4)} → {'significant' if hp[k] <= 0.05 else 'not significant'}" for k in fam), "",
               "With fewer than 6 problems the exact test cannot reach p ≤ 0.05 after correction (smallest two-sided p with n problems is 2/2ⁿ); such a table is descriptive.", ""]
    for name, A, Bm in (("E3 (P3): exact h − ours", OEX, OURS),):
        for k in ("Rfinal", "AUC"):
            row = next((r for r in cross_rows if r["A"] == A and r["B"] == Bm and r["metric"] == k), None)
            if row:
                verdict = "supported (interval above −1 s)" if row["ci_lo"] > -1 else "REFUTED (interval below −1 s)" if row["ci_hi"] < -1 else "undecided (interval contains −1 s)"
                md.append(f"**{name}, {k}:** mean over {row['n_problems']} problems {f(row['mean_over_problems'])} s, 95 % interval [{f(row['ci_lo'])}, {f(row['ci_hi'])}] → P3 {verdict}.")
    # P1 magnitude and E3b
    if any(BOPE in cells[c] and OURS in cells[c] for c in nat):
        tot = small = no2se = 0
        for r in pair_rows:
            if r["A"] == OURS and r["B"] == BOPE and r["task_key"] in {tinfo[c]["key"] for c in nat}:
                tot += 1
                small += (-r["Rfinal_diff_mean"]) < 3
                no2se += not (r["Rfinal_diff_mean"] < -2 * r["Rfinal_diff_se"])
        md += ["", f"**P1 counts:** tasks with BOPE − ours < 3 s at the final checkpoint: {small}/{tot}; tasks where ours does not beat BOPE by 2 SE: {no2se}/{tot} (P1 refuted if either exceeds 20 % of tasks, or T1 fails)."]
    e3b = []
    for c in nat:
        pe = next((r for r in pair_rows if r["A"] == OEX and r["B"] == PBO and r["task_key"] == tinfo[c]["key"] and r["budget"] == c[1]), None)
        po = next((r for r in pair_rows if r["A"] == OURS and r["B"] == PBO and r["task_key"] == tinfo[c]["key"] and r["budget"] == c[1]), None)
        if pe and po:
            ex_beats = pe["AUC_diff_mean"] < -2 * pe["AUC_diff_se"]
            ours_beats = po["AUC_diff_mean"] < -2 * po["AUC_diff_se"]
            e3b.append((tinfo[c]["label"], ex_beats, ours_beats))
    if e3b:
        bad = [t for t, e, o in e3b if o and not e]
        md += ["", f"**E3b (P3, second half):** exact h beats PBO v2 by 2 SE (AUC) on {sum(e for _, e, _ in e3b)}/{len(e3b)} tasks; ours beats PBO v2 by 2 SE on {sum(o for _, _, o in e3b)}/{len(e3b)}; "
               f"tasks where ours does and exact h does not: {len(bad)} ({'; '.join(bad) if bad else 'none'}) — refuted if 2 or more."]

    # ---------- stratified by m, exploratory correlations
    md += ["", "## 4. Stratified by the number of measured outcomes m (per-task mean paired differences; descriptive)", "",
           "| m | problems | tasks | ours − PBO v2, AUC (mean over tasks; tasks ours better) | ours − PBO v2, Rfinal | ours − PBO v2, N₃ median diff | ours − PBO-EUBO, AUC | ours − BOPE, Rfinal |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    ms = sorted({tinfo[c]["m"] for c in nat if tinfo[c]["m"] is not None})
    for m_ in ms:
        cs = [c for c in nat if tinfo[c]["m"] == m_]
        def cellv(A, Bm, k):
            v = [dtask[(A, Bm, k)][c] for c in cs if c in dtask.get((A, Bm, k), {})]
            return f"{f(mean(v))} ({sum(x < 0 for x in v)}/{len(v)})" if v else "–"
        md.append(f"| {m_} | {', '.join(sorted({tinfo[c]['problem'] for c in cs}))} | {len(cs)} | {cellv(OURS, PBO, 'AUC')} | {cellv(OURS, PBO, 'Rfinal')} | {cellv(OURS, PBO, 'N3_median')} | {cellv(OURS, EUBO, 'AUC')} | {cellv(OURS, BOPE, 'Rfinal')} |")
    dv = dtask.get((OURS, PBO, "AUC"), {})
    cs = [c for c in nat if c in dv]
    if len(cs) >= 5:
        sav = [-dv[c] for c in cs]
        share = [tinfo[c]["lam"] ** 2 / (1 + tinfo[c]["lam"] ** 2) for c in cs]
        md += ["", f"**Exploratory (not a test; tasks differ in many things at once):** Spearman correlation over {len(cs)} tasks of the saving AUC(PBO v2) − AUC(ours) with the share of a, λ²/(1+λ²): {f(spearman(sav, share))} (P2 predicts negative); "
               f"with m: {f(spearman(sav, [tinfo[c]['m'] for c in cs]))} (P2 predicts positive); with d: {f(spearman(sav, [tinfo[c]['d'] for c in cs]))} (P2 predicts positive)."]
        bump = [c for c in nat if tinfo[c]["a"] == "bump"]
        for lab in (OURS, PBO):
            v = [(tinfo[c]["d"], tinfo[c]["m"], next((r["AUC_mean"] for r in cell_rows if r["task_key"] == tinfo[c]["key"] and r["budget"] == c[1] and r["method"] == lab), None)) for c in bump]
            v = [x for x in v if x[2] is not None]
            if len(v) >= 5:
                md.append(f"Over {len(v)} bump tasks, Spearman of {lab}'s mean AUC with d: {f(spearman([x[2] for x in v], [x[0] for x in v]))}; with m: {f(spearman([x[2] for x in v], [x[1] for x in v]))} (P4 predicts a flatter relation for ours than for PBO v2).")

    # ---------- sweeps
    sweep_rows = []
    if a.sweeps:
        sw = json.load(open(a.sweeps))
        bykey = defaultdict(list)
        for c in cells:
            bykey[c[0]].append(c)
        md += ["", "## 5. Sweeps (per chain: arm means, per-seed OLS slope across arms, exact Wilcoxon over seeds; Holm over all sweep tests)", ""]
        tests = {}
        for blk in sw["blocks"]:
            md += [f"### {blk['name']}: x = {blk['x_name']}", ""]
            for ch in blk["chains"]:
                arms = []
                for arm in ch["arms"]:
                    cs = [c for c in bykey.get(arm["task"]["key"], []) if c[1] == sw.get("budget", 100)]
                    arms.append((arm["x"], cs[0] if cs else None, arm))
                xs = sorted({x for x, _, _ in arms})
                cx = {x: c for x, c, _ in arms if c is not None}
                labs = sorted({l for c in cx.values() for l in cells[c]})
                md += [f"**{ch['id']}**", "", "| method | metric | " + " | ".join(f"x = {x:g}" for x in xs) + " | per-seed slope (mean ± SE) | seeds |", "| --- | --- | " + " | ".join("---" for _ in xs) + " | --- | --- |"]
                def series(lab, k):
                    """seed -> list of values across xs (only seeds present in every arm)."""
                    if any(x not in cx or lab not in cells[cx[x]] for x in xs):
                        return {}
                    seeds = set.intersection(*[set(cells[cx[x]][lab]) for x in xs])
                    return {s_: [cells[cx[x]][lab][s_][k] for x in xs] for s_ in sorted(seeds)}
                for lab in labs:
                    for k in ("AUC", "Rfinal"):
                        cellsx = []
                        for x in xs:
                            rs = list(cells[cx[x]][lab].values()) if x in cx and lab in cells[cx[x]] else []
                            cellsx.append(pm([r[k] for r in rs]) + (f" (N₃ {nmed([r['N3'] for r in rs], rs[0]['budget'])[0]}, {nmed([r['N3'] for r in rs], rs[0]['budget'])[1]} cens.)" if rs and k == "AUC" else "") if rs else "missing")
                        ser = series(lab, k)
                        sl = [slope(xs, v) for v in ser.values()]
                        md.append(f"| {lab} | {k} | " + " | ".join(cellsx) + f" | {pm(sl, 3) if sl else '–'} | {len(sl)} |")
                        sweep_rows.append(dict(block=blk["name"], chain=ch["id"], quantity=lab, metric=k, xs=json.dumps(xs), slope_mean=mean(sl) if sl else None, slope_se=se(sl) if sl else None, n_seeds=len(sl)))
                md.append("")
                for t in blk.get("tests", []):
                    sa, sb = series(t["A"], t["metric"]), (series(t["B"], t["metric"]) if t.get("B") else None)
                    seeds = sorted(set(sa) & set(sb)) if sb is not None else sorted(sa)
                    if not seeds:
                        md.append(f"- {t['id']} [{ch['id']}]: not computable (arms or methods missing)")
                        continue
                    sl = [slope(xs, [u - v for u, v in zip(sa[s_], sb[s_])] if sb is not None else sa[s_]) for s_ in seeds]
                    n, W, p = wilcoxon_exact(sl)
                    name = f"{t['id']} [{ch['id']}]"
                    tests[name] = p
                    sign_ok = (mean(sl) < 0) == (t["predicted"] == "negative")
                    md.append(f"- {name}: slope of {t['A']}{' − ' + t['B'] if t.get('B') else ''} ({t['metric']}) on x = {pm(sl, 3)} over {len(sl)} seeds; predicted {t['predicted']}; sign {'as predicted' if sign_ok else 'AGAINST prediction'}; Wilcoxon p = {f(p, 4)}")
                    sweep_rows.append(dict(block=blk["name"], chain=ch["id"], quantity=f"TEST {t['id']}: {t['A']}" + (f" − {t['B']}" if t.get("B") else ""), metric=t["metric"], xs=json.dumps(xs), slope_mean=mean(sl), slope_se=se(sl), n_seeds=len(sl), predicted=t["predicted"], sign_as_predicted=sign_ok, wilcoxon_p=p))
                md.append("")
        if tests:
            hp = holm(tests)
            md += ["**Holm over the sweep tests:** " + "; ".join(f"{k}: {f(v, 4)}" for k, v in hp.items()), ""]
            for r in sweep_rows:
                for k, v in hp.items():
                    if r["quantity"].startswith("TEST " + k.split(" [")[0] + ":") and r["chain"] == k.split("[")[1][:-1]:
                        r["holm_p"] = v

    # ---------- health
    md += ["", "## 6. Health flags", ""]
    md += [f"- code versions: {dict(codes)}", f"- runs with optimiser starts stopped at the iteration limit: {sum(1 for r in runs if r['fit_limit'])} of {len(runs)}; self-duels in total: {sum(r['self_duels'] for r in runs)}"]
    seen, uniq = set(), []
    for x in flags:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    md += [f"- {x}" for x in uniq] if uniq else ["- no seed-set, duplicate, failure, version or regret flags"]

    open(os.path.join(a.out, "report.md"), "w").write("\n".join(md) + "\n")
    for name, rows in (("cells.csv", cell_rows), ("paired.csv", pair_rows), ("cross_task.csv", cross_rows), ("sweeps.csv", sweep_rows)):
        if rows:
            keys = list(dict.fromkeys(k for r in rows for k in r))
            with open(os.path.join(a.out, name), "w", newline="") as fh:
                w = csv.DictWriter(fh, keys)
                w.writeheader()
                w.writerows(rows)
    with open(os.path.join(a.out, "flags.txt"), "w") as fh:
        fh.write("\n".join(uniq) + "\n")
    print(f"{len(runs)} logs, {len(cells)} tasks, {len(uniq)} flags -> {a.out}/report.md")


if __name__ == "__main__":
    main()
