"""Tests for v3: hard constraints, the penalised human, constraint-aware scoring and engines (notes/16)."""
import math

import numpy as np
import pytest
import torch

from pmpbo import constraints as CN
from pmpbo.human import Human
from pmpbo.methods import MethodConfig, run
from pmpbo.problems import FEAS_TOL, get_problem, sobol
from pmpbo.scoring import Scorer, get_optimum, get_refs
from pmpbo.task import Task, TaskConfig

DEV = dict(problem="CRE23", a="bump", a_coords=(0, 1, 2, 3), held_back=None, lam=1.0, constrained=True)


@pytest.fixture(scope="module")
def task():
    return Task(TaskConfig(**DEV))


def test_constraint_sign_convention_matches_published_cre23():
    """BOCoDe: c <= 0 = satisfied. CRE23 (disc brake, Tanabe & Ishibuchi): g1 = (x2 - x1) - 20 >= 0 is feasible."""
    p = get_problem("CRE23")
    X = sobol(256, 4, 1)
    raw = p.lb + (p.ub - p.lb) * X
    _, C = p.raw_all(X)
    assert torch.allclose(C[:, 0], -((raw[:, 1] - raw[:, 0]) - 20.0), atol=1e-9)
    assert torch.allclose(p.constraints(X), C / p.con_scale)
    assert (p.con_scale > 0).all()


def test_feasibility_violation_and_unconstrained_default(task):
    X = sobol(4096, 4, 5)
    C = task.constraints(X)
    feas = task.feasible(X)
    assert torch.equal(feas, (C <= FEAS_TOL).all(-1))
    v = task.violation(X)
    assert (v[feas] <= 4 * FEAS_TOL).all() and (v[~feas] > 0).all()
    assert 0.55 < feas.double().mean() < 0.75  # 64 % of the box is feasible
    free = Task(TaskConfig(problem="CRE23", a="bump", a_coords=(0, 1, 2, 3), held_back=None))
    assert free.feasible(X).all() and float(free.violation(X).abs().max()) == 0.0
    assert torch.equal(free.U_c(X), free.U(X)) and torch.equal(free.U_human(X), free.U(X))


def test_cache_keys_of_unconstrained_tasks_are_unchanged():
    """v2 caches (optima, stats, refs) must stay valid: the new fields enter the keys of constrained tasks only."""
    c = TaskConfig(problem="RE37")
    assert "constrained" not in c.hidden_key() and "human" not in c.key()
    assert c.key().endswith("|lam=1|pad=None")
    k1, k2 = TaskConfig(**DEV).key(), TaskConfig(**{**DEV, "human": "u_only"}).key()
    assert k1 != k2 and "constrained" in k1
    assert TaskConfig(**DEV).short() != TaskConfig(**{**DEV, "human": "u_only"}).short()
    with pytest.raises(NotImplementedError):
        TaskConfig(**DEV, pad_d=10)


def test_penalised_utility(task):
    X = sobol(8192, 4, 6)
    U, Uc, feas, v = task.U(X), task.U_c(X), task.feasible(X), task.violation(X)
    assert torch.equal(Uc[feas], U[feas])  # feasible designs are not touched
    pen = (U - Uc)[~feas]
    d = task.pen_delta
    assert (pen > d - 1e-12).all() and (pen < 2 * d + 1e-12).all()  # step Delta, saturating at 2 Delta
    order = v[~feas].argsort()
    assert (pen[order].diff() >= -1e-12).all()  # larger violation, larger penalty
    o = get_optimum(task)
    assert math.isclose(d, (o["u_box"] - o["u_opt"]) + 5.0 * task.s, rel_tol=1e-12)
    # every infeasible design is at least pen_margin noise scales below the feasible optimum
    assert float(Uc[~feas].max()) <= o["u_opt"] - 5.0 * task.s + 1e-9
    # the human's optimum is the feasible optimum
    assert float(Uc.max()) <= o["u_opt"] + 1e-9


