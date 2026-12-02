import numpy as np
import torch
from botorch.models.pairwise_gp import PairwiseLaplaceMarginalLogLikelihood

from pmpbo import models as M


def _labels(U, n_cmp, gen):
    n = len(U)
    idx = torch.stack([torch.randperm(n, generator=gen)[:2] for _ in range(n_cmp)])
    win = torch.rand(n_cmp, dtype=torch.double, generator=gen) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]])
    return torch.where(win.unsqueeze(-1), idx, idx.flip(-1))


def a_true(x):
    return 2.0 * torch.exp(-8 * ((x[..., 0] - 0.3) ** 2 + (x[..., 1] - 0.6) ** 2))


def offset(x):
    return 2.0 * torch.sin(9 * x[..., 0]) * torch.cos(7 * x[..., 1]) + 3 * (x[..., 0] - x[..., 1]) ** 2


def cerr(est, tru):
    e = (est - est.mean()) - (tru - tru.mean())
    return e.pow(2).mean().sqrt().item()


def test_pairwise_mean_equals_botorch_posterior_mean():
    gen = torch.Generator().manual_seed(0)
    X = torch.rand(25, 2, dtype=torch.double, generator=gen)
    comps = _labels(offset(X) + a_true(X), 40, gen)
    Xt = torch.rand(30, 2, dtype=torch.double, generator=gen)
    for off in (None, offset):
        torch.manual_seed(0); np.random.seed(0)
        m = M.fit_pairwise(X, comps, offset=off)
        assert torch.allclose(M.pairwise_mean(m, Xt), m.posterior(Xt).mean.squeeze(-1), atol=1e-6)
        Xb = Xt.view(5, 6, 2)
        assert M.pairwise_mean(m, Xb).shape == (5, 6)
        assert torch.allclose(M.pairwise_mean(m, Xb), m.posterior(Xb).mean.squeeze(-1), atol=1e-6)


def test_offset_mll_reduces_to_stock_mll_for_zero_mean():
    gen = torch.Generator().manual_seed(1)
    X = torch.rand(20, 2, dtype=torch.double, generator=gen)
    comps = _labels(a_true(X) * 3, 30, gen)
    from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
    from botorch.models.pairwise_gp import PairwiseGP

    torch.manual_seed(0); np.random.seed(0)
    model = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood(), covar_module=M.make_kernel(2))
    model.train()
    a = PairwiseLaplaceMarginalLogLikelihood(model.likelihood, model)(model(*model.train_inputs), model.train_targets)
    b = M.OffsetLaplaceMLL(model.likelihood, model)(model(*model.train_inputs), model.train_targets)
    assert abs(a.item() - b.item()) < 1e-6


def test_exact_offset_beats_no_offset():
    """Synthetic check: U = o + a with o known exactly. The offset model must
    recover a better than a no-offset fit of U with o subtracted afterwards."""
    g = torch.linspace(0, 1, 21, dtype=torch.double)
    Xt = torch.cartesian_prod(g, g)
    errs = []
    for seed in range(4):
        gen = torch.Generator().manual_seed(seed)
        torch.manual_seed(seed); np.random.seed(seed)
        X = torch.rand(40, 2, dtype=torch.double, generator=gen)
        comps = _labels(offset(X) + a_true(X), 100, gen)
        m_off, m_no = M.fit_pairwise(X, comps, offset=offset), M.fit_pairwise(X, comps)
        with torch.no_grad():
            e_off = cerr(M.pairwise_mean(m_off, Xt) - offset(Xt), a_true(Xt))
            e_no = cerr(M.pairwise_mean(m_no, Xt) - offset(Xt), a_true(Xt))
        errs.append((e_off, e_no))
    errs = np.array(errs)
    assert (errs[:, 0] < errs[:, 1]).sum() >= 3, errs
    assert errs[:, 0].mean() < 0.8 * errs[:, 1].mean(), errs


def test_joint_kernel_structure():
    m, D = 2, 3
    k = M.make_joint_kernel(m, D)
    jk = k.base_kernel
    jk.rho = 0.7
    gen = torch.Generator().manual_seed(0)
    Y, X = torch.rand(6, m, dtype=torch.double, generator=gen), torch.rand(6, D, dtype=torch.double, generator=gen)
    Zo, Zd = M.aug_outcome(Y, D), M.aug_design(Y, X)
    Koo, Kdd, Kod = k(Zo, Zo).to_dense(), k(Zd, Zd).to_dense(), k(Zo, Zd).to_dense()
    ky, ka = jk.k_y(Y, Y).to_dense(), jk.k_a(X, X).to_dense()
    os_ = k.outputscale
    assert torch.allclose(Koo, os_ * ky)                      # s = 0: g only
    assert torch.allclose(Kod, os_ * ky)                      # cross terms carry no a
    assert torch.allclose(Kdd, os_ * (ky + 0.7 * ka))         # s = 1: g + a
    Z = torch.cat([Zo, Zd])
    assert torch.linalg.eigvalsh(k(Z, Z).to_dense()).min() > -1e-8
    assert torch.allclose(k(Z, Z, diag=True), k(Z, Z).to_dense().diagonal())


