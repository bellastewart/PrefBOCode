import pytest
import torch

from pmpbo.problems import sobol
from pmpbo.scoring import Scorer
from pmpbo.task import Task, TaskConfig

CFGS = [
    TaskConfig(lam=0.0), TaskConfig(lam=1.0), TaskConfig(lam=1.0, pad_d=12),
    TaskConfig(a="synthetic", lam=1.0), TaskConfig(g="target_then_min", lam=0.5), TaskConfig(g="priority", lam=2.0),
    TaskConfig(problem="RE33", lam=1.0),
]


@pytest.mark.parametrize("cfg", CFGS, ids=lambda c: c.short())
def test_regret_nonnegative_and_zero_at_optimum(cfg):
    task = Task(cfg)
    sc = Scorer(task)
    assert abs(sc.regret(sc.x_opt)) < 1e-9
    X = sobol(4096, task.D, 77)  # a different Sobol sequence from the one used to find the optimum
    reg = sc.u_opt - task.U(X)
    assert reg.min().item() >= -1e-9
    # local polish from the best random points must not beat the cached optimum either
    from scipy.optimize import minimize

    for i in reg.argsort()[:3]:
        def f(z):
            x = torch.tensor(z, dtype=torch.double, requires_grad=True)
            u = task.U(x.unsqueeze(0)).squeeze()
            (g,) = torch.autograd.grad(u, x)
            return -u.item(), -g.numpy()

        r = minimize(f, X[i].numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * task.D)
        assert sc.regret(torch.tensor(r.x).clamp(0, 1)) >= -1e-7