def test_feasible_optimum_and_refs(task):
    o, r = get_optimum(task), get_refs(task)
    x = torch.tensor(o["x_opt_native"]).unsqueeze(0)
    assert bool(task.feasible(x)) and math.isclose(float(task.U(x)), o["u_opt"], abs_tol=1e-9)
    assert o["u_box"] >= o["u_opt"] and not o["box_optimum_feasible"] and o["active"] == [0]
    X = sobol(2**15, 4, 99)
    feas = task.feasible(X)
    assert float(task.U(X)[feas].max()) <= o["u_opt"] + 1e-9  # no feasible design beats the cached optimum
    assert o["n_agree"] >= 3
    sc = Scorer(task)
    assert abs(sc.regret(sc.x_opt)) < 1e-9
    assert r["bope_floor"] > 3 * task.s and r["best_feasible_corner_regret"] > 3 * task.s
    assert r["max_infeasible_Uc_gap"] >= 5.0 * task.s - 1e-9
    assert 0 < r["random_feasible_60"] < r["bope_floor"]


def test_regret_penalises_infeasible_recommendations_identically(task):
    sc = Scorer(task)
    X = sobol(2048, 4, 7)
    feas = task.feasible(X)
    xi, xf = X[~feas][0], X[feas][0]
    assert math.isclose(sc.regret(xf), sc.u_opt - float(task.U(xf[None])), abs_tol=1e-12)
    assert sc.regret(xi) >= 5.0 * task.s - 1e-9
    assert math.isclose(sc.regret(xi), sc.u_opt - float(task.U_c(xi[None])), abs_tol=1e-12)
    # the same scorer under the secondary human setting: regret does not depend on what the human is asked
    sc2 = Scorer(Task(TaskConfig(**{**DEV, "human": "u_only"})))
    assert math.isclose(sc2.regret(xi), sc.regret(xi), abs_tol=1e-8) and math.isclose(sc2.u_opt, sc.u_opt, abs_tol=1e-8)  # separately cached optima
    f = sc.feasibility(xi)
    assert f["feasible"] is False and f["violation"] > 0


def test_penalised_human_rates(task):
    """Design duels follow sigmoid((U_c - U_c') / s) under 'penalised' and sigmoid((U - U') / s) under 'u_only'."""
    X = sobol(4096, 4, 8)
    feas, U = task.feasible(X), task.U(X)
    # an infeasible design whose U is HIGHER than a feasible one's
    xf = X[feas][U[feas].argmin()]
    cand = X[~feas]
    xi = cand[(task.U(cand) - float(task.U(xf[None]))).clamp_min(0).argmax()]
    assert float(task.U(xi[None])) > float(task.U(xf[None]))
    for human, fn in (("penalised", "U_c"), ("u_only", "U")):
        t = Task(TaskConfig(**{**DEV, "human": human}))
        h = Human(t, seed=0)
        delta = float(getattr(t, fn)(xi[None]) - getattr(t, fn)(xf[None]))
        p = 1.0 / (1.0 + math.exp(-delta / t.s))
        n = 4000
        k = sum(h.compare_designs(xi, xf)["label"] for _ in range(n))
        assert abs(k / n - p) < 4 * math.sqrt(max(p * (1 - p), 1e-4) / n) + 1e-3, (human, k / n, p)
    # outcome duels never depend on feasibility
    t = Task(TaskConfig(**DEV))
    y = t.h(torch.stack([xi, xf]))
    h1, h2 = Human(t, 3), Human(Task(TaskConfig(**{**DEV, "human": "u_only"})), 3)
    assert [h1.compare_outcomes(y[0], y[1])["label"] for _ in range(50)] == [h2.compare_outcomes(y[0], y[1])["label"] for _ in range(50)]


def test_simulated_constraints_are_sign_preserving(task):
    X = sobol(512, 4, 9)
    Cs, C = task.simulate_constraints(X), task.constraints(X)
    assert torch.equal(torch.sign(Cs), torch.sign(C))
    assert torch.allclose(Cs, torch.sign(C) * torch.log1p(C.abs()))


