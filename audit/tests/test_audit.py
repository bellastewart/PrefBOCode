"""Unit tests of the audit: plant a synthetic bug in a copy of real logs and require a FAIL
from the right check. Run:

    /pscratch/sd/i/istewart/envs/prefbo/bin/python -m pytest audit/tests -q
"""
from __future__ import annotations

import glob
import json
import os
import shutil
import sys

import numpy as np
import pytest
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.dirname(HERE)
ROOT = os.path.dirname(AUDIT)
sys.path.insert(0, AUDIT)

import checks as C  # noqa: E402
import truth as T  # noqa: E402

PILOT = os.path.join(ROOT, "results", "pilot_re37")
CODE = os.path.join(ROOT, "code")
RANGES = T.load_ranges(os.path.join(CODE, "pmpbo", "data", "outcome_ranges.json"))
METHODS = ["bope", "pbo_eubo", "ours_joint", "oracle"]
SEEDS = [0, 1, 2]
CACHE = os.path.join(AUDIT, "cache", "optima.json")


@pytest.fixture()
def logs(tmp_path):
    d = tmp_path / "res"
    d.mkdir()
    for f in glob.glob(os.path.join(PILOT, "*.json")):
        L = json.load(open(f))
        if L["cli"]["method"] in METHODS and L["seed"] in SEEDS:
            shutil.copy(f, d)
    assert len(list(d.iterdir())) == 2 * len(METHODS) * len(SEEDS)
    return str(d)


def files(d, method=None, lam=None, seed=None):
    out = []
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        L = json.load(open(f))
        if (method is None or L["cli"]["method"] == method) and (lam is None or L["task"]["lam"] == lam) and (seed is None or L["seed"] == seed):
            out.append(f)
    return out


def edit(f, fn):
    L = json.load(open(f))
    fn(L)
    json.dump(L, open(f, "w"))


def audit(d, summary=None):
    rep = C.Report()
    B = C.Batch(d)
    C.evaluate_truth(B, RANGES, CACHE, rep)
    C.check_A(B, rep, RANGES, CODE, check_ranges=False)
    C.check_B(B, rep, np.random.default_rng(0))
    C.check_C(B, rep)
    C.check_D(B, rep)
    C.check_E(B, rep)
    st = C.check_G(B, rep, None)
    if summary:
        C.diff_summary(B, rep, st, summary)
    return rep


def fails(rep, check):
    return [i["msg"] for i in rep.items if i["check"] == check and i["level"] == "FAIL"]


def truth_of(L):
    return T.Truth(L["task"], RANGES[L["task"]["problem"]])


# ----------------------------------------------------------------------------- baseline
def test_clean_copy_passes_A_to_D(logs):
    rep = audit(logs)
    for c in "ABCDG":
        assert not fails(rep, c), (c, fails(rep, c))
    # the pilot's known model-health problem must NOT pass
    assert any("not converged" in m for m in fails(rep, "E"))


# ------------------------------------------------------------------------- A: ground truth
@pytest.mark.parametrize("shift", [0.01, -0.01])
def test_shifted_optimum(logs, shift):
    def fn(L):
        L["u_opt"] += shift
        for c in L["checkpoints"]:
            c["regret"] += shift
        L["final"]["regret"] += shift

    for f in files(logs, lam=1.0):
        edit(f, fn)
    msgs = fails(audit(logs), "A")
    assert any(("exceeds the best value" in m) if shift > 0 else ("logged optimum is beaten" in m) for m in msgs), msgs


def test_wrong_recommendation_utility(logs):
    def fn(L):
        L["checkpoints"][3]["x_rec"][0] = min(1.0, L["checkpoints"][3]["x_rec"][0] + 0.05) if L["checkpoints"][3]["x_rec"][0] < 0.9 else 0.5

    edit(files(logs, "ours_joint", 1.0, 1)[0], fn)
    assert any("U_rec differs" in m for m in fails(audit(logs), "A"))


def test_negative_regret(logs):
    def fn(L):
        L["checkpoints"][5]["regret"] = -0.003

    edit(files(logs, "bope", 0.0, 2)[0], fn)
    msgs = fails(audit(logs), "A")
    assert any("regret below" in m for m in msgs) and any("logged regret differs" in m for m in msgs)


