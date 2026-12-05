"""Tests for the round-2 baselines (methods/baselines2.py and the round-2 options of baselines.py; notes/21, notes/27)."""
import copy
import math

import pytest
import torch
from botorch.utils.multi_objective.pareto import is_non_dominated

from pmpbo import laplace as LP
from pmpbo.methods import REGISTRY, MethodConfig, run
from pmpbo.methods import baselines as B
from pmpbo.methods import baselines2 as B2
from pmpbo.problems import sobol
from pmpbo.task import TaskConfig

DEV = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2, 3), lam=1.0)
M1 = TaskConfig(problem="RE21", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=1.82)  # one measured outcome


def _mc(**kw):
    return MethodConfig(checkpoint_every=3, num_restarts=2, raw_samples=32, mc_samples=16, rec_raw=64, rec_restarts=2, pref_samples=2, **kw)


def _strip(log):
    log = copy.deepcopy(log)
    log.pop("timing")
    log.get("baseline_settings", {}).pop("stage1_seconds", None)
    log.get("baseline_settings", {}).pop("stage1_timing", None)
    for c in log["checkpoints"]:
        c.pop("wall_s")
    return log


def test_round2_registry_adds_new_names_only():
    assert not (set(B2.BASELINES2) & set(B.BASELINES)) and all(REGISTRY[k] is v for k, v in B2.BASELINES2.items())
    assert all(REGISTRY[k] is v for k, v in B.BASELINES.items())


def test_default_picker_is_the_round1_picker_and_options_do_what_they_say():
    F = sobol(12, 3, 5)
    u = 4.0 * (-(F - 0.4).pow(2).sum(-1))
    a, b, c = B.FinitePicker(3), B.FinitePicker(3, unstick=True), B.FinitePicker(3, rule="challenger")
    for pk in (a, b, c):
        pk.set_candidates(F)
    for _ in range(12):  # noise-free answers; a and b must ask the same pairs until b's rule fires
        pa, pb, pc = a.next_pair(), b.next_pair(), c.next_pair()
        assert "unstuck" not in a.last and "rule" not in a.last
        if not b.last.get("unstuck"):
            assert pa == pb
        with torch.no_grad():
            mu = c.pm.mean(F)
        assert pc[1] == int(mu.argmax()) and pc[0] != pc[1] and c.last["rule"] == "challenger"  # challenger against the current best
        for pk, (i, j) in ((a, pa), (b, pb), (c, pc)):
            pk.add(F[i], F[j]) if u[i] >= u[j] else pk.add(F[j], F[i])
        if b.last.get("unstuck"):
            break
    # a stuck state built by hand: two-member plausible set whose pair was asked UNSTICK_AFTER times -> a third candidate is asked
    pk = B.FinitePicker(3, unstick=True)
    pk.set_candidates(F)
    for _ in range(40):
        i, j = pk.next_pair()
        if pk.last.get("unstuck"):
            assert pk.last["n_plausible"] <= 2
            break
        pk.add(F[i], F[j]) if u[i] >= u[j] else pk.add(F[j], F[i])
    assert pk.n_unstuck >= 1, "the picker never left its two-member set"
    assert max(pk.asked.values()) <= B.UNSTICK_AFTER + 1


def test_weighted_proxy_model_reduces_to_scaled_proxy_and_has_exact_gradient():
    g = torch.Generator().manual_seed(0)
    A, Bm = torch.rand(40, 3, generator=g, dtype=torch.double), torch.rand(40, 3, generator=g, dtype=torch.double)
    f = lambda X: 6.0 * X[..., 0] + 0.2 * X[..., 1] + 2.0 * torch.sin(4 * X[..., 2])  # noqa: E731
    first = torch.rand(40, generator=g, dtype=torch.double) < torch.sigmoid(f(A) - f(Bm))
    Zw, Zl = torch.where(first[:, None], A, Bm), torch.where(first[:, None], Bm, A)
    th = torch.tensor([math.log(3.0), math.log(0.5), math.log(0.8), math.log(0.6)], dtype=torch.double)
    one = B2.WeightedProxyPairModel(LP.Kern("plain", dim=3), Zw, Zl, lambda X: X[..., :1], (torch.tensor([0.3]), 0.75), theta=th, log_w=torch.tensor([1.1]))
    ref = B.ScaledProxyPairModel(LP.Kern("plain", dim=3), Zw, Zl, lambda X: X[..., 0], (0.3, 0.75), theta=th, log_c=1.1)
    Xt = torch.rand(20, 3, dtype=torch.double)
    assert torch.allclose(one.mean(Xt), ref.mean(Xt), atol=1e-10) and torch.allclose(one.cov(Xt), ref.cov(Xt), atol=1e-10)
    assert abs(float(one._nlp(th, torch.tensor([1.1], dtype=torch.double))) - float(ref._nlp(th, torch.tensor(1.1, dtype=torch.double)))) < 1e-9
    two = B2.WeightedProxyPairModel(LP.Kern("plain", dim=3), Zw, Zl, lambda X: X[..., :2], (torch.zeros(2), 0.75))
    z = torch.cat([th, torch.tensor([0.2, -0.4], dtype=torch.double)]).requires_grad_(True)
    (gr,) = torch.autograd.grad(two._nlp(z[:4], z[4:]), z)
    for i in range(len(z)):
        e = torch.zeros_like(z)
        e[i] = 1e-5
        with torch.no_grad():
            num = (two._nlp((z + e)[:4], (z + e)[4:]) - two._nlp((z - e)[:4], (z - e)[4:])) / 2e-5
        assert abs(num.item() - gr[i].item()) < 1e-5 * max(1.0, abs(num.item()))
    two.fit()
    assert two.w[0] > 2 * two.w[1] > 0  # the outcome that drives the answers gets the larger weight; weights stay positive


