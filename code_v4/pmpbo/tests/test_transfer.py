"""v4: design envelopes, per-problem a-blocks of the joint kernel, carry-over of g and absence of leakage."""
import json
import math

import pytest
import torch

from pmpbo import laplace as LP
from pmpbo import models as M
from pmpbo import sequence as SQ
from pmpbo.methods.core import MethodConfig
from pmpbo.methods.v2 import V2Engine, check_carry, run_v2
from pmpbo.problems import sobol
from pmpbo.task import Task, TaskConfig

T1, T2 = [TaskConfig(**kw) for kw in SQ.SEQUENCES["RE33_far"][:2]]
MC = MethodConfig(name="t", diagnostics=False, rec_raw=64, rec_restarts=2, n_cand=48, n_local=8, checkpoint_every=4)


def test_envelope_task_same_person_same_outcome_meaning():
    t = Task(T2)
    parent = Task(TaskConfig(problem="RE33", a="bump", held_back=None, a_coords=(0, 1, 2, 3)))
    X = sobol(64, 4, 1)
    lo, hi = torch.tensor(T2.box_lo), torch.tensor(T2.box_hi)
    assert torch.allclose(t.to_native(X), lo + (hi - lo) * X)
    assert torch.allclose(t.h(X), parent.h(t.to_native(X)))  # one simulator, one normalisation
    assert t.s == parent.s  # the same person on every problem
    assert t.m == 3 and t.prob is parent.prob
    # the unmeasured part lives on the problem's own coordinates, with the problem's centre
    c = torch.tensor(T2.a_center)
    assert float(t.a(c[None])) == pytest.approx(0.0, abs=1e-12) and float(t.a(X).max()) < 0
    # lambda = 1: sd(a_k) = sd(g o h_k) on this problem's design space
    Xs = sobol(2**14, 4, 20261201)
    assert float(t.a(Xs).std()) == pytest.approx(float(t.g(t.h(Xs)).std()), rel=1e-6)
    assert t.cfg.key() != Task(T1).cfg.key() and "box=" in t.cfg.key()
    assert "box" not in TaskConfig().key() and "ac=" not in TaskConfig().key()  # pre-v4 cache keys unchanged


def test_joint_kernel_problem_blocks():
    m, D = 2, 3
    g = torch.Generator().manual_seed(0)
    kern = LP.Kern("joint", m=m, D=D, frozen={0: (math.log(0.7), torch.log(torch.tensor([0.5, 1.0, 2.0])))}, cur=1)
    th = kern.default_theta() + 0.1 * torch.randn(kern.n_par, generator=g, dtype=torch.double)
    Y, X = torch.rand(6, m, generator=g, dtype=torch.double), torch.rand(6, D, generator=g, dtype=torch.double)
    cur = M.aug_design(Y, X)  # no t column: current problem
    old = torch.cat([M.aug_design(Y, X), torch.zeros(6, 1, dtype=torch.double)], -1)  # same (y, x), earlier problem 0
    curt = torch.cat([cur, torch.ones(6, 1, dtype=torch.double)], -1)
    ky = kern(th, cur, cur, "y")
    assert torch.allclose(kern(th, cur, old), ky)  # different problems share ONLY the g-part
    assert torch.allclose(kern(th, cur, old, "a"), torch.zeros(6, 6, dtype=torch.double))
    assert torch.allclose(kern(th, cur, curt), kern(th, cur, cur))  # rows without t are current-problem rows
    ka_old = math.exp(math.log(0.7)) * LP._rbf(X, X, torch.log(torch.tensor([0.5, 1.0, 2.0], dtype=torch.double))) * th[0].exp()
    assert torch.allclose(kern(th, old, old, "a"), ka_old)
    assert torch.allclose(kern.diag(th, old), torch.diagonal(kern(th, old, old)))
    assert torch.allclose(kern.diag(th, cur, "a"), torch.diagonal(kern(th, cur, cur, "a")))
    out = M.aug_outcome(Y, D)
    assert torch.allclose(kern(th, out, old), ky) and torch.allclose(kern(th, out, cur), ky)
    plain = LP.Kern("joint", m=m, D=D)  # no earlier problems: the v2 kernel
    assert torch.allclose(plain(th, cur, cur), ky + th[0].exp() * th[1].exp() * LP._rbf(X, X, th[2 + m:]))