def test_tampered_simulation_output(logs):
    def fn(L):
        q = [q for q in L["queries"] if q["type"] == "S"][7]
        q["y"][0] += 1e-3

    edit(files(logs, "bope", 1.0, 0)[0], fn)
    assert any("simulation outputs differ" in m for m in fails(audit(logs), "A"))


# ----------------------------------------------------------------------- B: simulated human
def test_flipped_labels(logs):
    def fn(L):
        for q in L["queries"]:
            if q["type"] == "D":
                q["label"] = 1 - q["label"]

    for f in files(logs, "pbo_eubo", 1.0):
        edit(f, fn)
    msgs = fails(audit(logs), "B")
    assert any("pbo_eubo [D]" in m and "orientation wrong" in m for m in msgs), msgs


def test_partly_flipped_labels(logs):
    rng = np.random.default_rng(1)

    def fn(L):
        for q in L["queries"]:
            if q["type"] == "O" and rng.random() < 0.15:
                q["label"] = 1 - q["label"]

    for f in files(logs, "bope"):
        edit(f, fn)
    msgs = fails(audit(logs), "B")
    assert any("bope [O]" in m for m in msgs), msgs


def test_outcome_comparisons_depend_on_a(logs):
    """Outcome duels answered with g(y) + a(x) instead of g(y)."""
    def fn(L):
        t = truth_of(L)
        s = t.stats()["s"]
        rng = np.random.default_rng(L["seed"])
        for q in L["queries"]:
            if q["type"] == "O":
                with torch.no_grad():
                    g = t.g(torch.tensor([q["y1"], q["y2"]]))
                    a = t.a(torch.tensor([q["x1"], q["x2"]]))
                d = float(g[0] + a[0] - g[1] - a[1]) / s
                q["label"] = int(rng.random() < 1 / (1 + np.exp(-np.clip(d, -700, 700))))

    for f in files(logs, "bope", 1.0) + files(logs, "ours_joint", 1.0):
        edit(f, fn)
    msgs = fails(audit(logs), "B")
    assert any("[O]" in m and ("depend on the unmeasured part" in m or "not calibrated" in m) for m in msgs), msgs
    assert any("depend on the unmeasured part" in m for m in msgs), msgs


def test_design_comparisons_ignore_a(logs):
    def fn(L):
        t = truth_of(L)
        s = t.stats()["s"]
        rng = np.random.default_rng(L["seed"])
        for q in L["queries"]:
            if q["type"] == "D":
                with torch.no_grad():
                    g = t.gh(torch.tensor([q["x1"], q["x2"]]))
                q["label"] = int(rng.random() < 1 / (1 + np.exp(-np.clip(float(g[0] - g[1]) / s, -700, 700))))

    for f in files(logs, "pbo_eubo", 1.0):
        edit(f, fn)
    msgs = fails(audit(logs), "B")
    assert any("pbo_eubo [D]" in m for m in msgs), msgs


def test_wrong_noise_scale(logs):
    """Human ten times noisier than the logged s."""
    def fn(L):
        t = truth_of(L)
        s = 10 * t.stats()["s"]
        rng = np.random.default_rng(L["seed"])
        for q in L["queries"]:
            if q["type"] == "D":
                with torch.no_grad():
                    u = t.U(torch.tensor([q["x1"], q["x2"]]))
                q["label"] = int(rng.random() < 1 / (1 + np.exp(-float(u[0] - u[1]) / s)))

    for f in files(logs, "pbo_eubo"):
        edit(f, fn)
    msgs = fails(audit(logs), "B")
    assert any("pbo_eubo [D]" in m for m in msgs), msgs


# --------------------------------------------------------------------- C: information access
def test_leaked_held_back_objective_appended(logs):
    def fn(L):
        t = truth_of(L)
        for q in L["queries"]:
            if q["type"] == "S":
                q["y"] = q["y"] + [float(t.held_back_value(torch.tensor([q["x"]]))[0])]

    edit(files(logs, "bope", 1.0, 1)[0], fn)
    msgs = fails(audit(logs), "C")
    assert any("held-back" in m for m in msgs), msgs


def test_leaked_held_back_objective_replacing_a_component(logs):
    def fn(L):
        t = truth_of(L)
        for q in L["queries"]:
            if q["type"] == "S":
                q["y"][1] = 0.5 * float(t.held_back_value(torch.tensor([q["x"]]))[0]) + 0.1  # affine copy

    edit(files(logs, "ours_joint", 1.0, 0)[0], fn)
    rep = audit(logs)
    assert any("held-back" in m for m in fails(rep, "C")), fails(rep, "C")
    assert any("simulation outputs differ" in m for m in fails(rep, "A"))


