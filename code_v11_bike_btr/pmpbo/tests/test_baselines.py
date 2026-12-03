"""Tests for the additional baselines (methods/baselines.py, notes/21)."""
import math

import numpy as np
import pytest
import torch
from botorch.utils.multi_objective.pareto import is_non_dominated

from pmpbo import laplace as LP
from pmpbo.methods import REGISTRY, MethodConfig, run
from pmpbo.methods import baselines as B
from pmpbo.problems import sobol
from pmpbo.task import TaskConfig

DEV = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2, 3), lam=1.0)  # the development task
SCHEMA = {"task", "task_key", "method", "kind", "budget", "seed", "schedule", "u_opt", "noise_scale_s", "std_g", "c_a", "counts", "final",
          "checkpoints", "queries", "rounds", "action_split", "engine", "refs", "code_version", "outcome_ranges", "x_opt", "timing",
          "fit_failures", "fit_status", "versions"}
OLD = ["oracle", "bope", "pbo_eubo", "ours_two_phase", "ours_v2", "ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1",
       "ours_v2_offset", "ours_v2_twophase", "ours_v2_beta1_exacth"]


def _mc(**kw):
    return MethodConfig(checkpoint_every=3, num_restarts=2, raw_samples=32, mc_samples=16, rec_raw=64, rec_restarts=2, **kw)


def _check_common(log, budget, n_s):
    assert SCHEMA <= set(log), SCHEMA - set(log)
    assert [c["n_human"] for c in log["checkpoints"]] == list(range(3, budget + 1, 3))
    assert log["counts"]["N_S"] == n_s == sum(q["type"] == "S" for q in log["queries"])
    assert all(c["regret"] >= -1e-9 and np.isfinite(c["regret"]) for c in log["checkpoints"])
    assert log["final"]["regret"] == log["checkpoints"][-1]["regret"]
    assert len(log["x_opt"]) == 4 and len(log["code_version"]) == 16


def test_registry_keeps_every_existing_method_and_adds_new_names_only():
    assert all(k in REGISTRY for k in OLD)
    assert not (set(B.BASELINES) & set(OLD))
    assert all(REGISTRY[k] is v for k, v in B.BASELINES.items())
    from pmpbo.methods import bope, oracle

    assert REGISTRY["bope"] is bope.run and REGISTRY["oracle"] is oracle.run


def test_greedy_topk_respects_order_and_separation():
    X = sobol(2000, 3, 1)
    score = -(X - 0.5).pow(2).sum(-1)
    idx = B.greedy_topk(score, X, 8, 0.1)
    assert idx[0] == int(score.argmax()) and len(idx) == 8
    sel = X[idx]
    d = (sel[:, None] - sel[None]).abs().max(-1).values + 10 * torch.eye(8)
    assert float(d.min()) >= 0.1
    assert all(score[idx[i]] >= score[idx[i + 1]] for i in range(7))
    # every rejected design that scores better than the last accepted one is within the separation of an accepted one
    worse = score[idx[-1]]
    rej = [i for i in range(len(X)) if score[i] > worse and i not in idx]
    assert all(float((X[i] - sel).abs().max(-1).values.min()) < 0.1 for i in rej)


def test_scalarisations():
    Y = torch.tensor([[1.0, 1.0], [0.5, 0.5], [1.0, 0.0]])
    assert torch.allclose(B.p_linear(Y), torch.tensor([1.0, 0.5, 0.5]))
    c = B.p_chebyshev(Y)
    assert c[0] == 0 and c[1] > c[2]  # Chebyshev prefers the balanced profile, linear is indifferent


def test_finite_picker_asks_only_candidates_and_finds_a_good_one():
    torch.manual_seed(0)
    rng = np.random.default_rng(0)
    F = sobol(15, 3, 3)
    u = 6.0 * (-(F - torch.tensor([0.3, 0.7, 0.3])).pow(2).sum(-1))  # latent units (noise scale 1)
    pk = B.FinitePicker(3)
    pk.set_candidates(F)
    assert torch.equal(pk.recommend(), F[0])  # no duel yet: first candidate
    for _ in range(50):
        i, j = pk.next_pair()
        assert i != j
        first = rng.random() < 1 / (1 + math.exp(-float(u[i] - u[j])))
        pk.add(F[i], F[j]) if first else pk.add(F[j], F[i])
    rec = pk.recommend()
    k = int((F - rec).abs().sum(-1).argmin())
    assert float((F[k] - rec).abs().max()) == 0.0  # the recommendation is a candidate
    assert float(u.max() - u[k]) < 1.0  # within one noise scale of the best candidate
    assert pk.pm.k == 50 and pk.last["n_cand"] == 15
    one = B.FinitePicker(3)
    one.set_candidates(F[:1])
    assert one.next_pair() is None  # a single candidate: nothing to ask


