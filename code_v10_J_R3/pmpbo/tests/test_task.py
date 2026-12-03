import math

import pytest
import torch

from pmpbo import hidden
from pmpbo.problems import get_problem, sobol
from pmpbo.scoring import Scorer, get_optimum
from pmpbo.task import STATS_N, STATS_SEED, Task, TaskConfig

X4 = sobol(256, 4, 11)


def test_sign_convention_and_normalization():
    prob = get_problem("RE37")
    raw = prob.raw(X4)
    assert raw.dtype == torch.float64 and (raw[:, :2] <= 0).all()  # BOCoDe returns negated (minimized) RE objectives
    Y = prob.outcomes(X4)
    assert Y.shape == (256, 3) and Y.min() > -0.2 and Y.max() < 1.2
    # larger normalized outcome <=> larger BOCoDe value <=> smaller published objective
    i, j = raw[:, 0].argmax(), raw[:, 0].argmin()
    assert Y[i, 0] > Y[j, 0]


def test_held_back_objective_removed_from_h():
    t = Task(TaskConfig(lam=1.0))
    Yall = t.prob.outcomes(X4)
    assert t.m == 2 and torch.allclose(t.h(X4), Yall[:, :2])
    assert torch.allclose(t.a(X4), t.c_a * Yall[:, 2])


@pytest.mark.parametrize("a", ["held_back", "synthetic"])
@pytest.mark.parametrize("pad", [10, 50])
def test_padding_leaves_U_and_optimum_unchanged(a, pad):
    base, padded = Task(TaskConfig(a=a, lam=1.0)), Task(TaskConfig(a=a, lam=1.0, pad_d=pad))
    assert padded.D == pad and padded.d_native == 4
    Xp = torch.cat([X4, sobol(256, pad - 4, 5)], -1)
    assert torch.allclose(padded.U(Xp), base.U(X4), atol=1e-12)
    Xp2 = torch.cat([X4, sobol(256, pad - 4, 6)], -1)  # different values in the inactive dimensions
    assert torch.equal(padded.U(Xp), padded.U(Xp2))
    assert torch.allclose(padded.h(Xp), base.h(X4))
    assert (padded.s, padded.c_a) == (base.s, base.c_a)
    ob, op = get_optimum(base), get_optimum(padded)
    assert abs(ob["u_opt"] - op["u_opt"]) < 1e-9
    assert torch.allclose(torch.tensor(ob["x_opt_native"]), torch.tensor(op["x_opt_native"]), atol=1e-6)
    sp = Scorer(padded)
    assert sp.x_opt.shape == (pad,) and abs(sp.regret(sp.x_opt)) < 1e-9


@pytest.mark.parametrize("a", ["held_back", "synthetic"])
def test_lambda_zero_makes_a_irrelevant(a):
    t0 = Task(TaskConfig(a=a, lam=0.0))
    assert torch.equal(t0.a(X4), torch.zeros(256, dtype=torch.double))
    assert torch.allclose(t0.U(X4), t0.g(t0.h(X4)))
    if a == "held_back":  # same U as having no unmeasured part at all (with the same measured outcomes)
        tn = Task(TaskConfig(a="none", lam=1.0))
        assert torch.allclose(t0.U(X4), tn.U(X4))
        assert abs(get_optimum(t0)["u_opt"] - get_optimum(tn)["u_opt"]) < 1e-9


@pytest.mark.parametrize("a", ["held_back", "synthetic"])
def test_lambda_one_matches_std_of_g(a):
    t = Task(TaskConfig(a=a, lam=1.0))
    X = sobol(STATS_N, 4, STATS_SEED)
    assert abs(t.a(X).std().item() / t.g(t.h(X)).std().item() - 1.0) < 1e-9
    t2 = Task(TaskConfig(a=a, lam=2.0))
    assert torch.allclose(t2.a(X4), 2 * t.a(X4))


@pytest.mark.parametrize("name", ["chebyshev", "target_then_min", "priority"])
def test_g_is_smooth_and_increasing_in_every_outcome(name):
    Y = torch.rand(500, 3, dtype=torch.double, generator=torch.Generator().manual_seed(0)).requires_grad_(True)
    g = hidden.G_FUNCS[name](Y)
    (grad,) = torch.autograd.grad(g.sum(), Y)
    assert torch.isfinite(grad).all() and (grad >= -1e-12).all()


def test_g_reference_values():
    one = torch.ones(1, 2, dtype=torch.double)
    # chebyshev at the ideal point: -(tau * log(m)) with zero losses
    assert abs(hidden.g_chebyshev(one).item() + 0.05 * math.log(2.0)) < 1e-12
    y = torch.tensor([[0.3, 1.0]], dtype=torch.double)  # worst loss 0.7 * 0.5
    assert abs(hidden.g_chebyshev(y, tau=1e-4, rho=0.0).item() + 0.35) < 1e-3
    assert abs(hidden.g_target_then_min(torch.tensor([[0.4, 5.0]], dtype=torch.double)).item() - 0.4) < 1e-6
    assert abs(hidden.g_priority(torch.tensor([[0.0, 1.0]], dtype=torch.double)).item()) < 0.01  # gate closed


def test_synthetic_a_depends_only_on_its_coordinates():
    X = X4.clone()
    a1 = hidden.a_standard_sizes(X, (0, 1), K=2)
    X[:, 2:] = 0.123
    assert torch.equal(a1, hidden.a_standard_sizes(X, (0, 1), K=2))
    std = torch.tensor([[0.0, 0.5, 0.3, 0.3], [1.0, 1.0, 0.9, 0.9]], dtype=torch.double)
    assert torch.allclose(hidden.a_standard_sizes(std, (0, 1), K=2), torch.zeros(2, dtype=torch.double), atol=1e-12)


def test_avoid_list():
    from pmpbo.problems import BocodeProblem

    with pytest.raises(ValueError):
        BocodeProblem("RE91")
