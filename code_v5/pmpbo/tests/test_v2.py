"""Tests for the v2 additions: Laplace duel model, selection rules, noise rule, lifted problems."""
import math
from dataclasses import replace

import numpy as np
import pytest
import torch

from pmpbo import laplace as LP
from pmpbo import models as M
from pmpbo.methods import MethodConfig, run
from pmpbo.methods.v2 import eubo_matrix, max_var_pair, pair_var, plausible_set
from pmpbo.scoring import Scorer, get_optimum
from pmpbo.task import Task, TaskConfig


def _duels(n=25, dim=3, seed=0, scale=4.0):
    g = torch.Generator().manual_seed(seed)
    A, B = torch.rand(n, dim, generator=g, dtype=torch.double), torch.rand(n, dim, generator=g, dtype=torch.double)
    f = lambda X: scale * torch.sin(3 * X[:, 0]) + scale * X[:, 1] ** 2  # noqa: E731
    first = torch.rand(n, generator=g, dtype=torch.double) < torch.sigmoid(f(A) - f(B))
    return torch.where(first[:, None], A, B), torch.where(first[:, None], B, A)


def test_laplace_matches_botorch_pairwise_gp_at_equal_hyperparameters():
    Zw, Zl = _duels()
    pm = LP.PairModel(LP.Kern("plain", dim=3), Zw, Zl, theta=torch.tensor([math.log(3.0), math.log(0.5), math.log(0.8), math.log(1.5)]))
    X = torch.cat([Zw, Zl])
    comps = torch.stack([torch.arange(25), torch.arange(25) + 25], -1)
    k = M.make_kernel(3)
    k.outputscale = 3.0
    k.base_kernel.lengthscale = torch.tensor([0.5, 0.8, 1.5])
    ref = M.fit_pairwise(X, comps, covar_module=k, refit=False)
    Xt = torch.rand(40, 3, dtype=torch.double)
    with torch.no_grad():
        mu_ref, mu = M.pairwise_mean(ref, Xt), pm.mean(Xt)
        cov_ref = ref.posterior(Xt).mvn.covariance_matrix
    # utilities are identified up to a constant only through differences; both have a zero-mean prior so they agree directly
    assert torch.allclose(mu, mu_ref, atol=2e-3)
    assert torch.allclose(pm.cov(Xt), cov_ref, atol=2e-2)
    assert torch.allclose(pm.var(Xt), torch.diagonal(pm.cov(Xt)).clamp_min(0), atol=1e-9)
    assert torch.allclose(pm.diff_var(Xt[:5], Xt[5:10]), torch.diagonal(pair_var(pm.cov(Xt[:10]))[:5, 5:]), atol=1e-9)


def test_evidence_gradient_is_exact_and_fit_converges_without_line_search_failures():
    Zw, Zl = _duels(scale=30.0)  # nearly noise-free answers: the case in which the pilot's fits ended "ABNORMAL"
    pm = LP.PairModel(LP.Kern("plain", dim=3), Zw, Zl)
    pm.mean_d = pm._mean_d()
    th = pm.kern.default_theta().clone().requires_grad_(True)
    (g,) = torch.autograd.grad(pm.neg_log_post(th), th)
    for i in range(len(th)):
        e = torch.zeros_like(th)
        e[i] = 1e-5
        with torch.no_grad():
            num = (pm.neg_log_post(th + e) - pm.neg_log_post(th - e)) / 2e-5
        assert abs(num.item() - g[i].item()) < 1e-5 * max(1.0, abs(num.item()))
    LP.FIT_STATUS.clear()
    pm.fit()
    assert not any(k.startswith("not_converged") or k == "exception" for k in LP.FIT_STATUS), LP.FIT_STATUS
    lo, hi = LP.S2_BOUNDS
    assert lo < pm.theta[0].item() < hi - 1e-3  # the amplitude stays interior (proper prior), not at a box edge