def _proxy_duels(n=40, c_true=5.0, seed=0):
    g = torch.Generator().manual_seed(seed)
    A, Bm = torch.rand(n, 3, generator=g, dtype=torch.double), torch.rand(n, 3, generator=g, dtype=torch.double)
    proxy = lambda X: X[..., 0] - 0.5 * X[..., 1] ** 2  # noqa: E731
    f = lambda X: c_true * proxy(X) + 2.0 * torch.sin(4 * X[..., 2])  # noqa: E731
    first = torch.rand(n, generator=g, dtype=torch.double) < torch.sigmoid(f(A) - f(Bm))
    return torch.where(first[:, None], A, Bm), torch.where(first[:, None], Bm, A), proxy


def test_scaled_proxy_model_equals_fixed_prior_mean_model_and_has_exact_gradient():
    Zw, Zl, proxy = _proxy_duels()
    th = torch.tensor([math.log(3.0), math.log(0.5), math.log(0.8), math.log(0.6)])
    sp = B.ScaledProxyPairModel(LP.Kern("plain", dim=3), Zw, Zl, proxy, (0.0, 0.75), theta=th, log_c=math.log(2.5))
    ref = LP.PairModel(LP.Kern("plain", dim=3), Zw, Zl, theta=th, prior_mean=lambda X: 2.5 * proxy(X))
    Xt = torch.rand(30, 3, dtype=torch.double)
    assert torch.allclose(sp.mean(Xt), ref.mean(Xt), atol=1e-9) and torch.allclose(sp.cov(Xt), ref.cov(Xt), atol=1e-9)
    ref.mean_d = ref._mean_d()
    lc = torch.tensor(math.log(2.5), dtype=torch.double)
    # same evidence as the reviewed model at equal parameters (the scale prior term is zero at log c = loc only; subtract it)
    pen = 0.5 * ((lc - 0.0) / 0.75) ** 2
    assert abs(float(sp._nlp(th.double(), lc) - pen) - float(ref.neg_log_post(th.double()))) < 1e-8
    z = torch.cat([th.double(), lc[None]]).requires_grad_(True)
    (g,) = torch.autograd.grad(sp._nlp(z[:-1], z[-1]), z)
    for i in range(len(z)):
        e = torch.zeros_like(z)
        e[i] = 1e-5
        with torch.no_grad():
            num = (sp._nlp((z + e)[:-1], (z + e)[-1]) - sp._nlp((z - e)[:-1], (z - e)[-1])) / 2e-5
        assert abs(num.item() - g[i].item()) < 1e-5 * max(1.0, abs(num.item()))


def test_scaled_proxy_model_learns_the_scale_and_scales_a_misleading_proxy_down():
    Zw, Zl, proxy = _proxy_duels(n=80, c_true=5.0)
    LP.FIT_STATUS.clear()
    sp = B.ScaledProxyPairModel(LP.Kern("plain", dim=3), Zw, Zl, proxy, (0.0, 0.75)).fit()
    assert 2.0 < sp.c < 12.0, sp.c  # true scale 5, prior median 1
    assert not any(k == "exception" for k in LP.FIT_STATUS)
    bad = B.ScaledProxyPairModel(LP.Kern("plain", dim=3), Zw, Zl, lambda X: -proxy(X), (0.0, 0.75)).fit()  # proxy with the wrong sign
    # the residual GP can absorb a wrong proxy, so the evidence only moves c below its prior median (1); it does not remove it
    assert bad.c < 1.0 < sp.c, (bad.c, sp.c)
    empty = B.ScaledProxyPairModel(LP.Kern("plain", dim=3), Zw[:0], Zl[:0], proxy, (1.0, 0.75))
    Xt = torch.rand(5, 3, dtype=torch.double)
    assert torch.allclose(empty.mean(Xt), math.e * proxy(Xt))  # no duel: the recommendation is the proxy's optimum