@pytest.mark.parametrize("name", sorted(B2.BASELINES2))
def test_round2_same_seed_identical_log_budgets_and_schema(name):
    a, b = (run(name, DEV, _mc(name=name), 6, 0) for _ in range(2))
    assert _strip(a) == _strip(b)
    c = a["counts"]
    assert c["N_O"] + c["N_D"] == 6  # the whole human budget is asked
    # the common simulation allowance; the matched-schedule arms decide themselves and may use fewer (never more)
    assert (10 <= c["N_S"] <= 13) if name.endswith("_sched") else c["N_S"] == 13
    assert sum(q["type"] == "O" for q in a["queries"]) == c["N_O"] and sum(q["type"] == "D" for q in a["queries"]) == c["N_D"]
    assert sum(q["type"] == "S" for q in a["queries"]) == c["N_S"]
    assert [cp["n_human"] for cp in a["checkpoints"]] == [3, 6]
    for cp in a["checkpoints"]:
        assert cp["regret"] >= -1e-9 and abs(a["u_opt"] - cp["U_rec"] - cp["regret"]) < 1e-12 and "hyper" in cp
    assert a["method"]["name"] == name and len(a["code_version"]) == 16 and "x_opt" in a and "refs" in a
    assert all(q["x1"] != q["x2"] for q in a["queries"] if q["type"] == "D")
    if name.endswith("_sched"):
        assert a["schedule"].startswith("S" * 10) and a["schedule"].count("S") == c["N_S"]
    if name.endswith("_simsfirst"):
        first = next(i for i, q in enumerate(a["queries"]) if q["type"] in "OD")
        assert first == 13 and not any(q["type"] == "S" for q in a["queries"][first:]) and a["engine"] == "v2"
        assert torch.allclose(torch.tensor([q["x"] for q in a["queries"][:13]]), sobol(13, 4, 0))


def test_sched_variants_keep_the_simulation_allowance():
    for name in ("residual_two_phase_lin_sched", "residual_two_phase_wlin_sched"):
        a = run(name, DEV, _mc(name=name), 6, 1)
        assert 10 <= a["counts"]["N_S"] <= 13 and a["counts"]["N_D"] == 6 and a["baseline_settings"]["sims"] == "matched"
        assert a["schedule"][:10] == "S" * 10 and a["schedule"].count("D") == 6
    w = run("residual_two_phase_wlin", DEV, _mc(name="residual_two_phase_wlin"), 6, 1)
    ws = w["checkpoints"][-1]["hyper"]["pref"]["proxy_weights"]
    assert len(ws) == 2 and all(v > 0 for v in ws) and w["schedule"] == "S" * 13 + "D" * 6 and not w["baseline_settings"]["proxy_uses_true_g"]


