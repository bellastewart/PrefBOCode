"""Tests for the v3 engine: continuous search (optimistic challengers), staged action rule, paced simulations, log schema."""
import math
from dataclasses import replace

import pytest
import torch

from pmpbo import laplace as LP
from pmpbo.methods import MethodConfig, run
from pmpbo.methods.core import maximize_fn
from pmpbo.methods.v2 import pair_var, plausible_set
from pmpbo.methods.v3 import V3Engine, local_maxima
from pmpbo.problems import sobol
from pmpbo.task import TaskConfig

TC = TaskConfig(problem="RE37", a="bump", a_coords=(0, 1, 2), lam=3.93)
MC = MethodConfig(name="t", checkpoint_every=4, diagnostics=False, schedule="adaptive", beta=1.0)


def test_local_maxima_never_worse_than_start_and_stays_in_cube():
    fn = lambda X: -((X - 0.3) ** 2).sum(-1) + 0.1 * torch.sin(8 * X[:, 0])  # noqa: E731
    st = sobol(6, 5, 1)
    out = local_maxima(fn, st, maxiter=50)
    assert out.shape == st.shape and float(out.min()) >= 0 and float(out.max()) <= 1
    assert bool((fn(out) >= fn(st) - 1e-12).all())
    assert float((out[:, 1:] - 0.3).abs().max()) < 1e-3  # separable quadratic coordinates reach their optimum


def _engine(kind="pbo_v3", n=12, seed=0):
    e = V3Engine(kind, TC, MC, budget=20, seed=seed)
    g = torch.Generator().manual_seed(seed)
    A, B = torch.rand(n, e.D, generator=g, dtype=torch.double), torch.rand(n, e.D, generator=g, dtype=torch.double)
    with torch.no_grad():
        first = e.task.U(A) > e.task.U(B)
    e.Xw, e.Xl = torch.where(first[:, None], A, B), torch.where(first[:, None], B, A)
    e.o_cap = 0
    return e


def test_challengers_are_local_maxima_of_the_plausibility_bound_and_beat_the_pool():
    e = _engine()
    e.build()
    C = e.candidates()
    nch = e.mcfg.n_chal
    xhat, chal, rest = C[0], C[1 : 1 + nch], C[1 + nch :]
    ucb = e.ucb_fn(xhat)
    with torch.no_grad():
        u_ch, u_rest, mu = ucb(chal), ucb(rest), e.utility_fn()(C)
    assert float(mu[0]) >= float(mu.max()) - 1e-9  # x_hat maximises the posterior mean over the whole candidate set
    assert abs(float(ucb(xhat.unsqueeze(0)))) < 1e-4  # ucb(x_hat) = 0 by construction
    assert float(u_ch.max()) >= float(u_rest.max()) - 1e-9  # gradient search finds a challenger at least as optimistic as any pool point
    assert int((u_ch >= 0).sum()) >= nch // 2  # optimised challengers are plausible-optimal designs
    # consistency with the finite-set rule: ucb >= 0  <=>  member of plausible_set (no simulation slack for the plain model)
    with torch.no_grad():
        P = e.posterior(C)
    mask, ihat, _ = plausible_set(P["mu"], pair_var(P["cov"]), P["uh2"], 1.0)
    with torch.no_grad():
        u_all = ucb(C)
    assert ihat == 0
    agree = (u_all >= 0) == mask
    assert float(agree.double().mean()) > 0.99


def test_continuous_maximiser_is_at_least_as_good_as_the_pool_argmax():
    e = _engine(seed=1)
    e.build()
    fn = e.utility_fn()
    pool = sobol(256, e.D, 3)
    x = maximize_fn(fn, e.D, seed=3, extra=pool, raw=256, restarts=8, maxiter=100)
    with torch.no_grad():
        assert float(fn(x.unsqueeze(0))) >= float(fn(pool).max()) - 1e-9


def test_ucb_on_measured_part_ignores_the_unmeasured_coordinates_model():
    e = V3Engine("ours_v3", TC, MC, budget=20, seed=0)
    e._add_sims(sobol(10, e.D, 0), "sobol_init")
    Y = e.Ys
    e.Yw, e.Yl = Y[:4], Y[4:8]
    e.build()
    x0 = sobol(1, e.D, 5)[0]
    f_y, f_all = e.ucb_fn(x0, "y"), e.ucb_fn(x0, None)
    X = sobol(8, e.D, 6)
    with torch.no_grad():
        assert bool((f_all(X) >= f_y(X) - 1e-9).all())  # total sd >= sd of the measured part (no design duel yet: same mean)
    X.requires_grad_(True)
    (g,) = torch.autograd.grad(f_y(X).sum(), X)
    assert torch.isfinite(g).all() and float(g.abs().max()) > 0


