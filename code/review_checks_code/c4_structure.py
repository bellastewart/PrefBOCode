"""Structure of the wave-1 tasks: latent scale vs the model's output-scale cap, corner optima, BOPE floor."""
import itertools, sys, numpy as np, torch
sys.path.insert(0, ".")
torch.set_num_threads(1)
import pmpbo
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import Scorer
from pmpbo.problems import sobol
for prob in ("RE37", "RE32", "RE33", "RE34", "RE41"):
    t0, t1 = Task(TaskConfig(problem=prob, lam=0.0)), Task(TaskConfig(problem=prob, lam=1.0))
    s0, s1 = Scorer(t0), Scorer(t1); d = t0.D
    X = sobol(20000, d, 5)
    C = torch.tensor(list(itertools.product([0., 1.], repeat=d)))
    with torch.no_grad():
        H = t0.h(X); out_frac = ((H < 0) | (H > 1)).any(-1).double().mean().item()
        for lam, t, sc in ((0, t0, s0), (1, t1, s1)):
            U = t.U(X); r = sc.u_opt - U; rc = sc.u_opt - t.U(C)
            xo = sc.x_opt; onb = ((xo < 1e-6) | (xo > 1 - 1e-6)).sum().item()
            p = torch.randperm(len(U), generator=torch.Generator().manual_seed(0)); err = torch.sigmoid(-(U - U[p]).abs() / t.s).mean().item()
            print(f"{prob} d={d} m={t.m} lam={lam}: s={t.s:.5f} sd(U)/s={U.std().item() / t.s:.1f} var(U/s)={(U.std().item() / t.s) ** 2:.0f} (model prior-variance cap = 100); range(U)/s={(U.max() - U.min()).item() / t.s:.0f}; random-pair error rate={err:.3f}; "
                  f"x_opt coords on a bound: {onb}/{d}; best-corner regret={rc.min().item():.4f} = {rc.min().item() / t.s:.1f} s, better than {100 * (r > rc.min()).double().mean().item():.1f}% of random designs; median random regret={r.median().item() / t.s:.0f} s")
        floor = s1.regret(s0.x_opt)
        print(f"{prob}: BOPE floor at lam=1 (regret of the lam=0 optimum under lam=1 U) = {floor:.4f} = {floor / t1.s:.1f} s; corr(g∘h, a) over the design space = {torch.corrcoef(torch.stack([t1.g(t1.h(X)), t1.a(X)]))[0, 1].item():+.2f}; share of designs with an outcome outside [0,1]: {out_frac:.3f}")