def test_joint_kernel_components_add_up_and_offset_mean():
    m, D = 2, 3
    kern = LP.Kern("joint", m=m, D=D)
    th = kern.default_theta()
    g = torch.Generator().manual_seed(1)
    Y, X = torch.rand(6, m, generator=g, dtype=torch.double), torch.rand(6, D, generator=g, dtype=torch.double)
    Zo, Zd = M.aug_outcome(Y, D), M.aug_design(Y, X)
    assert torch.allclose(kern(th, Zd, Zd), kern(th, Zd, Zd, "y") + kern(th, Zd, Zd, "a"))
    assert torch.allclose(kern(th, Zo, Zd), kern(th, Zd, Zd, "y"))  # outcome points (s = 0) only see the g part
    assert torch.allclose(kern.diag(th, Zd), torch.diagonal(kern(th, Zd, Zd)))
    pm = LP.PairModel(kern, torch.cat([Zo[:3], Zd[:3]]), torch.cat([Zo[3:], Zd[3:]]))
    assert torch.allclose(pm.mean(Zd), pm.mean(Zd, "y") + pm.mean(Zd, "a"))
    assert torch.allclose(pm.cross_cov(Zd, Zd, "y") + pm.cross_cov(Zd, Zd, "a"), pm.cov(Zd), atol=1e-9)
    # offset: with no data the mean is the prior mean; a consistent duel moves the difference towards the winner
    off = lambda Z: 5.0 * Z[..., 0]  # noqa: E731
    p0 = LP.PairModel(LP.Kern("plain", dim=D), X[:0], X[:0], prior_mean=off)
    assert torch.allclose(p0.mean(X), off(X))
    p1 = LP.PairModel(LP.Kern("plain", dim=D), X[:1], X[1:2], prior_mean=off)
    assert (p1.mean(X[:1]) - p1.mean(X[1:2])).item() > (off(X[:1]) - off(X[1:2])).item()


def test_plausible_set_and_max_variance_pair():
    mu = torch.tensor([0.0, 1.0, 3.0, 2.9, -5.0])
    cov = torch.diag(torch.tensor([0.01, 0.01, 0.04, 1.0, 9.0]))
    vt = pair_var(cov)
    assert torch.allclose(vt[3, 4], torch.tensor(10.0)) and vt[2, 2] == 0
    mask, ihat, it = plausible_set(mu, vt, torch.zeros(5), beta=2.0)
    assert ihat == 2 and it == 3
    # candidate 0: 0 - 3 + 2*sqrt(.05) < 0 -> eliminated; 3: plausible; 4: -8 + 2*sqrt(9.04) < 0 -> eliminated
    assert mask.tolist() == [False, False, True, True, False]
    i, j, v = max_var_pair(vt, mask)
    assert {i, j} == {2, 3} and abs(v - 1.04) < 1e-12
    # a wider band or simulation uncertainty keeps more candidates; the max-variance pair is then the most uncertain pair
    mask2, _, _ = plausible_set(mu, vt, torch.zeros(5), beta=3.0)
    assert mask2.tolist() == [False, False, True, True, True]
    assert set(max_var_pair(vt, mask2)[:2]) == {3, 4}
    mask3, _, _ = plausible_set(mu, vt, torch.tensor([0.0, 4.0, 0.0, 0.0, 0.0]), beta=2.0)
    assert mask3[1]
    # the set never has fewer than two members
    m4, ih, it4 = plausible_set(torch.tensor([10.0, 0.0, 1.0]), pair_var(1e-6 * torch.eye(3)), torch.zeros(3), 1.0)
    assert m4.sum() == 2 and m4[ih] and m4[it4] and it4 == 2
    # 'allowed' restricts the pairs
    allowed = torch.zeros(5, 5, dtype=torch.bool)
    allowed[0, 1] = allowed[1, 0] = True
    assert set(max_var_pair(vt, torch.ones(5, dtype=torch.bool), allowed)[:2]) == {0, 1}


def test_eubo_matrix_matches_monte_carlo():
    mu = torch.tensor([0.3, -0.2, 1.0], dtype=torch.double)
    L = torch.tensor([[1.0, 0, 0], [0.5, 0.8, 0], [-0.3, 0.2, 0.5]], dtype=torch.double)
    cov = L @ L.T
    E = eubo_matrix(mu, pair_var(cov))
    f = mu + torch.randn(400000, 3, dtype=torch.double, generator=torch.Generator().manual_seed(0)) @ L.T
    for i, j in ((0, 1), (0, 2), (1, 2)):
        assert abs(E[i, j].item() - torch.maximum(f[:, i], f[:, j]).mean().item()) < 1e-2
    assert torch.isinf(E[0, 0])