def test_pick_refine_phases():
    assert (B2.N_PICK, B2.PICK_RULE) == (20, "opt")  # the settings fixed in DEV_LEDGER entries 2b and 9
    eng = B2.PickRefine(DEV, _mc(name="mobo_pick_refine"), 6, 0, n_pick=3, pick_rule="mv")
    log = eng.run()
    S = [q for q in log["queries"] if q["type"] == "S"]
    Xs, Ys = torch.tensor([q["x"] for q in S]), torch.tensor([q["y"] for q in S])
    key = lambda x: tuple(round(v, 12) for v in x)  # noqa: E731
    front = {key(x.tolist()) for x in Xs[is_non_dominated(Ys)]}
    D = [q for q in log["queries"] if q["type"] == "D"]
    assert [q["how"] for q in D] == ["pick_mv"] * 3 + ["refine_mv"] * 3
    assert all(key(q["x1"]) in front and key(q["x2"]) in front for q in D[:3])
    assert not all(key(q["x1"]) in front and key(q["x2"]) in front for q in D[3:])  # refinement leaves the front
    c1, c2 = log["checkpoints"]
    assert c1["stage"] == "pick" and key(c1["x_rec"]) in front and c1["candidate_floor"] <= c1["regret"] + 1e-12 and c2["stage"] == "refine"
    assert log["counts"] == {"N_S": 13, "N_O": 0, "N_D": 6} and log["schedule"] == "S" * 13 + "D" * 6 and log["kind"] == "mobo_pick_refine"
    # identical stage 1 handed in (development shortcut) gives the identical run
    again = B2.PickRefine(DEV, _mc(name="mobo_pick_refine"), 6, 0, n_pick=3, pick_rule="mv", stage1=(Xs.double(), Ys.double())).run()
    assert [(q["x1"], q["x2"], q["label"]) for q in again["queries"] if q["type"] == "D"] == [(q["x1"], q["x2"], q["label"]) for q in D]
    opt = B2.PickRefine(DEV, _mc(name="mobo_pick_refine"), 6, 0, n_pick=3, pick_rule="opt", stage1=(Xs.double(), Ys.double())).run()
    assert [q["how"] for q in opt["queries"] if q["type"] == "D"][:3] == ["pick_opt"] * 3
    # one measured outcome: nothing to pick from, the whole budget goes to refinement
    one = run("mobo_pick_refine", M1, _mc(name="mobo_pick_refine"), 6, 0)
    assert one["counts"]["N_D"] == 6 and one["baseline_settings"]["n_pick"] == 0 and one["baseline_settings"]["n_front"] == 1


def test_bope_then_refine_stage1_is_bope_and_stage2_is_the_residual_engine():
    eng = B2.BopeRefine(DEV, _mc(name="bope_then_refine", beta=1.0), 6, 0, frac_outcome=0.5)
    log = eng.run()
    ref = run("bope", DEV, _mc(name="bope"), 6, 0)
    n1 = 10 + 3 + 1
    assert log["queries"][:n1] == ref["queries"][:n1] and log["checkpoints"][0]["regret"] == ref["checkpoints"][0]["regret"]
    assert log["counts"] == {"N_S": 13, "N_O": 3, "N_D": 3} and log["schedule"] == "S" * 10 + "OOSO" + "SS" + "DDD"
    assert log["checkpoints"][-1]["stage"] == 2 and log["checkpoints"][-1]["hyper"]["pref"]["proxy_scale"] > 0
    assert log["baseline_settings"]["proxy"] == "bope_ghat" and not log["baseline_settings"]["proxy_uses_true_g"]


def test_bope_then_pick_k30_and_challenger_arms():
    log = run("bope_then_pick_k30", DEV, _mc(name="bope_then_pick_k30"), 6, 0)
    F = torch.tensor(log["baseline_settings"]["candidates"])
    d = (F[:, None] - F[None]).abs().max(-1).values + 10 * torch.eye(len(F))
    assert len(F) == 30 and float(d.min()) >= 0.2 - 1e-12 and log["baseline_settings"]["pair_rule"] == "challenger"
    assert all(q["how"] == "challenger_finite" for q in log["queries"] if q["type"] == "D") and log["counts"]["N_D"] == 3
    r = run("random_then_pick_chal", DEV, _mc(name="random_then_pick_chal"), 6, 0)
    assert r["baseline_settings"]["pair_rule"] == "challenger" and all(x["rule"] == "challenger" for x in r["rounds"])


def test_schedule_arm_counts_only_asked_comparisons():
    a = run("mobo_then_pick_sched", DEV, _mc(name="mobo_then_pick_sched"), 6, 0)
    bs = a["baseline_settings"]
    assert a["counts"]["N_D"] == 6 == bs["comparisons_asked"] and bs["human_budget_unspent"] == 0 and a["counts"]["N_S"] == 13
    assert all(c["n_asked"] == c["n_human"] for c in a["checkpoints"])
    one = run("mobo_then_pick_sched", M1, _mc(name="mobo_then_pick_sched"), 6, 0)  # the front never has two designs
    bs = one["baseline_settings"]
    assert one["counts"]["N_D"] == 0 and bs["comparisons_asked"] == 0 and bs["human_budget_unspent"] == 6 and one["counts"]["N_S"] == 13
    assert [c["n_human"] for c in one["checkpoints"]] == [3, 6] and all(c["n_asked"] == 0 for c in one["checkpoints"])