def test_joint_model_separates_g_and_a():
    """g(y) = 4 y0 - 2 y1 on outcomes, a(x) a bump on designs, h(x) known.
    Outcome duels (s=0) + design duels (s=1) -> the s=0 slice must track g and
    the (s=1) - (s=0) difference must track a."""
    def h(x):
        return torch.stack([x[..., 0] * x[..., 1], (x[..., 0] - 0.5) ** 2 * 2], -1)

    def g(y):
        return 4 * y[..., 0] - 2 * y[..., 1]

    gen = torch.Generator().manual_seed(0)
    torch.manual_seed(0); np.random.seed(0)
    Yo = torch.rand(40, 2, dtype=torch.double, generator=gen)
    co = _labels(g(Yo) * 2, 80, gen)
    Xd = torch.rand(50, 2, dtype=torch.double, generator=gen)
    cd = _labels((g(h(Xd)) + a_true(Xd)) * 2, 120, gen)
    Z = torch.cat([M.aug_outcome(Yo, 2), M.aug_design(h(Xd), Xd)])
    jm = M.fit_pairwise(Z, torch.cat([co, cd + 40]), covar_module=M.make_joint_kernel(2, 2))
    Xt = torch.rand(300, 2, dtype=torch.double, generator=gen)
    with torch.no_grad():
        g_hat = M.pairwise_mean(jm, M.aug_outcome(h(Xt), 2))
        u_hat = M.pairwise_mean(jm, M.aug_design(h(Xt), Xt))

    def corr(a, b):
        a, b = a - a.mean(), b - b.mean()
        return (a @ b / (a.norm() * b.norm())).item()

    assert corr(g_hat, g(h(Xt))) > 0.9
    assert corr(u_hat - g_hat, a_true(Xt)) > 0.6
    assert corr(u_hat, g(h(Xt)) + a_true(Xt)) > 0.85


def _toy(seed=0, n=25, k=40):
    gen = torch.Generator().manual_seed(seed)
    torch.manual_seed(seed); np.random.seed(seed)
    X = torch.rand(n, 2, generator=gen)
    return X, _labels(offset(X) + a_true(X), k, gen), torch.rand(50, 2, generator=gen)


def test_changing_the_offset_requires_update():
    """notes/07 hazard 1: swapping the mean without redoing the MAP gives a wrong posterior.
    set_offset must give the same model as a fresh build; a bare swap must not."""
    X, comps, Xt = _toy()
    other = lambda x: 5.0 * x[..., 0] - 3.0 * x[..., 1] ** 2  # noqa: E731
    fresh = M.fit_pairwise(X, comps, offset=other, refit=False)
    swapped = M.set_offset(M.fit_pairwise(X, comps, offset=offset, refit=False), other)
    assert torch.allclose(M.pairwise_mean(swapped, Xt), M.pairwise_mean(fresh, Xt), atol=1e-5)
    assert torch.allclose(swapped.posterior(Xt).mean.squeeze(-1), fresh.posterior(Xt).mean.squeeze(-1), atol=1e-5)
    bare = M.fit_pairwise(X, comps, offset=offset, refit=False)
    bare.mean_module = M.OffsetMean(other)  # the forbidden shortcut: no _update
    err = (bare.posterior(Xt).mean.squeeze(-1) - fresh.posterior(Xt).mean.squeeze(-1)).abs().max().item()
    assert err > 0.1, "a bare mean swap should be detectably wrong; if not, this test no longer guards anything"


def test_offset_range_and_finite_map_guards():
    X, comps, Xt = _toy()
    import pytest

    with pytest.raises(ValueError):
        M.fit_pairwise(X, comps, offset=lambda x: offset(x) + 900.0)
    m = M.fit_pairwise(X, comps, offset=lambda x: offset(x) + 300.0)  # a constant shift inside the safe range is harmless
    m0 = M.fit_pairwise(X, comps, offset=offset)
    assert torch.isfinite(m.utility).all()
    d = (M.pairwise_mean(m, Xt) - 300.0) - M.pairwise_mean(m0, Xt)
    assert d.abs().max() < 1e-2


def test_offset_model_rejects_input_transform_and_stock_mll():
    import pytest
    from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
    from botorch.models.pairwise_gp import PairwiseGP
    from botorch.models.transforms import Normalize

    X, comps, _ = _toy()
    bounds = torch.tensor([[-5.0, -5.0], [5.0, 5.0]])
    mt = PairwiseGP(X * 10 - 5, comps, likelihood=PairwiseLogitLikelihood(), input_transform=Normalize(d=2, bounds=bounds))
    seen = []
    with pytest.raises(ValueError):  # hazard 3: the mean would be evaluated on transformed inputs
        M.set_offset(mt, lambda x: seen.append(x) or offset(x))
    # demonstrate the hazard itself: the mean module of a transformed model sees unit-cube inputs
    mt.mean_module = M.OffsetMean(lambda x: seen.append(x.detach()) or offset(x))
    mt.posterior(torch.tensor([[4.0, -4.0]]))
    assert all(float(s.abs().max()) <= 1.0 + 1e-9 for s in seen)
    # hazard 4: stock MLL on a pairwise model is refused
    m = M.fit_pairwise(X, comps, offset=offset, refit=False)
    with pytest.raises(TypeError):
        M._safe_fit(PairwiseLaplaceMarginalLogLikelihood(m.likelihood, m))
    assert not hasattr(M.fit_pairwise(X, comps), "input_transform")


def test_fixed_hyperparameter_fit_keeps_defaults():
    X, comps, _ = _toy()
    m = M.fit_pairwise(X, comps, offset=offset, refit=False)
    k0 = M.make_kernel(2)
    assert torch.allclose(m.covar_module.base_kernel.lengthscale, k0.base_kernel.lengthscale)
    assert torch.allclose(m.covar_module.outputscale, k0.outputscale)
