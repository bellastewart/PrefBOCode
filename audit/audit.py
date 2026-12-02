#!/usr/bin/env python
"""Independent audit of a directory of prefBO run logs.

    python audit.py <results_dir> [--code-dir DIR] [--rerun K] [--meta] [--tasks FILE] [--diff-summary FILE]

Prints a PASS / WARN / FAIL report, writes <results_dir>/AUDIT_REPORT.md and AUDIT_REPORT_stats.csv.
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = the audit itself could not run,
3 = no FAIL but CANNOT AUDIT (a task or method feature the harness does not implement).
See README.md for what every check means.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "2")  # login-node etiquette: the audit itself never uses more than 4 threads

import numpy as np  # noqa: E402
import torch  # noqa: E402

TITLES = {
    "A": "Ground truth (U, regret, optimum, reference levels)",
    "B": "Simulated human (calibration, orientation, dependence, query quality)",
    "C": "Information access and budgets",
    "D": "Completeness, balance, mixtures",
    "E": "Model health",
    "F": "Determinism (reruns)",
    "G": "Statistics (independent recomputation)",
    "H": "Metamorphic tests on the code",
}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("results_dir", nargs="?", help="directory of run logs (searched recursively); optional with --meta-only")
    p.add_argument("--code-dir", default=None, help="directory containing the pmpbo package (config caches; code for --rerun / --meta). Read only: a snapshot is executed")
    p.add_argument("--ranges", default=None, help="outcome normalisation ranges JSON (default: <code-dir>/pmpbo/data/outcome_ranges.json)")
    p.add_argument("--tasks", default=None, help="task list (one pmpbo.run argument string per line): the runs that should exist")
    p.add_argument("--expect-seeds", type=int, default=None, help="every (task, method) must have seeds 0..N-1")
    p.add_argument("--diff-summary", default=None, help="Markdown printed by the project's summarize script, to diff against check G")
    p.add_argument("--rerun", type=int, default=0, help="F: rerun K randomly chosen logs with the code in --code-dir")
    p.add_argument("--rerun-fastest", action="store_true", help="F: rerun the K shortest runs instead of a random sample under the time limit")
    p.add_argument("--rerun-max-seconds", type=float, default=240.0, help="F: only logs whose logged wall time is below this are candidates")
    p.add_argument("--meta", action="store_true", help="H: run the metamorphic tests against --code-dir")
    p.add_argument("--meta-only", action="store_true", help="H only, no results directory needed")
    p.add_argument("--meta-methods", nargs="*", default=None)
    p.add_argument("--meta-budget", type=int, default=16)
    p.add_argument("--meta-seeds", type=int, default=5)
    p.add_argument("--focus", nargs="*", default=None, help="G: only show paired differences involving these methods (CSV always has all)")
    p.add_argument("--seed", type=int, default=20261130, help="seed of the audit's own randomness")
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--report", default=None, help="report path (default: <results_dir>/AUDIT_REPORT.md)")
    p.add_argument("--work", default=None, help="scratch directory for snapshots and reruns")
    p.add_argument("--skip", default="", help="letters of checks to skip, e.g. 'B'")
    p.add_argument("--max-procs", type=int, default=4, help="processes (one thread each) used at a time for reruns / metamorphic runs")
    p.add_argument("--no-probe", action="store_true", help="do not ask the code in --code-dir for its own U / h / lift matrix / cached optimum")
    return p


def render(rep, args, meta: dict) -> str:
    from checks import LEVELS

    overall = rep.status()
    out = [f"# Audit report — {meta['target']}", "",
           f"Generated {meta['when']} by `audit/audit.py` (audit seed {args.seed}). Logs: {meta.get('n_runs', 0)} runs, {meta.get('n_groups', 0)} task(s). "
           f"Code dir: `{args.code_dir}`{meta.get('code_hash', '')}. Wall time {meta['wall']:.0f} s.", "",
           f"## Verdict: **{overall}{' + CANNOT AUDIT' if overall == 'FAIL' and any(i['level'] == 'CANNOT' for i in rep.items) else ''}**", "",
           "| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |", "| --- | --- | --- | --- | --- | --- |"]
    for c, title in TITLES.items():
        it = [i for i in rep.items if i["check"] == c]
        n = lambda L: sum(i["level"] == L for i in it)  # noqa: E731
        out.append(f"| {c}. {title} | {rep.status(c)} | {n('FAIL')} | {n('CANNOT')} | {n('WARN')} | {n('NA')} |")
    out.append("")
    cant = [i for i in rep.items if i["level"] == "CANNOT"]
    if cant:
        out += ["## CANNOT AUDIT (harness limitation — these parts are neither PASS nor FAIL)", ""] + [f"- **{i['check']}** {i['msg']}" for i in cant] + [""]
    fails = [i for i in rep.items if i["level"] == "FAIL"]
    if fails:
        out += ["## All FAIL findings", ""] + [f"- **{i['check']}** {i['msg']}" + (f" — {i['detail']}" if i["detail"] else "") for i in fails] + [""]
    for c, title in TITLES.items():
        it = [i for i in rep.items if i["check"] == c]
        if not it and c not in rep.tables:
            continue
        out += [f"## {c}. {title} — {rep.status(c)}", ""]
        for L in LEVELS:
            sel = [i for i in it if i["level"] == L]
            if L == "PASS" and len(sel) > (60 if c == "A" else 12):
                out.append(f"- PASS × {len(sel)} (e.g. {sel[0]['msg']})")
                out += [f"- **PASS** {i['msg']}" for i in sel if "pooled" in i["msg"] or "diff against" in i["msg"]]
                continue
            for i in sel:
                out.append(f"- **{L}** {i['msg']}" + (f"\n  - {i['detail']}" if i["detail"] else ""))
        out.append("")
        for tb in rep.tables.get(c, []):
            out += [tb, ""]
    return "\n".join(out)


def console(rep) -> None:
    for c, title in TITLES.items():
        it = [i for i in rep.items if i["check"] == c]
        if not it:
            continue
        print(f"\n[{rep.status(c):4s}] {c}. {title}")
        for L in ("FAIL", "CANNOT", "WARN", "NA"):
            sel = [i for i in it if i["level"] == L]
            for i in sel[:25]:
                print(f"   {L:4s} {i['msg']}")
            if len(sel) > 25:
                print(f"   {L:4s} … {len(sel) - 25} more (see the Markdown report)")
        print(f"   PASS × {sum(i['level'] == 'PASS' for i in it)}")


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    torch.set_num_threads(min(args.threads, 4))
    t0 = time.time()
    import checks as C
    import truth as T

    rng = np.random.default_rng(args.seed)
    rep = C.Report()
    os.makedirs(os.path.join(HERE, "cache"), exist_ok=True)
    T.OPT_CACHE = os.path.join(HERE, "cache", "optima.json")
    work = args.work or os.path.join(HERE, "work")
    os.makedirs(work, exist_ok=True)
    meta = {"when": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "target": args.results_dir or f"code {args.code_dir}"}
    skip = set(args.skip.upper())
    if args.meta_only:
        if not args.code_dir:
            print("--meta-only needs --code-dir", file=sys.stderr)
            return 2
        import dynamic

        dynamic.check_H(rep, args.code_dir, work, rng, methods=args.meta_methods, budget=args.meta_budget, n_stat=args.meta_seeds)
        meta["wall"] = time.time() - t0
        path = args.report or os.path.join(work, "AUDIT_META.md")
    else:
        if not args.results_dir or not os.path.isdir(args.results_dir):
            print("results_dir missing or not a directory", file=sys.stderr)
            return 2
        rpath = args.ranges or (os.path.join(args.code_dir, "pmpbo", "data", "outcome_ranges.json") if args.code_dir else None)
        if not rpath or not os.path.exists(rpath):
            print("normalisation ranges not found: give --code-dir or --ranges", file=sys.stderr)
            return 2
        ranges_all = T.load_ranges(rpath)
        B = C.Batch(args.results_dir)
        meta.update(n_runs=len(B.runs), n_groups=len(B.groups))
        print(f"audit: {len(B.runs)} logs, {len(B.groups)} task(s) in {args.results_dir}", flush=True)
        cache = os.path.join(HERE, "cache", "optima.json")
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        if args.code_dir and not args.no_probe and B.runs:
            import dynamic

            dynamic.MAX_PROCS = max(1, args.max_procs)
            try:
                B.probe, B.probe_hash = dynamic.probe(args.code_dir, {k: json.loads(k) for k in sorted({r.tkey for r in B.runs})}, work, args.seed)
                if "error" in B.probe and not isinstance(B.probe.get("error"), dict):
                    rep.add("A", "NA", f"the code in --code-dir could not be probed ({str(B.probe.get('error'))[:200]}): no direct comparison of the audit's U with the code's")
                    B.probe = {}
                meta["code_hash"] = f" (snapshot {B.probe_hash})"
            except Exception as e:  # noqa: BLE001
                rep.add("A", "NA", f"the code in --code-dir could not be probed ({type(e).__name__}: {e})")
        if not set("ABCDEG") <= skip:  # a rerun-only invocation needs no ground truth
            C.evaluate_truth(B, ranges_all, cache, rep)
        if "A" not in skip:
            C.check_A(B, rep, ranges_all, args.code_dir)
            if args.tasks:
                C.screen_tasks(B, rep, ranges_all, args.tasks)
        if "B" not in skip:
            C.check_B(B, rep, rng)
        if "C" not in skip:
            C.check_C(B, rep)
        if "D" not in skip:
            C.check_D(B, rep, args.tasks, args.expect_seeds)
        if "E" not in skip:
            C.check_E(B, rep)
        if "G" not in skip:
            path0 = args.report or os.path.join(args.results_dir, "AUDIT_REPORT.md")
            stats = C.check_G(B, rep, (path0[:-3] if path0.endswith(".md") else path0) + "_stats.csv", args.focus)
            if args.diff_summary:
                C.diff_summary(B, rep, stats, args.diff_summary)
            else:
                rep.add("G", "NA", "no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's")
        if args.rerun and "F" not in skip:
            if not args.code_dir:
                rep.add("F", "NA", "--rerun needs --code-dir")
            else:
                import dynamic

                dynamic.MAX_PROCS = max(1, args.max_procs)
                dynamic.check_F(B, rep, args.code_dir, args.rerun, rng, work, args.rerun_max_seconds, args.rerun_fastest)
        elif "F" not in skip:
            rep.add("F", "NA", "determinism not checked in this invocation (use --rerun K --code-dir DIR)")
        if args.meta and args.code_dir:
            import dynamic

            dynamic.check_H(rep, args.code_dir, work, rng, methods=args.meta_methods, budget=args.meta_budget, n_stat=args.meta_seeds, ranges_all=ranges_all)
        else:
            rep.add("H", "NA", "metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)")
        meta["wall"] = time.time() - t0
        path = args.report or os.path.join(args.results_dir, "AUDIT_REPORT.md")
    console(rep)
    with open(path, "w") as f:
        f.write(render(rep, args, meta))
    overall = rep.status()
    nF, nW, nC = (sum(i["level"] == L for i in rep.items) for L in ("FAIL", "WARN", "CANNOT"))
    print(f"\nAUDIT {overall}: {nF} FAIL, {nC} CANNOT AUDIT, {nW} WARN. Report: {path}")
    return 1 if overall == "FAIL" else (3 if overall == "CANNOT AUDIT" else 0)


if __name__ == "__main__":
    sys.exit(main())