@pytest.mark.parametrize("name,mult", [("mobo_then_pick", 1), ("mobo_then_pick_sched", 1), ("mobo_then_pick_gen", 4), ("random_then_pick", 1)])
def test_then_pick_budgets_candidates_and_schema(name, mult):
    budget = 6
    log = run(name, DEV, _mc(name=name), budget, 0)
    n_s = mult * (2 * 5 + budget // 2)
    _check_common(log, budget, n_s)
    assert log["counts"]["N_O"] == 0 and log["counts"]["N_D"] == budget and log["method"]["beta"] == 1.0
    S = [q for q in log["queries"] if q["type"] == "S"]
    Xs, Ys = torch.tensor([q["x"] for q in S]), torch.tensor([q["y"] for q in S])
    assert torch.allclose(Xs[: 10 * mult if "mobo" in name else n_s], sobol(10 * mult if "mobo" in name else n_s, 4, 0))
    cand = Xs[is_non_dominated(Ys)] if "mobo" in name else Xs
    key = lambda x: tuple(round(v, 12) for v in x)  # noqa: E731
    cs = {key(x.tolist()) for x in cand}
    if name != "mobo_then_pick_sched":  # fixed candidate set: every compared and every recommended design is a candidate
        assert all(key(q["x1"]) in cs and key(q["x2"]) in cs for q in log["queries"] if q["type"] == "D")
        first_d = next(i for i, q in enumerate(log["queries"]) if q["type"] == "D")
        assert all(q["type"] == "D" for q in log["queries"][first_d:])  # all simulations precede the first comparison
    else:  # common schedule: 2(D+1) simulations before the first comparison, then one after every second comparison
        assert log["schedule"] == "S" * 10 + "DDS" * 3
    assert key(log["final"]["x_rec"]) in cs
    assert all(q["x1"] != q["x2"] for q in log["queries"] if q["type"] == "D")
    assert all(-1e-9 <= c["candidate_floor"] <= c["regret"] + 1e-12 for c in log["checkpoints"])  # nobody beats the best candidate
    if "mobo" in name:
        assert any(q["how"] == "qLogNEHVI" for q in S) and log["baseline_settings"].get("acq_failures", 0) == 0


def test_fixed_weight_mobo_asks_nobody_and_reports_a_flat_reference():
    log = run("fixed_weight_mobo", DEV, _mc(name="fixed_weight_mobo"), 6, 0)
    _check_common(log, 6, 13)
    assert log["counts"]["N_D"] == 0 and log["counts"]["N_O"] == 0 and not any(q["type"] in "OD" for q in log["queries"])
    assert len({c["regret"] for c in log["checkpoints"]}) == 1
    S = [q for q in log["queries"] if q["type"] == "S"]
    Ys = torch.tensor([q["y"] for q in S])
    assert S[int(B.p_chebyshev(Ys).argmax())]["x"] == log["final"]["x_rec"]


def test_residual_two_phase_phases_scale_and_true_g_flag():
    budget = 6
    for name in ("residual_two_phase_lin", "residual_two_phase_trueg", "residual_two_phase_lin_eubo"):
        log = run(name, DEV, _mc(name=name), budget, 1)
        _check_common(log, budget, 13)
        assert log["schedule"] == "S" * 13 + "D" * budget and log["counts"]["N_O"] == 0
        bs = log["baseline_settings"]
        assert bs["proxy_uses_true_g"] == (name == "residual_two_phase_trueg") and bs["n_explore"] == 10 and bs["proxy_scale_final"] > 0
        assert log["method"]["select"] == ("eubo" if name.endswith("eubo") else "mv") and log["method"]["beta"] == 1.0
        assert "proxy_scale" in log["checkpoints"][-1]["hyper"]["pref"]
        hows = [q["how"] for q in log["queries"] if q["type"] == "S"]
        assert hows == ["sobol_explore"] * 10 + ["qLogNEI_proxy"] * 3


def test_bope_then_pick_stage1_is_bope_and_stage2_screens_k_separated_candidates():
    budget = 6
    log = run("bope_then_pick_k10", DEV, _mc(name="bope_then_pick_k10"), budget, 0)
    ref = run("bope", DEV, _mc(name="bope"), budget, 0)
    _check_common(log, budget, 13)
    assert log["counts"] == {"N_S": 13, "N_O": 3, "N_D": 3} and ref["counts"]["N_S"] == 13  # same simulations, same human budget
    n1 = 10 + 3 + 1  # initial simulations, 3 outcome comparisons, 1 simulation: identical to BOPE query by query
    strip = lambda q: {k: v for k, v in q.items()}  # noqa: E731
    assert [strip(q) for q in log["queries"][:n1]] == [strip(q) for q in ref["queries"][:n1]]
    assert log["checkpoints"][0]["regret"] == ref["checkpoints"][0]["regret"]
    F = torch.tensor(log["baseline_settings"]["candidates"])
    assert len(F) == B.TOPK
    d = (F[:, None] - F[None]).abs().max(-1).values + 10 * torch.eye(len(F))
    assert float(d.min()) >= B.TOPK_SEP - 1e-12
    key = lambda x: tuple(round(v, 12) for v in x)  # noqa: E731
    cs = {key(x.tolist()) for x in F}
    D = [q for q in log["queries"] if q["type"] == "D"]
    assert len(D) == 3 and all(key(q["x1"]) in cs and key(q["x2"]) in cs for q in D)
    assert key(log["final"]["x_rec"]) in cs
    assert log["schedule"].endswith("DDD") and log["schedule"].count("S") == 13
    c2 = log["checkpoints"][-1]
    assert c2["stage"] == 2 and abs(c2["candidate_floor"] - min(log["baseline_settings"]["candidate_regret"])) < 1e-12 and c2["candidate_floor"] <= c2["regret"]


def test_many_objective_stage1_uses_parego_and_single_objective_front_is_one_design():
    r = B.ThenPick("mobo", True, "upfront", TaskConfig(problem="RE61", g="priority", a="bump", a_coords=(0, 1, 2), lam=2.38), _mc(name="x"), 6, 0)
    r.start()
    r.add_sims(sobol(12, r.D, 0), "sobol_init")
    X, how = r.acquire(4)
    assert r.m == 5 and how == "qLogNParEGO" and X.shape == (4, 3) and r.settings.get("acq_failures", 0) == 0
    assert float(torch.cdist(X, X).add(torch.eye(4)).min()) > 1e-6  # four different designs (fresh weights, pending points)
    log = run("mobo_then_pick", TaskConfig(problem="RE21", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=1.82), _mc(name="mobo_then_pick"), 6, 0)
    assert log["counts"]["N_D"] == 0 and log["counts"]["N_S"] == 13 and [c["n_human"] for c in log["checkpoints"]] == [3, 6]
    assert log["checkpoints"][-1]["n_candidates"] == 1 and any(q["how"] == "qLogNEI" for q in log["queries"])


def _strip(log):
    import copy

    log = copy.deepcopy(log)
    log.pop("timing")
    for c in log["checkpoints"]:
        c.pop("wall_s")
    return log


@pytest.mark.parametrize("name", sorted(B.BASELINES))
def test_same_seed_gives_identical_log_and_human_budget(name):
    a, b = (run(name, DEV, _mc(name=name), 6, 0) for _ in range(2))
    assert _strip(a) == _strip(b)
    c = a["counts"]
    assert c["N_O"] + c["N_D"] == (0 if name.startswith("fixed_weight") else 6)
    assert sum(q["type"] == "O" for q in a["queries"]) == c["N_O"] and sum(q["type"] == "D" for q in a["queries"]) == c["N_D"]
    assert c["N_S"] == (4 if name.endswith("_gen") else 1) * 13
    assert [cp["n_human"] for cp in a["checkpoints"]] == [3, 6]
    for cp in a["checkpoints"]:
        assert cp["regret"] >= -1e-9 and abs(a["u_opt"] - cp["U_rec"] - cp["regret"]) < 1e-12
    assert a["method"]["name"] == name and a["engine"] == "baselines" and "baseline_settings" in a
