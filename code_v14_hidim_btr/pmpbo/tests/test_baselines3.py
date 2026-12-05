"""Tests for the round-3 baselines (methods/baselines3.py; notes/21 round 3). Method runs: RE37 only."""
import copy
import math

import pytest
import torch

from pmpbo import laplace as LP
from pmpbo.methods import REGISTRY, MethodConfig, run
from pmpbo.methods import baselines3 as B3
from pmpbo.task import TaskConfig

L10 = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=3.14, lift_d=10)  # lifted RE37 (small d for speed)


def _mc(**kw):
    return MethodConfig(checkpoint_every=3, num_restarts=2, raw_samples=32, mc_samples=16, rec_raw=64, rec_restarts=2, pref_samples=2,
                        n_chal=4, chal_raw=32, opt_restarts=2, opt_maxiter=20, n_cand=64, n_local=16, **kw)


def _strip(log):
    log = copy.deepcopy(log)
    log.pop("timing")
    log.get("baseline_settings", {}).pop("stage1_timing", None)
    for c in log["checkpoints"]:
        c.pop("wall_s")
    return log


def _data(n=30, seed=0):
    g = torch.Generator().manual_seed(seed)
    A, Bm = torch.rand(n, 5, generator=g, dtype=torch.double), torch.rand(n, 5, generator=g, dtype=torch.double)  # 3 design columns + 2 features
    f = lambda Z: 9.0 * Z[..., 3] + 1.0 * Z[..., 4] + 2.0 * torch.sin(4 * Z[..., 0])  # noqa: E731
    first = torch.rand(n, generator=g, dtype=torch.double) < torch.sigmoid(f(A) - f(Bm))
    return torch.where(first[:, None], A, Bm), torch.where(first[:, None], Bm, A)


def test_lin_proxy_kernel_is_rbf_plus_linear_and_model_is_consistent():
    Zw, Zl = _data()
    scale = torch.tensor([1.5, 0.7], dtype=torch.double)
    kern = B3.LinProxyKern(3, scale)
    th = torch.tensor([math.log(3.0), math.log(0.5), math.log(0.8), math.log(0.6), math.log(2.0)], dtype=torch.double)
    ref = LP.Kern("plain", dim=3)
    K = kern(th, Zw, Zl)
    lin = 2.0 * (Zw[:, 3:] * scale) @ (Zl[:, 3:] * scale).T
    assert torch.allclose(K, ref(th[:4], Zw[:, :3], Zl[:, :3]) + lin, atol=1e-12)
    assert torch.allclose(kern.diag(th, Zw), torch.diagonal(kern(th, Zw, Zw)), atol=1e-12)
    assert torch.allclose(kern.rowwise(th, Zw, Zl), torch.diagonal(K), atol=1e-12)
    assert len(kern.default_theta()) == len(kern.bounds()) == kern.n_par == 5 and torch.isfinite(kern.log_prior(th))
    pm = B3.ProxyPairModel(kern, Zw, Zl, theta=th, prior_mean=lambda Z: 2.0 * (Z[..., 3:] * scale).sum(-1))
    Zt = torch.rand(12, 5, dtype=torch.double)
    cov = pm.cov(Zt)
    dv = pm.diff_var(Zt[:6], Zt[6:])
    assert torch.allclose(dv, torch.stack([cov[i, i] + cov[6 + i, 6 + i] - 2 * cov[i, 6 + i] for i in range(6)]).clamp_min(0), atol=1e-9)
    assert torch.allclose(pm.var(Zt), torch.diagonal(cov).clamp_min(0), atol=1e-9)
    # exact evidence gradient for the extra parameter as well
    pm.mean_d = pm._mean_d()
    z = th.clone().requires_grad_(True)
    (g,) = torch.autograd.grad(pm.neg_log_post(z), z)
    for i in range(len(z)):
        e = torch.zeros_like(z)
        e[i] = 1e-5
        with torch.no_grad():
            num = (pm.neg_log_post(z + e) - pm.neg_log_post(z - e)) / 2e-5
        assert abs(num.item() - g[i].item()) < 1e-5 * max(1.0, abs(num.item()))
    # the proxy's uncertainty is part of the posterior variance: two designs that differ only in the proxy features are
    # NOT known to differ with certainty before data, and less uncertain after data
    a, b = torch.tensor([[0.5, 0.5, 0.5, 0.9, 0.2]], dtype=torch.double), torch.tensor([[0.5, 0.5, 0.5, 0.1, 0.2]], dtype=torch.double)
    empty = B3.ProxyPairModel(kern, Zw[:0], Zl[:0], theta=th, prior_mean=None)
    assert float(empty.diff_var(a, b)) > 1.0 > 0.0 and float(pm.diff_var(a, b)) < float(empty.diff_var(a, b))
    LP.FIT_STATUS.clear()
    pm.fit()
    assert "exception" not in LP.FIT_STATUS