def test_noise_rule_v2_and_pilot():
    t3, t2 = Task(TaskConfig()), Task(TaskConfig(target_err=0.2))
    assert TaskConfig().target_err == 0.3
    assert abs(t2.s - 0.00843) < 1e-4  # the pilot's scale is reproduced by the robustness setting
    assert t3.s > t2.s
    from pmpbo.problems import sobol
    from pmpbo.task import STATS_N, STATS_SEED

    with torch.no_grad():
        gh = t3.g(t3.h(sobol(STATS_N, 4, STATS_SEED)))
    top = gh.sort(descending=True).values[: STATS_N // 10]
    i, j = torch.triu_indices(len(top), len(top), 1)
    assert abs(torch.sigmoid(-(top[i] - top[j]).abs() / t3.s).mean().item() - 0.3) < 1e-3
    # the same simulated person for every lambda, padding and lift
    for kw in (dict(lam=0.0), dict(pad_d=9), dict(lift_d=9)):
        assert Task(TaskConfig(**kw)).s == t3.s


def test_lift_matrix_and_lifted_task():
    for d in (4, 7, 20):
        A = Task._lift_matrix(4, d, 0)
        assert A.shape == (4, d) and torch.allclose(A.sum(1), torch.ones(4, dtype=torch.double)) and (A >= 0).all()
        assert ((A > 0).sum(0) == 1).all()  # disjoint supports: every variable feeds exactly one native variable
        assert torch.linalg.matrix_rank(A) == 4
        sizes = (A > 0).sum(1)
        assert sizes.max() - sizes.min() <= 1
    assert torch.equal(Task._lift_matrix(4, 4, 0), torch.eye(4, dtype=torch.double))
    nat, lif = Task(TaskConfig()), Task(TaskConfig(lift_d=9))
    X = torch.rand(5, 9, dtype=torch.double)
    assert torch.allclose(lif.h(X), nat.h(X @ lif.A.T))  # outcomes depend on all variables through A x
    assert torch.allclose(lif.a(X), nat.a(X[:, :4]))  # a depends on the first d0 variables only
    Xp = X.clone()
    Xp[:, 8] += 0.3
    assert not torch.allclose(lif.h(Xp.clamp(0, 1)), lif.h(X))
    z = torch.rand(3, 4, dtype=torch.double)
    grp = (lif.A > 0).double().argmax(0)
    assert torch.allclose(lif.U(z[:, grp]), nat.U(z))  # the lift is onto: every native point is reproduced
    assert TaskConfig(lift_d=9).key() != TaskConfig().key() and TaskConfig(lift_d=9).short() != TaskConfig(pad_d=9).short()


def test_lifted_optimum_bounds():
    for lam in (0.0, 1.0):
        cfg = TaskConfig(lift_d=6, lam=lam)
        o = get_optimum(Task(cfg))
        assert o["u_opt"] >= o["u_native"] - 1e-9 and o["u_opt"] <= o["u_upper"] + 1e-6
        if lam == 0.0:
            assert abs(o["u_opt"] - o["u_native"]) < 1e-6  # onto lift, no unmeasured part: same optimum as the native task
    sc = Scorer(Task(TaskConfig(lift_d=6)))
    assert abs(sc.regret(sc.x_opt)) < 1e-9


FAST = dict(checkpoint_every=3, rec_raw=64, rec_restarts=2, n_cand=32, n_local=8, h_samples=4)


@pytest.mark.parametrize("method,kw", [("ours_v2", {}), ("ours_v2", dict(lift_d=6)), ("ours_v2_maxsd", {}), ("ours_v2_opt", {}), ("ours_v2_eubo", {}),
                                       ("ours_v2_hyp", {}), ("ours_v2_hrel", dict(pad_d=6)), ("sim_design_composite_v2", {}), ("pbo_v2", {})])
def test_v2_budget_accounting_and_logs(method, kw):
    L = run(method, TaskConfig(**kw), MethodConfig(name=method, **FAST), 6, 0)
    c, D = L["counts"], kw.get("lift_d") or kw.get("pad_d") or 4
    assert c["N_O"] + c["N_D"] == 6  # identical human budget
    if method == "pbo_v2":
        assert c["N_S"] == 0 and c["N_O"] == 0
    else:
        assert 2 * (D + 1) <= c["N_S"] <= 2 * (D + 1) + 3  # never more simulations than the fixed schedule
    if method == "sim_design_composite_v2":
        assert c["N_O"] == 0
    assert L["action_split"] == {"S": c["N_S"] - (0 if method == "pbo_v2" else 2 * (D + 1)), "O": c["N_O"], "D": c["N_D"]}
    assert len(L["rounds"]) == sum(L["action_split"].values())
    assert [cp["n_human"] for cp in L["checkpoints"]] == [3, 6]
    for k in ("task", "method", "kind", "budget", "seed", "schedule", "u_opt", "noise_scale_s", "counts", "final", "checkpoints", "queries", "timing", "fit_failures", "fit_status", "versions"):
        assert k in L  # pilot schema is kept
    assert all(cp["regret"] >= -1e-9 for cp in L["checkpoints"])
    assert run(method, TaskConfig(**kw), MethodConfig(name=method, **FAST), 6, 0)["queries"] == L["queries"]  # deterministic


@pytest.mark.parametrize("method", ["ours_v2_twophase", "ours_v2_interleaved", "ours_v2_offset"])
def test_v2_fixed_schedules(method):
    L = run(method, TaskConfig(), MethodConfig(name=method, **FAST), 6, 1)
    assert L["counts"] == {"N_S": 13, "N_O": 3, "N_D": 3}
    hum = "".join(a for a in L["schedule"] if a != "S")
    assert hum == ("ODODOD" if method == "ours_v2_interleaved" else "OOODDD")


def test_hypothetical_outcome_pairs_are_non_dominated():
    L = run("ours_v2_hyp", TaskConfig(), MethodConfig(name="ours_v2_hyp", **FAST), 8, 0)
    qs = [q for q in L["queries"] if q["type"] == "O" and q["how"].endswith("_hyp")]
    for q in qs:
        y1, y2 = np.array(q["y1"]), np.array(q["y2"])
        assert not (y1 >= y2).all() and not (y2 >= y1).all()


# ------------------------------------------------------------------ fixes from the code review (notes/12)
def test_outputscale_prior_has_no_cliff_and_large_latent_scales_fit():
    k = M.make_kernel(3)
    lp = [k.outputscale_prior.log_prob(torch.tensor(v, dtype=torch.double)).item() for v in (0.01, 1.0, 99.0, 101.0, 150.0, 5000.0)]
    assert all(np.isfinite(lp)) and abs(lp[2] - lp[3]) < 0.1 and lp[4] > lp[3] - 2  # the pilot's box fell by ~1e7 between 100 and 150
    Zw, Zl = _duels(n=40, scale=40.0)  # latent sd far above the pilot's cap of 10
    comps = torch.stack([torch.arange(40), torch.arange(40) + 40], -1)
    M.FIT_FAILURES.clear()
    M.FIT_FAILURES["count"] = 0
    m = M.fit_pairwise(torch.cat([Zw, Zl]), comps)
    assert M.FIT_FAILURES["count"] == 0 and not any("ABNORMAL" in k_ for k_ in M.FIT_FAILURES)
    assert 1e-3 < m.covar_module.outputscale.item() < 1e4 - 1


def test_near_duplicate_pairs_do_not_crash():
    from pmpbo.methods.core import Engine

    e = Engine("pbo_eubo", TaskConfig(), MethodConfig(name="pbo_eubo"), 4, 0)
    x = torch.rand(4, dtype=torch.double)
    X2 = e._separate(torch.stack([x, x + 2e-5]))
    assert (X2[0] - X2[1]).norm() >= e.MIN_PAIR_DIST and torch.equal(X2[0], x)
    far = torch.rand(2, 4, dtype=torch.double)
    assert torch.equal(e._separate(far), far)
    # PairwiseGP merges the two sides of a duel closer than 1e-4 and raises; fit_pairwise must fall back to the previous model
    X = torch.rand(6, 4, dtype=torch.double)
    comps = torch.tensor([[0, 1], [2, 3], [4, 5]])
    prev = M.fit_pairwise(X, comps)
    Xbad = torch.cat([X, x[None], (x + 2e-5)[None]])
    M.FIT_FAILURES.clear()
    M.FIT_FAILURES["count"] = 0
    out = M.fit_pairwise(Xbad, torch.cat([comps, torch.tensor([[6, 7]])]), prev=prev)
    assert out is prev and M.FIT_FAILURES.get("kept_previous_model") == 1
    # v2 selection never proposes a (near-)duplicate pair
    V = pair_var(torch.eye(3, dtype=torch.double))
    allowed = torch.ones(3, 3, dtype=torch.bool)
    allowed[0, 1] = allowed[1, 0] = False
    assert set(max_var_pair(V + torch.tensor([[0, 5, 0], [5, 0, 0], [0, 0, 0.0]]), torch.ones(3, dtype=torch.bool), allowed)[:2]) != {0, 1}


def test_failure_record_and_summaries_do_not_mix_tasks(tmp_path, monkeypatch, capsys):
    import json
    import sys
    from pathlib import Path

    import pmpbo.methods as PM
    from pmpbo.run import run_one

    base = dict(method="pbo_v2", budget=6, checkpoint_every=3, out=str(tmp_path))
    run_one({**base, "seed": 0})
    run_one({**base, "seed": 1})
    run_one({**base, "seed": 0, "pad_d": 6})

    def boom(*a, **k):
        raise FloatingPointError("PairwiseGP MAP is not finite")

    monkeypatch.setitem(PM.REGISTRY, "pbo_v2_opt", boom)
    with pytest.raises(FloatingPointError):
        run_one({**base, "method": "pbo_v2_opt", "seed": 1})
    rec = list(tmp_path.glob("*.failed"))
    assert len(rec) == 1 and "MAP is not finite" in json.load(open(rec[0]))["error"]
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
    import summarize

    summarize.main(str(tmp_path))
    out = capsys.readouterr().out
    assert out.count("## task:") == 2 and "1 failure records" in out  # native and padded are reported separately
    assert "pbo_v2 | 2 (0–1)" in out and "pbo_v2 | 1 (0–0)" in out
    assert len(list(tmp_path.glob("*.json"))) == 3


def test_reference_numbers_and_interior_optimum_task():
    r = Scorer(Task(TaskConfig())).refs
    assert abs(r["bope_floor"] - 0.0948) < 1e-3 and abs(r["best_corner_regret"] - 0.0249) < 1e-3 and r["best_corner_exact"]
    assert Scorer(Task(TaskConfig(lam=0.0))).refs["bope_floor"] < 1e-9
    assert Scorer(Task(TaskConfig(pad_d=9))).refs["best_corner_regret"] == pytest.approx(r["best_corner_regret"])
    t = Task(TaskConfig(a="bump", a_coords=(0, 1)))
    assert t.m == 2  # h keeps the held-back split; only a changes
    X = torch.rand(64, 4, dtype=torch.double)
    c = torch.tensor([0.3, 0.7, 0.9, 0.1], dtype=torch.double)
    assert (t.a(c[None]) >= t.a(X)).all() and t.a(c[None]).item() == pytest.approx(0.0)
    X2 = X.clone()
    X2[:, 2:] = torch.rand(64, 2, dtype=torch.double)
    assert torch.allclose(t.a(X), t.a(X2))  # depends on d_a = 2 coordinates only


def test_audit_fields_in_logs():
    for method in ("ours_v2_beta1", "pbo_eubo"):
        L = run(method, TaskConfig(), MethodConfig(name=method, **FAST, n_init_comp=2, num_restarts=2, raw_samples=16), 6, 0)
        assert len(L["code_version"]) == 16 and len(L["x_opt"]) == 4 and len(L["outcome_ranges"]["lo"]) == 3
        for cp in L["checkpoints"]:
            h = cp["hyper"]
            e = h["pref"] if method == "ours_v2_beta1" else h["design"]
            assert e["outputscale"] > 0 and all(v > 0 for v in (e.get("ls_a") or e["lengthscale"]))