@pytest.fixture(scope="module")
def first_problem():
    log, eng = run_v2("ours_v2", T1, MC, 10, 5, return_engine=True, schedule="interleaved", beta=1.0)
    return log, eng, json.loads(json.dumps(eng.export_carry()))


def test_carry_keeps_g_and_resets_a(first_problem):
    log, e1, carry = first_problem
    assert e1.n["O"] == 5 and e1.n["D"] == 5
    assert len(carry["outcome_duels"]["w"]) == 5 and len(carry["past"]) == 1 and len(carry["past"][0]["xw"]) == 5
    e2 = V2Engine("ours_v2", T2, MC, 10, 6, carry=carry)
    e2._add_sims(sobol(10, 4, 6), "sobol_init")
    e2.build(refit=False)  # shared hyperparameters as carried, a-part at the prior default
    th1, th2 = e1.pm.theta, e2.pm.theta
    assert th2[0] == th1[0] and torch.equal(th2[2:5], th1[2:5])  # s2 and k_y lengthscales carried
    d = e2._kern().default_theta()
    assert th2[1] == d[1] and torch.equal(th2[5:], d[5:])  # rho, ls_a of the new problem: prior default
    assert e2.n == {"S": 10, "O": 0, "D": 0} and e2.n_carried == {"O": 5, "D": 5} and e2.pm.k == 10
    # g is retained: the same posterior mean of g at arbitrary outcome vectors as at the end of problem 1
    Y = sobol(32, 3, 3)
    assert torch.allclose(e2.pm.mean(M.aug_outcome(Y, 4), "y"), e1.pm.mean(M.aug_outcome(Y, 4), "y"), atol=1e-8)
    assert torch.allclose(e2.pm.cov(M.aug_outcome(Y, 4), "y"), e1.pm.cov(M.aug_outcome(Y, 4), "y"), atol=1e-8)
    # the unmeasured part of the NEW problem is at its prior: mean exactly 0, covariance = prior kernel
    C = sobol(16, 4, 4)
    Z = e2.feat(C)
    assert float(e2.pm.mean(Z, "a").abs().max()) == 0.0
    assert torch.allclose(e2.pm.cov(Z, "a"), e2.pm.kern(e2.pm.theta, Z, Z, "a"), atol=1e-12)
    # ... while the earlier problem's a-block is not at its prior (its design duels are still explained as g + a_1)
    Zold = torch.cat([Z, torch.zeros(16, 1, dtype=torch.double)], -1)
    assert float(e2.pm.mean(Zold, "a").abs().max()) > 0
    # nothing of problem 1's simulator state came along
    assert len(e2.Xs) == 10 and e2.rec_prev is None and len(e2.Xw) == 0
    # the next export keeps both problems' blocks
    c2 = e2.export_carry()
    assert [p["t"] for p in c2["past"]] == [0, 1]


def test_carried_state_is_closed(first_problem):
    _, e1, carry = first_problem
    check_carry(carry)
    flat = json.dumps(carry)
    for word in ("u_opt", "x_opt", "regret", "U_rec", "c_a", "noise", "box", "a_center"):
        assert word not in flat
    for bad in ({**carry, "u_opt": 1.0}, {**carry, "task": T1.to_dict()}, {**carry, "past": [{**carry["past"][0], "x_opt": [0.5] * 4}]}):
        with pytest.raises(ValueError):
            check_carry(bad)
    with pytest.raises(ValueError):  # a method without outcome duels must not receive any
        V2Engine("sim_design_composite_v2", T2, MC, 4, 0, carry=carry)
    with pytest.raises(ValueError):  # a state built on outcome vectors cannot be loaded as a physical-design state
        V2Engine("pbo_tr_v2", T2, MC, 4, 0, carry={**carry, "m": 4})
    # the carried numbers are exactly the logged queries / answers of problem 1 (nothing derived from hidden functions)
    qo = [q for q in first_problem[0]["queries"] if q["type"] == "O"]
    w = [q["y1"] if q["label"] == 1 else q["y2"] for q in qo]
    assert torch.allclose(torch.tensor(carry["outcome_duels"]["w"]), torch.tensor(w))
    qd = [q for q in first_problem[0]["queries"] if q["type"] == "D"]
    xw = [q["x1"] if q["label"] == 1 else q["x2"] for q in qd]
    assert torch.allclose(torch.tensor(carry["past"][0]["xw"]), torch.tensor(xw))