def test_bope_with_design_comparison_and_pbo_with_simulation(logs):
    def fn(L):
        q = next(q for q in L["queries"] if q["type"] == "O")
        q.update(type="D")

    def fn2(L):
        L["queries"].append({"type": "S", "x": [0.5] * 4, "y": [0.5, 0.5], "how": "x"})
        L["counts"]["N_S"] = 1

    edit(files(logs, "bope", 0.0, 0)[0], fn)
    edit(files(logs, "pbo_eubo", 0.0, 0)[0], fn2)
    msgs = fails(audit(logs), "C")
    assert any("bope used query type" in m for m in msgs) and any("pbo_eubo used query type" in m for m in msgs), msgs


def test_budget_and_initial_designs(logs):
    def fn(L):  # one human comparison too many
        L["queries"].append(dict(next(q for q in reversed(L["queries"]) if q["type"] == "D")))
        L["counts"]["N_D"] += 1

    def fn2(L):  # a different initial design
        L["queries"][2]["x"][0] = 0.123456

    edit(files(logs, "ours_joint", 1.0, 2)[0], fn)
    edit(files(logs, "bope", 1.0, 1)[0], fn2)
    msgs = fails(audit(logs), "C")
    assert any("human comparisons, budget is" in m for m in msgs), msgs
    assert any("initial designs identical" in m for m in msgs), msgs


def test_bope_depends_on_lambda(logs):
    def fn(L):
        q = [q for q in L["queries"] if q["type"] == "O"][40]
        q["label"] = 1 - q["label"]

    edit(files(logs, "bope", 1.0, 0)[0], fn)
    assert any("differs between λ" in m for m in fails(audit(logs), "C"))


# ------------------------------------------------------------------ D: completeness, mixtures
def test_dropped_seed(logs):
    os.remove(files(logs, "ours_joint", 1.0, 2)[0])
    msgs = fails(audit(logs), "D")
    assert any("seed sets differ" in m for m in msgs), msgs


def test_dropped_method_in_one_task(logs):
    for f in files(logs, "pbo_eubo", 0.0):
        os.remove(f)
    assert any("absent here" in m for m in fails(audit(logs), "D"))


def test_truncated_run_failure_record_mixed_versions(logs):
    def fn(L):
        L["checkpoints"] = L["checkpoints"][:-3]

    def fn2(L):
        L["versions"]["botorch"] = "0.17.0"

    def fn3(L):
        L["method"]["num_restarts"] = 8

    edit(files(logs, "bope", 0.0, 1)[0], fn)
    edit(files(logs, "bope", 0.0, 2)[0], fn2)
    edit(files(logs, "ours_joint", 0.0, 2)[0], fn3)
    json.dump({"error": "FloatingPointError: PairwiseGP MAP is not finite"}, open(os.path.join(logs, "x__ours_joint__b60__s9.failed"), "w"))
    open(os.path.join(logs, "broken__s0.json"), "w").write('{"task": ')
    msgs = fails(audit(logs), "D")
    for needle in ("truncated", "failure record", "library versions", "different method configs", "unreadable"):
        assert any(needle in m for m in msgs), (needle, msgs)


# ----------------------------------------------------------------------------- E and G
def test_nan_and_identical_methods(logs):
    def fn(L):
        L["checkpoints"][4]["regret"] = float("nan")

    edit(files(logs, "bope", 0.0, 0)[0], fn)
    # make 'ours_joint' a verbatim copy of 'bope' (a setting that does nothing)
    for sd in SEEDS:
        src, dst = files(logs, "bope", 1.0, sd)[0], files(logs, "ours_joint", 1.0, sd)[0]
        L = json.load(open(src))
        L["cli"]["method"] = "ours_joint"
        L["method"]["name"] = "ours_joint"
        json.dump(L, open(dst, "w"))
    msgs = fails(audit(logs), "E")
    assert any("non-finite" in m for m in msgs), msgs
    assert any("identical comparison sequences" in m for m in msgs), msgs