def test_pof_model_and_constrained_argmax(task):
    X = sobol(60, 4, 10)
    cm = CN.fit_constraint_model(X, task.simulate_constraints(X))
    Xt = sobol(1024, 4, 11)
    with torch.no_grad():
        lp = CN.log_pof(cm, Xt)
        lp_train = CN.log_pof(cm, X)
    feas = task.feasible(Xt)
    assert (lp <= 1e-12).all()
    # simulated designs are known exactly once the observations are passed in (the GP alone can leave PoF ~ 0.5 at a
    # simulated design close to the boundary): feasible -> PoF 1, infeasible -> PoF 0; other designs are not touched
    ftr = task.feasible(X)
    Csim = task.simulate_constraints(X)
    with torch.no_grad():
        lk = CN.log_pof(cm, X, X, Csim)
        assert torch.equal(CN.log_pof(cm, Xt, X, Csim), lp)
    assert float(lk[ftr].abs().max()) == 0.0 and float(lk[~ftr].max()) == CN.KNOWN_BAD
    assert float(lp_train[ftr].exp().mean()) > 0.9 and float(lp_train[~ftr].exp().mean()) < 0.2
    Xg = X[:5].clone().requires_grad_(True)  # the override keeps the function differentiable
    CN.log_pof(cm, Xg + 0.01, X, Csim).sum().backward()
    assert torch.isfinite(Xg.grad).all()
    # the model separates feasible from infeasible test designs and PoF >= 0.95 is (almost always) truly feasible
    assert float(lp[feas].exp().mean()) > 0.8 and float(lp[~feas].exp().mean()) < 0.25
    sure = lp >= math.log(CN.TAU_REC)
    assert int(sure.sum()) > 50 and float(feas[sure].double().mean()) > 0.97
    fn = lambda Z: Z[:, 0] + Z[:, 1]  # noqa: E731
    x, ok = CN.constrained_argmax(fn, lambda Z: CN.log_pof(cm, Z), 4, seed=0, tau=CN.TAU_REC, raw=256)
    assert ok and float(CN.log_pof(cm, x[None])) >= math.log(CN.TAU_REC) - 1e-9
    with torch.no_grad():
        best_pool = fn(Xt[sure]).max()
    assert float(fn(x[None])) >= float(best_pool) - 1e-6  # at least as good as the best admissible Sobol point
    # oracle indicator: admissible == truly feasible; with nothing admissible the most nearly feasible point is returned
    lo = CN.oracle_log_pof(task)
    x2, ok2 = CN.constrained_argmax(fn, lo, 4, seed=1, tau=CN.TAU_DUEL, raw=256, grad=False)
    assert ok2 and bool(task.feasible(x2[None]))
    x3, ok3 = CN.constrained_argmax(fn, lambda Z: torch.full((len(Z),), -50.0, dtype=torch.double) - Z[:, 0], 4, seed=2, tau=0.5, raw=64, grad=False)
    assert not ok3 and float(x3[0]) < 0.1


AUDIT = ("code_version", "outcome_ranges", "x_opt", "refs", "constraints")