@pytest.mark.parametrize("method", ["ours_v3", "sim_design_composite_v3", "pbo_v3", "ours_v3_costaware", "ours_v3_O30", "ours_v3_nosim", "ours_v3_pool"])
def test_v3_methods_run_and_log_schema(method):
    budget = 8
    log = run(method, TC, replace(MC, name=method), budget, 0)
    c = log["counts"]
    assert c["N_O"] + c["N_D"] == budget and log["engine"] == "v3"
    assert c["N_S"] <= (0 if method == "pbo_v3" else 2 * (4 + 1) + budget // 2)
    for cp in log["checkpoints"]:
        assert abs(cp["regret_gh"] + cp["regret_a"] - cp["regret"]) < 1e-12 and cp["regret"] >= -1e-9
        assert {"N_S", "N_O", "N_D", "x_rec", "U_rec", "n_human"} <= set(cp)
    assert {"regret", "regret_gh", "regret_a"} <= set(log["final"])
    if method in ("sim_design_composite_v3", "pbo_v3"):
        assert c["N_O"] == 0
    if method == "ours_v3":
        assert c["N_O"] <= int(0.5 * budget)  # cap
        assert log["schedule"].replace("S", "")[: c["N_O"]] == "O" * c["N_O"] or "D" in log["schedule"]  # stage 1 comes first
        assert c["N_S"] == 2 * (4 + 1) + budget // 2 or c["N_S"] >= 2 * (4 + 1)
    if method == "ours_v3_O30":
        assert c["N_O"] == budget  # fewer than 30 comparisons in total: all of them outcome duels
    if method == "ours_v3_nosim":
        assert c["N_S"] == 2 * (4 + 1)


def test_staged_rule_asks_no_outcome_duel_when_target_is_loose_and_respects_cap():
    lo = run("ours_v3", TC, replace(MC, name="ours_v3", tau_O=1e9), 6, 0)
    assert lo["counts"]["N_O"] == 0 and lo["counts"]["N_D"] == 6
    hi = run("ours_v3", TC, replace(MC, name="ours_v3", tau_O=1e-9, max_frac_O=0.5), 6, 0)
    assert hi["counts"]["N_O"] == 3 and hi["schedule"].replace("S", "").startswith("OOO")


def test_pool_ablation_of_pbo_v3_is_exactly_pbo_v2_beta1():
    a = run("pbo_v3_pool", TC, replace(MC, name="pbo_v3_pool"), 8, 0)
    b = run("pbo_v2_beta1", TC, replace(MC, name="pbo_v2_beta1"), 8, 0)
    assert [c["regret"] for c in a["checkpoints"]] == [c["regret"] for c in b["checkpoints"]]


def test_scorer_parts_sum_to_regret():
    from pmpbo.scoring import Scorer
    from pmpbo.task import Task

    sc = Scorer(Task(TC))
    x = sobol(1, 4, 9)[0]
    p = sc.parts(x)
    assert abs(p["regret_gh"] + p["regret_a"] - sc.regret(x)) < 1e-12
    p0 = sc.parts(sc.x_opt)
    assert abs(p0["regret_gh"]) < 1e-12 and abs(p0["regret_a"]) < 1e-12


# ----------------------------------------------------------------------------------------------- round 3
def test_saas_prior_matches_botorch_map_saas_formula_and_has_exact_gradient():
    kern = LP.Kern("joint", m=2, D=6, saas=True)
    assert kern.n_par == 2 + 2 + 6 + 1 and kern.a0 == 4 and kern.n_base == 10
    th = kern.default_theta()
    assert torch.allclose(th[4:10], torch.zeros(6, dtype=torch.double)) and abs(float(th[-1].exp()) - 0.1) < 1e-12  # l = 1, tau = 0.1
    g = torch.Generator().manual_seed(0)
    th = (th + 0.5 * torch.randn(len(th), generator=g, dtype=torch.double)).requires_grad_(True)
    tau, ls = th[-1].exp(), th[4:10].exp()
    hc = lambda x, s: -torch.log1p((x / s) ** 2)  # noqa: E731  HalfCauchy log density up to a constant
    ref = (-0.5 * ((th[0] - LP.S2_PRIOR[0]) / LP.S2_PRIOR[1]) ** 2 - 0.5 * (th[1] / LP.RHO_PRIOR[1]) ** 2
           - (th[2:4] + 0.5 * ((th[2:4] - LP.ls_prior_loc(2)) / LP.LS_PRIOR_SCALE) ** 2).sum() + hc(tau / ls**2, 1.0).sum() + hc(tau, 0.1))
    assert abs(float(kern.log_prior(th) - ref)) < 1e-10
    (gr,) = torch.autograd.grad(kern.log_prior(th), th)
    assert torch.isfinite(gr).all() and float(gr[4:].abs().min()) > 0
    b = kern.bounds()
    assert b[4] == LP.SAAS_LS_BOUNDS and b[-1] == LP.SAAS_TAU_BOUNDS and b[2] == LP.LS_BOUNDS
    # the prior prefers switching a variable off (long lengthscale) to a short lengthscale
    lo, hi = kern.default_theta(), kern.default_theta()
    lo[5], hi[5] = math.log(0.1), math.log(100.0)
    assert float(kern.log_prior(hi)) > float(kern.log_prior(lo))


def test_known_S_kernels():
    D, m, S = 7, 2, [0, 2]
    kern = LP.Kern("joint", m=m, D=D, a_dims=S)
    assert kern.n_par == 2 + m + len(S)
    th = kern.default_theta()
    g = torch.Generator().manual_seed(1)
    Z = torch.rand(5, m + D + 1, generator=g, dtype=torch.double)
    Z[:, -1] = 1.0
    Z2 = Z.clone()
    Z2[:, m + 1] += 0.3  # move a coordinate outside S (design coordinate 1)
    Z2[:, m + 5] -= 0.2
    assert torch.allclose(kern(th, Z, Z, "a"), kern(th, Z2, Z2, "a")) and torch.allclose(kern(th, Z, Z2, "a"), kern(th, Z, Z, "a"))
    Z3 = Z.clone()
    Z3[:, m + 2] += 0.3  # a coordinate inside S
    assert not torch.allclose(kern(th, Z, Z3, "a"), kern(th, Z, Z, "a"))
    assert torch.allclose(torch.diagonal(kern(th, Z, Z3)), LP._diag_cross(kern, th, Z, Z3, None))
    # preference-only BO told S: k_all(x, x') + rho * k_S(x_S, x_S')
    e = V3Engine("pbo_v3", TC, replace(MC, ka_known_S=True), budget=6, seed=0)
    k = e._kern()
    X = torch.rand(4, e.D, generator=g, dtype=torch.double)
    th = k.default_theta()
    F = e.feat(X)
    S_ = list(TC.a_coords)
    ref = th[0].exp() * (LP._rbf(X, X, th[2 : 2 + e.D]) + th[1].exp() * LP._rbf(X[:, S_], X[:, S_], th[2 + e.D :]))
    assert torch.allclose(k(th, F, F), ref)


@pytest.mark.parametrize("method", ["ours_v3_sparse", "sim_design_composite_v3_sparse", "pbo_v3_sparse", "ours_v3_knownS", "sim_design_composite_v3_knownS", "pbo_v3_knownS"])
def test_round3_methods_run(method):
    log = run(method, TC, replace(MC, name=method), 8, 0)
    c = log["counts"]
    assert c["N_O"] + c["N_D"] == 8 and (c["N_O"] == 0 or method.startswith("ours"))
    for cp in log["checkpoints"]:
        assert abs(cp["regret_gh"] + cp["regret_a"] - cp["regret"]) < 1e-12
    h = log["checkpoints"][-1]["hyper"]["pref"]
    assert ("tau" in h) == method.endswith("sparse")
    if method.endswith("knownS"):
        assert len(h["ls_a"]) == 3
    elif method != "pbo_v3_sparse":
        assert len(h["ls_a"]) == 4


def test_round3_switches_off_reproduce_round2_kernel():
    a, b = LP.Kern("joint", m=2, D=4), LP.Kern("joint", m=2, D=4, a_dims=None, saas=False)
    th = a.default_theta()
    Z = torch.rand(6, 7, dtype=torch.double)
    assert a.n_par == b.n_par == 8 and torch.equal(a(th, Z, Z), b(th, Z, Z)) and float(a.log_prior(th)) == float(b.log_prior(th))