def test_summary_diff_catches_wrong_and_pooled_rows(logs, tmp_path):
    good = tmp_path / "good.md"
    rep0 = C.Report()
    B = C.Batch(logs)
    C.evaluate_truth(B, RANGES, CACHE, rep0)
    C.check_A(B, rep0, RANGES, None, check_ranges=False)
    st = C.check_G(B, rep0, None)
    lines = []
    for lam in (0.0, 1.0):
        lines += [f"### λ = {lam:g}", "", "| Method | seeds | final regret @60 (mean ± SE) |", "| --- | --- | --- |"]
        for g in B.groups:
            if json.loads(g[0])["lam"] == lam:
                for m in METHODS:
                    s = st[(g, m)]
                    lines.append(f"| {m} | {s['n']} (0–2) | {s['mean']:.4f} ± {s['se']:.4f} |")
    good.write_text("\n".join(lines))
    C.diff_summary(B, rep0, st, str(good))
    assert not fails(rep0, "G")
    bad = tmp_path / "bad.md"
    bad.write_text("\n".join(lines).replace("| pbo_eubo | 3", "| pbo_eubo | 2"))
    rep1 = C.Report()
    C.diff_summary(B, rep1, st, str(bad))
    assert any("pbo_eubo" in m for m in fails(rep1, "G"))
    # a second task with the same lambda (and the same header) in the directory
    for f in files(logs, "pbo_eubo", 1.0):
        L = json.load(open(f))
        L["task"]["g"] = "priority"
        json.dump(L, open(f.replace("__pbo_eubo__", "__pbo_eubo_other__"), "w"))
    B2 = C.Batch(logs)
    rep2 = C.Report()
    C.evaluate_truth(B2, RANGES, CACHE, rep2)
    C.check_A(B2, rep2, RANGES, None, check_ranges=False)
    st2 = C.check_G(B2, rep2, None)
    C.diff_summary(B2, rep2, st2, str(good))  # correct rows, but the header no longer identifies the task
    assert any("fits several tasks" in i["msg"] for i in rep2.items if i["level"] == "WARN")
    # the pilot summarize.py behaviour: both tasks pooled into one (lambda, method) row
    g2 = [g for g in B2.groups if json.loads(g[0])["lam"] == 1.0]
    vals = [r.ev["regret"][-1] for g in g2 for r in B2.groups[g].get("pbo_eubo", {}).values()]
    assert len(vals) == 6
    pooled = "\n".join(lines).replace(next(l for l in lines[len(lines) // 2:] if l.startswith("| pbo_eubo")),
                                      f"| pbo_eubo | 6 (0–2) | {np.mean(vals):.4f} ± {np.std(vals, ddof=1) / 6 ** 0.5:.4f} |")
    pf = tmp_path / "pooled.md"
    pf.write_text(pooled)
    rep3 = C.Report()
    C.diff_summary(B2, rep3, st2, str(pf))
    assert any("mixes tasks" in m for m in fails(rep3, "G")), fails(rep3, "G")


def test_truth_matches_logged_values_and_formulas():
    """The independent reimplementation agrees with the frozen code's logged U, s, c_a (not circular:
    truth.py shares no code with pmpbo) and the best-of-N helper is exact on a toy case."""
    f = sorted(glob.glob(os.path.join(PILOT, "*lam1*ours_joint*s0.json")))[0]
    L = json.load(open(f))
    t = truth_of(L)
    assert abs(t.stats()["s"] - L["noise_scale_s"]) < 1e-12 and abs(t.stats()["c_a"] - L["c_a"]) < 1e-12
    X = torch.tensor([c["x_rec"] for c in L["checkpoints"]])
    assert float((t.U(X) - torch.tensor([c["U_rec"] for c in L["checkpoints"]])).abs().max()) < 1e-12
    r = np.array([0.0, 1.0, 2.0, 3.0])
    assert abs(T.Truth.best_of_n(r, 1) - 1.5) < 1e-12
    assert abs(T.Truth.best_of_n(r, 2) - (0 * 7 + 1 * 5 + 2 * 3 + 3 * 1) / 16) < 1e-12


# ------------------------------------------------- features the harness does not implement
def test_unknown_task_kind_is_cannot_audit_not_a_silent_default(logs):
    """The failure class of 2026-11-30: a task kind the harness does not know (then 'bump') was silently
    audited as a = 0. It must be CANNOT AUDIT: no ground truth, no PASS, no misleading FAIL, non-zero exit."""
    def fn(L):
        L["task"]["a"] = "ridge"

    for f in files(logs, lam=1.0):
        edit(f, fn)
    rep = audit(logs)
    cant = [i["msg"] for i in rep.items if i["level"] == "CANNOT"]
    assert any("CANNOT AUDIT: unknown task.a='ridge'" in m and "12 run(s) NOT verified" in m for m in cant), cant
    assert rep.status("A") == "CANNOT AUDIT"
    assert not any("lam=1" in m for m in fails(rep, "A") + fails(rep, "B")), "no verdict may be given on an unknown task"
    assert not any("lam=1" in i["msg"] and i["level"] == "PASS" and i["check"] in "AB" for i in rep.items)
    import audit as audit_cli

    for f in files(logs, lam=0.0):
        edit(f, fn)
    code = audit_cli.main([logs, "--ranges", os.path.join(CODE, "pmpbo", "data", "outcome_ranges.json"), "--skip", "E", "--report", os.path.join(logs, "R.md")])
    assert code == 3
    assert "CANNOT AUDIT" in open(os.path.join(logs, "R.md")).read()


@pytest.mark.parametrize("field,value,needle", [("twist", 0.5, "unknown task.twist=0.5"), ("g", "lexmax", "unknown task.g='lexmax'"),
                                                ("g_params", {"sharpness": 3}, "unknown task.g_params.sharpness=3"), ("pad_d", 2, "unknown task.pad_d=2")])
def test_unknown_task_fields_and_values(logs, field, value, needle):
    def fn(L):
        L["task"][field] = value

    for f in files(logs, "bope", 1.0):
        edit(f, fn)
    cant = [i["msg"] for i in audit(logs).items if i["level"] == "CANNOT"]
    assert any(needle in m for m in cant), cant


def test_unknown_method_option(logs):
    def fn(L):
        L["method"]["peek_true_a"] = True

    edit(files(logs, "ours_joint", 1.0, 0)[0], fn)
    rep = audit(logs)
    assert any("unknown method.peek_true_a" in i["msg"] for i in rep.items if i["level"] == "CANNOT" and i["check"] == "C")


def test_bump_and_lift_from_their_written_definitions():
    task = {"problem": "RE37", "g": "chebyshev", "g_params": {}, "a": "bump", "held_back": -1, "a_coords": [1, 3], "a_K": 2, "lam": 2.0, "pad_d": None,
            "sim_noise": 0.0, "target_err": 0.3, "lift_d": None, "lift_seed": 0, "tie_nu": 0.0, "flip_prob": 0.0}
    t = T.Truth(task, RANGES["RE37"])
    x = torch.tensor([[0.1, 0.5, 0.9, 0.2]])
    assert abs(float(t.a_raw(x)) - (-((0.5 - 0.3) ** 2 + (0.2 - 0.7) ** 2) / 2)) < 1e-15  # c = (0.3, 0.7) on S = (1, 3)
    assert t.m == 2 and t.hb == 2  # the last output stays removed from h
    c_a = t.stats()["c_a"]
    assert abs(float(t.U(x)) - (float(t.g(t.h(x))) + 2.0 * c_a * (-0.145))) < 1e-14
    # lifted: h(x) = h0(A x), a on the first native coordinates of x
    tl = T.Truth({**task, "lift_d": 10}, RANGES["RE37"])
    assert T.lift_structure_violations(tl.A, 4) == []
    xl = torch.rand(5, 10, generator=torch.Generator().manual_seed(1), dtype=torch.double)
    assert float((tl.h(xl) - t.h(xl @ tl.A.T)).abs().max()) < 1e-15
    assert float((tl.a_raw(xl) - t.a_raw(xl[:, :4])).abs().max()) < 1e-15
    bad = tl.A.clone()
    bad[0, 5] += 0.05  # variable 5 now in two groups, row no longer sums to one
    assert T.lift_structure_violations(bad, 4)
    with pytest.raises(T.CannotAudit):
        T.Truth({**task, "a": "bump", "a_coords": [0, 7]}, RANGES["RE37"])
    with pytest.raises(T.CannotAudit):
        T.Truth({k: v for k, v in task.items() if k != "target_err"}, RANGES["RE37"])


def test_n_init_sim_zero_is_a_value():
    class R:
        L = {"method": {"n_init_sim": 0}}

    assert C.n_init(R, 4) == 0
    R.L = {"method": {"n_init_sim": None}}
    assert C.n_init(R, 4) == 10