@pytest.mark.parametrize("method", ["ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "pbo_v2_beta1_feasoracle", "pbo_eubo", "bope", "oracle"])
def test_constrained_runs_and_audit_fields(method):
    log = run(method, TaskConfig(**DEV), MethodConfig(name=method, checkpoint_every=3, rec_raw=128, n_cand=64, n_local=16), 6, 0)
    for k in AUDIT:
        assert k in log, k
    t = Task(TaskConfig(**DEV))
    sc = Scorer(t)
    c = log["constraints"]
    assert c["human"] == "penalised" and math.isclose(c["pen_delta"], t.pen_delta)
    duels = [q for q in log["queries"] if q["type"] in "OD"]
    assert len(duels) == (0 if method == "oracle" else 6)
    for q in duels:  # feasibility of every queried design is in the log and is the truth
        assert q["feas1"] == bool(t.feasible(torch.tensor(q["x1"])[None])) and q["feas2"] == bool(t.feasible(torch.tensor(q["x2"])[None]))
    for q in log["queries"]:
        if q["type"] in ("S", "U"):
            assert q["feas"] == bool(t.feasible(torch.tensor(q["x"])[None]))
    assert c["n_comparisons_infeasible"] == sum(not (q["feas1"] and q["feas2"]) for q in duels)
    for cp in log["checkpoints"]:
        x = torch.tensor(cp["x_rec"])
        assert cp["feasible"] == bool(t.feasible(x[None]))
        assert math.isclose(cp["regret"], sc.u_opt - float(t.U_c(x[None])), abs_tol=1e-9)
        assert (cp["regret_feas"] is None) == (not cp["feasible"])
        if cp["feasible"]:
            assert math.isclose(cp["regret_feas"], cp["regret"], abs_tol=1e-9) and cp["regret"] > -1e-9
        else:
            assert cp["regret"] >= 5.0 * t.s - 1e-9
        if method != "oracle":
            assert "hyper" in cp
    if method in ("pbo_v2_beta1", "pbo_eubo"):  # simulator-free: no simulation, no feasibility knowledge
        assert log["counts"]["N_S"] == 0 and c["n_sims"] == 0
        if method == "pbo_v2_beta1":
            assert log["feas_mode"] is None
    if method == "pbo_v2_beta1_feasoracle":  # the oracle ablation only ever shows feasible designs and recommends feasible designs
        assert log["feas_mode"] == "oracle" and c["n_comparisons_infeasible"] == 0
        assert all(cp["feasible"] for cp in log["checkpoints"])
    if method in ("ours_v2_beta1", "sim_design_composite_v2_beta1"):
        assert log["feas_mode"] == "gp" and "c_lengthscale" in log["checkpoints"][-1]["hyper"]
        assert log["counts"]["N_S"] <= 2 * 5 + 3
    if method == "bope":
        assert "c_lengthscale" in log["checkpoints"][-1]["hyper"] and log["counts"]["N_D"] == 0


def test_simulator_free_pbo_never_touches_simulator_or_constraints(monkeypatch):
    """Spy test: on a constrained task pbo_v2 / pbo_eubo call neither the simulator nor the constraint functions; the
    only channel for feasibility is the human's answers (the audit annotation runs after the method, on a new Task)."""
    calls = {"n": 0}

    def boom(self, *a, **k):
        calls["n"] += 1
        raise AssertionError("simulator-free method touched the simulator / constraints")

    import pmpbo.constraints as cmod

    orig = cmod.annotate_log
    monkeypatch.setattr(cmod, "annotate_log", lambda log, task, scorer: log)  # annotation uses the truth by design
    monkeypatch.setattr(Task, "simulate", boom)
    monkeypatch.setattr(Task, "simulate_constraints", boom)
    real_U_human = Task.U_human
    seen = {"human": 0}

    def spy(self, X):
        seen["human"] += 1
        return real_U_human(self, X)

    monkeypatch.setattr(Task, "U_human", spy)
    for m in ("pbo_v2_beta1", "pbo_eubo"):
        run(m, TaskConfig(**DEV), MethodConfig(name=m, checkpoint_every=4, rec_raw=64, n_cand=32, n_local=8, diagnostics=False), 4, 1)
    assert calls["n"] == 0 and seen["human"] == 8
    monkeypatch.setattr(cmod, "annotate_log", orig)


def test_ours_asks_and_recommends_feasible_designs_on_dev_task():
    """With the constraint GPs, a short run of ours shows the human (almost) only feasible designs and its
    recommendations are admissible under the model; ignoring the constraints (`_nocon`) does not have this property."""
    cfg = TaskConfig(**DEV)
    mc = dict(checkpoint_every=4, rec_raw=256, n_cand=64, n_local=16)
    a = run("ours_v2_beta1", cfg, MethodConfig(name="ours_v2_beta1", **mc), 12, 0)
    assert a["constraints"]["share_infeasible_design_duels"] in (None, 0.0) or a["constraints"]["share_infeasible_design_duels"] <= 0.1
    assert all(cp["hyper"]["rec_admissible"] for cp in a["checkpoints"])
    assert a["counts"]["N_S"] <= 2 * 5 + 6
    assert sum(a["feas_sims"].values()) <= 12 + 1
    b = run("ours_v2_beta1_nocon", cfg, MethodConfig(name="ours_v2_beta1_nocon", **mc), 12, 0)
    assert b["feas_mode"] is None and "c_lengthscale" not in b["checkpoints"][-1]["hyper"]


def test_annotation_counts_on_synthetic_log(task):
    sc = Scorer(task)
    X = sobol(512, 4, 12)
    feas = task.feasible(X)
    xf, xi = X[feas][:2], X[~feas][:2]
    log = {"queries": [{"type": "D", "x1": xf[0].tolist(), "x2": xf[1].tolist()}, {"type": "D", "x1": xf[0].tolist(), "x2": xi[0].tolist()},
                       {"type": "O", "x1": xi[0].tolist(), "x2": xi[1].tolist()}, {"type": "O", "x1": None, "x2": None},
                       {"type": "S", "x": xi[1].tolist()}, {"type": "S", "x": xf[1].tolist()}],
           "checkpoints": [{"x_rec": xi[0].tolist(), "regret": sc.regret(xi[0])}, {"x_rec": xf[0].tolist(), "regret": sc.regret(xf[0])}], "final": {}}
    out = CN.annotate_log(log, task, sc)
    c = out["constraints"]
    assert c["n_comparisons_with_designs"] == 3 and c["n_comparisons_infeasible"] == 2
    assert c["n_design_duels"] == 2 and c["n_design_duels_infeasible"] == 1 and c["share_infeasible_design_duels"] == 0.5
    assert c["n_sims"] == 2 and c["n_sims_feasible"] == 1
    assert out["checkpoints"][0]["feasible"] is False and out["checkpoints"][0]["regret_feas"] is None
    assert out["final"]["feasible"] is True and math.isclose(out["final"]["regret_feas"], sc.regret(xf[0]), abs_tol=1e-12)
    assert np.isfinite(c["pen_delta"])


def test_bope_runs_when_no_simulated_design_is_feasible():
    """Pilot failure (notes/16, section 4): on CRE32 (2.6 % feasible) none of the initial simulations is feasible and
    BoTorch's infeasible-cost path called the learned objective on a 2-d tensor. Must run and stay within budget."""
    cfg = TaskConfig(problem="CRE32", a="bump", a_coords=(0, 1, 2, 3), held_back=None, lam=1.0, constrained=True)
    log = run("bope", cfg, MethodConfig(name="bope", checkpoint_every=4, rec_raw=128), 4, 0)
    sims = [q for q in log["queries"] if q["type"] == "S"]
    assert not any(q["feas"] for q in sims[:14])  # the situation that crashed
    assert log["counts"] == {"N_S": 16, "N_O": 4, "N_D": 0} and "regret" in log["final"]


def test_no_negative_regret_at_sobol_and_spread_starts():
    """The feasible optimum must not be beaten by any feasible design (pilot: a CRE24 recommendation had regret -1 s
    against a local optimum; the search now also starts from points spread over the feasible region)."""
    for kw in (DEV, dict(problem="CRE24", a="bump", a_coords=(0, 1, 2, 3), held_back=None, lam=2.0, constrained=True)):
        t = Task(TaskConfig(**kw))
        sc = Scorer(t)
        X = sobol(2**16, t.D, 4242)
        feas = t.feasible(X)
        assert float(t.U(X)[feas].max()) <= sc.u_opt + 1e-9
    # the design that exposed the problem (recommended by ours_v2_beta1, seed 0, in the pilot)
    x = torch.tensor([[0.9998, 0.1976, 0.1359, 0.7391, 0.9659, 0.999, 0.0005]])  # logged to 4 digits
    if bool(t.feasible(x)):
        assert float(t.U(x)) <= sc.u_opt + 1e-9