@pytest.mark.parametrize("name", sorted(B3.BASELINES3))
def test_round3_arms_on_lifted_re37(name):
    a, b = (run(name, L10, _mc(name=name), 6, 0) for _ in range(2))
    assert _strip(a) == _strip(b)
    c, bs = a["counts"], a["baseline_settings"]
    assert c["N_O"] + c["N_D"] == 6 and c["N_S"] == 2 * 11 + 3 and c["N_O"] == (1 if name.startswith("bope") else 0)
    assert [cp["n_human"] for cp in a["checkpoints"]] == [3, 6] and all(cp["regret"] >= -1e-9 for cp in a["checkpoints"])
    assert bs["known_S"] == name.endswith("_knownS") and bs["proxy_uses_true_g"] == ("trueg" in name) and bs["weights"] == "point_estimate"
    h = a["checkpoints"][-1]["hyper"]["pref"]
    assert h["residual_dims"] == ([0, 1, 2] if name.endswith("_knownS") else list(range(10)))  # the residual sees x_S only when told S
    assert len(h["lengthscale"]) == len(h["residual_dims"]) and h["proxy_scale"] > 0
    assert "regret_gh" in a["final"] and len(a["x_opt"]) == 10 and a["method"]["ka_known_S"] == name.endswith("_knownS")
    first_d = next(i for i, q in enumerate(a["queries"]) if q["type"] == "D")
    assert not any(q["type"] == "S" for q in a["queries"][first_d:])  # the baseline's own schedule: all simulations before the design duels


def test_ported_names_and_v5_methods_coexist():
    assert "bope_then_pick" in REGISTRY and "bope_then_pick_k10" in REGISTRY and "ours_v3_knownS" in REGISTRY
    assert REGISTRY["bope_then_pick"].__name__ == "_btp"  # v5's own control is untouched


def _rule(pm, F):
    """The v2 pair rule on candidate features F: (size of the plausible set, sd of the chosen pair, its proxy-value gap / range)."""
    from pmpbo.methods.v2 import max_var_pair, pair_var, plausible_set

    with torch.no_grad():
        mu, cov = pm.mean(F), pm.cov(F)
    vt = pair_var(cov)
    mask, _, _ = plausible_set(mu, vt, torch.zeros(len(F), dtype=torch.double), 1.0)
    i, j, v = max_var_pair(vt, mask)
    return int(mask.sum()), math.sqrt(max(v, 0.0)), abs(float(F[i, -1] - F[j, -1])) / float(F[:, -1].max() - F[:, -1].min())


def test_defect_of_marginalised_weights_is_reproduced_and_absent_with_the_point_estimate_scale():
    """Regression test on RECORDED data (DEV_LEDGER entries 15-17): the 100 design duels of the development run that never
    moved (`residual_two_phase_trueg_knownS` with marginalised weights, lifted RE37 d = 50, seed 1), as feature rows
    (x_S, proxy value). Every one of them was 'the proxy's optimum against a design far away in proxy value': true utility
    gaps of 67-91 noise scales, i.e. decided questions.
    Marginalised weights (the defect): the pair rule keeps choosing such a pair -- after 3 answers and after all 100 the chosen
    pair spans (almost) the whole proxy range, its posterior sd has not fallen, and (almost) every candidate is still plausible.
    Point-estimate scale (the frozen arms): on the same data the chosen pair is NOT a decided one (small proxy gap); its
    uncertainty is the residual GP's."""
    import json
    from pathlib import Path

    fx = json.loads((Path(__file__).parent / "fixture_decided_pairs.json").read_text())
    Zw, Zl = torch.tensor(fx["Zw"], dtype=torch.double), torch.tensor(fx["Zl"], dtype=torch.double)
    scale, sd_p = torch.tensor([fx["scale"]], dtype=torch.double), fx["sd_p"]
    F = torch.unique(torch.cat([Zw, Zl]), dim=0)
    n = len(F)

    def marg(k):
        return B3.ProxyPairModel(B3.LinProxyKern(3, scale), Zw[:k], Zl[:k], prior_mean=lambda Z: B3.W0 * (Z[..., 3:] * scale).sum(-1)).fit()

    def point(k):
        return B3.PProxyModel(B3.SubKern(3), Zw[:k], Zl[:k], lambda Z: Z[..., -1], (math.log(2.0 / sd_p), 0.75)).fit()

    (n3, u3, g3), (n100, u100, g100) = _rule(marg(3), F), _rule(marg(100), F)
    assert g3 > 0.9 and g100 > 0.9  # the chosen pair is the decided one, before and after 97 more answers of that kind
    assert u100 > 0.9 * u3 > 5.0  # ... and those answers did not reduce its uncertainty (11.6 latent units throughout)
    assert n3 >= 0.9 * n and n100 >= 0.9 * n  # nothing is ever ruled out
    for k in (3, 100):
        _, u, gp = _rule(point(k), F)
        assert gp < 0.5 and u < 3.0  # the point-estimate model does not pick the decided pair; its pair sd is the residual's