def test_sequence_no_access_to_earlier_problem(monkeypatch):
    """Spy: once problem 2 has started, no hidden function of problem 1 is evaluated again, for any transfer method."""
    monkeypatch.setitem(SQ.SEQUENCES, "tmp2", SQ.SEQUENCES["RE33_far"][:2])
    calls = []
    for name in ("U", "h", "g", "a", "simulate"):
        orig = getattr(Task, name)

        def spy(self, *a, _o=orig, **k):
            calls.append(self.cfg.key())
            return _o(self, *a, **k)

        monkeypatch.setattr(Task, name, spy)
    k1, k2 = T1.key(), T2.key()
    for method in ("ours_v2_beta1_tr_invest", "sim_design_composite_v2_beta1_tr", "pbo_v2_beta1_tr"):
        calls.clear()
        log = SQ.run_sequence("tmp2", method, MC, 8, 2)
        first2 = calls.index(k2)
        assert k1 in calls[:first2] and k1 not in calls[first2:], method
        p1, p2 = log["problems"]
        assert p1["carried_in"]["outcome_duels"] == 0 and p1["carried_in"]["design_duels_of_earlier_problems"] == 0
        assert p2["carried_in"]["outcome_duels"] == p1["counts"]["N_O"]
        assert p2["carried_in"]["design_duels_of_earlier_problems"] == p1["counts"]["N_D"]
        assert p2["counts"]["N_O"] + p2["counts"]["N_D"] == 8 and p2["code_version"] == log["code_version"]
        assert "outcome_ranges" in p2 and "x_opt" in p2 and "hyper" in p2["checkpoints"][-1]
        if method.endswith("invest"):
            inv = [q for q in p1["queries"] if q["type"] != "S"][:2]  # 30 % of 8 -> 2 hypothetical outcome duels first
            assert all(q["type"] == "O" and q["how"] == "invest_global" and q["x1"] is None for q in inv)
            assert all(0 <= v <= 1 for q in inv for v in q["y1"] + q["y2"])
            assert not any(q.get("how") == "invest_global" for q in p2["queries"])
        if method.startswith("sim_design"):
            assert p1["counts"]["N_O"] == 0 and p2["counts"]["N_O"] == 0
        if method.startswith("pbo"):
            assert p1["counts"]["N_S"] == 0 and p2["counts"]["N_S"] == 0 and "simulate" not in str([q["type"] for q in p2["queries"] if q["type"] == "S"])


def test_scratch_methods_and_mult_rule(monkeypatch):
    monkeypatch.setitem(SQ.SEQUENCES, "tmp2", SQ.SEQUENCES["RE33_far"][:2])
    from pmpbo.methods import REGISTRY

    log = SQ.run_sequence("tmp2", "pbo_v2_beta1", MC, 4, 1)
    solo = REGISTRY["pbo_v2_beta1"](T2, MC, 4, SQ.problem_seed(1, 1))
    assert log["problems"][1]["queries"] == solo["queries"] and log["transfer"] is False
    assert log["problems"][1]["carried_in"]["outcome_duels"] == 0
    lm = SQ.run_sequence("tmp2", "ours_v2_beta1_tr_mult", MC, 4, 1)
    assert [p["method"]["o_gain_mult"] for p in lm["problems"]] == [2.0, 1.0]


def test_bope_carries_outcome_comparisons(monkeypatch):
    monkeypatch.setitem(SQ.SEQUENCES, "tmp2", SQ.SEQUENCES["RE33_far"][:2])
    mc = MethodConfig(name="bope_tr", diagnostics=False, rec_raw=64, rec_restarts=2, num_restarts=2, raw_samples=32, mc_samples=16, checkpoint_every=4)
    log = SQ.run_sequence("tmp2", "bope_tr", mc, 4, 0)
    p1, p2 = log["problems"]
    assert p1["carried_in"]["outcome_duels"] == 0 and p2["carried_in"]["outcome_duels"] == 4
    assert p2["counts"] == {"N_S": p2["counts"]["N_S"], "N_O": 4, "N_D": 0}
    assert all(q["how"] != "random_simulated" for q in p2["queries"] if q["type"] == "O")  # g model in use from the first question
